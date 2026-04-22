#!/usr/bin/env python3
"""Non-normative checker for bundled AIM 1.20 examples.

This is not a full AIM validator. It checks a practical subset only, including:
- signature exists and equals AIMPKG1
- manifest exists and has basic identifiers
- all referenced paths in the example manifests exist
- track ids are unique
- profiles and selected subset-specific checks for bundled examples
- AI node typing and selected disclosure-ready basics for bundled examples
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'examples' / 'packages'


def load_json(path: Path):
    return json.loads(path.read_text(encoding='utf-8'))


def collect_paths(manifest: dict) -> list[str]:
    paths: list[str] = []
    for track in manifest.get('tracks', []):
        for key in ['archive_path', 'preview_path']:
            if isinstance(track.get(key), str):
                paths.append(track[key])
    for section_name in ['refs', 'edits', 'rights']:
        stack = [manifest.get(section_name, {})]
        while stack:
            cur = stack.pop()
            if isinstance(cur, dict):
                for k, v in cur.items():
                    if k.endswith('_path') and isinstance(v, str):
                        paths.append(v)
                    elif isinstance(v, dict):
                        stack.append(v)
                    elif isinstance(v, list):
                        stack.extend(x for x in v if isinstance(x, dict))
    return sorted(set(paths))


def error(msg: str, errors: list[str]):
    errors.append(msg)


def check_profile(pkg_name: str, manifest: dict, errors: list[str]):
    profiles = set(manifest.get('profiles', []))
    refs = manifest.get('refs', {})
    edits = manifest.get('edits', {})
    media = manifest.get('media', {})
    tracks = manifest.get('tracks', [])

    if 'aim.consumer_delivery.v1' in profiles:
        if not manifest.get('package', {}).get('title'):
            error('consumer_delivery missing package.title', errors)
        if not manifest.get('package', {}).get('primary_artist'):
            error('consumer_delivery missing package.primary_artist', errors)
        if not media.get('preview_mix_path') and not any(t.get('preview_path') for t in tracks):
            error('consumer_delivery missing preview', errors)

    if 'aim.web_preview.basic.v1' in profiles:
        if not media.get('preview_mix_path') and not any(t.get('preview_path') for t in tracks):
            error('web_preview missing preview', errors)

    if 'aim.karaoke.basic.v1' in profiles:
        scoring = refs.get('scoring', {})
        lyrics = refs.get('lyrics', {})
        if not scoring.get('score_map_path'):
            error('karaoke missing score_map_path', errors)
        if not lyrics.get('lyrics_path'):
            error('karaoke missing lyrics_path', errors)

    if 'aim.ai_editable.basic.v1' in profiles:
        if not edits.get('edit_graph_path'):
            error('ai_editable missing edit_graph_path', errors)

    if 'aim.disclosure_ready.v1' in profiles:
        prov = refs.get('provenance', {})
        disclosure = prov.get('disclosure_path')
        has_ai_node = False
        if edits.get('edit_graph_path'):
            eg = load_json(ROOT / pkg_name / edits['edit_graph_path'])
            for node in eg.get('nodes', []):
                if node.get('type') in {'ai_generated', 'ai_converted', 'ai_enhanced', 'ai_extended'}:
                    has_ai_node = True
                    process = node.get('process', {})
                    if not (process.get('model') or process.get('model_hash')):
                        error('disclosure_ready AI node missing model or model_hash', errors)
        if not disclosure and not has_ai_node:
            error('disclosure_ready missing disclosure basis', errors)

    if 'aim.c2pa.attached.v1' in profiles:
        if not refs.get('provenance', {}).get('c2pa_manifest_path'):
            error('c2pa_attached missing c2pa_manifest_path', errors)

    if 'aim.signed.v1' in profiles:
        if 'aim.disclosure_ready.v1' not in profiles:
            error('signed missing disclosure_ready profile', errors)
        if not manifest.get('integrity', {}).get('package_sha256'):
            error('signed missing integrity.package_sha256', errors)


def check_package(pkg: Path) -> list[str]:
    errors: list[str] = []
    sig = pkg / 'aim' / 'signature.txt'
    manifest_path = pkg / 'aim' / 'manifest.json'
    if not sig.exists():
        return ['missing aim/signature.txt']
    if sig.read_text(encoding='utf-8').strip() != 'AIMPKG1':
        return ['invalid aim/signature.txt contents']
    if not manifest_path.exists():
        return ['missing aim/manifest.json']

    manifest = load_json(manifest_path)
    if manifest.get('format') != 'aim':
        error('manifest.format must be aim', errors)
    if manifest.get('magic') != 'AIMPKG1':
        error('manifest.magic must be AIMPKG1', errors)
    if manifest.get('version') != '1.20.0':
        error('manifest.version must be 1.20.0 for bundled 1.20 examples', errors)

    track_ids = [t.get('track_id') for t in manifest.get('tracks', [])]
    if len(track_ids) != len(set(track_ids)):
        error('track_id values must be unique', errors)

    for rel in collect_paths(manifest):
        if not (pkg / rel).exists():
            error(f'missing referenced path: {rel}', errors)

    for cap in manifest.get('capabilities', []):
        if not isinstance(cap, str) or cap != cap.lower():
            error('capabilities values must be lowercase strings', errors)

    edits = manifest.get('edits', {})
    if edits.get('edit_graph_path'):
        eg = load_json(pkg / edits['edit_graph_path'])
        valid_types = {'track', 'derived_track', 'ai_generated', 'ai_converted', 'ai_enhanced', 'ai_extended'}
        for node in eg.get('nodes', []):
            if node.get('type') not in valid_types:
                error(f"invalid node.type: {node.get('type')}", errors)

    rights = manifest.get('rights', {})
    if rights.get('ai_training_allowed') is False and edits.get('edit_graph_path'):
        eg = load_json(pkg / edits['edit_graph_path'])
        for node in eg.get('nodes', []):
            if node.get('type') in {'ai_generated', 'ai_converted', 'ai_enhanced', 'ai_extended'} and 'is_training_input' not in node:
                error('AI node missing is_training_input while ai_training_allowed=false', errors)

    check_profile(pkg.name, manifest, errors)
    return errors


def main() -> int:
    lines: list[str] = []
    failures = 0
    for pkg in sorted([p for p in ROOT.iterdir() if p.is_dir()]):
        errs = check_package(pkg)
        if errs:
            failures += 1
            lines.append(f'[FAIL] {pkg.name}')
            for err in errs:
                lines.append(f'  - {err}')
        else:
            lines.append(f'[OK]   {pkg.name}')
    out = '\n'.join(lines) + '\n'
    print(out, end='')
    (Path(__file__).with_name('validate_examples_output.txt')).write_text(out, encoding='utf-8')
    return 1 if failures else 0


if __name__ == '__main__':
    raise SystemExit(main())
