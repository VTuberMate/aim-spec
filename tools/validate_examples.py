#!/usr/bin/env python3
"""Non-normative checker for bundled AIM examples.

This is not a full AIM validator. It checks a practical subset only, including:
- signature exists and equals AIMPKG1
- manifest exists and has basic identifiers
- all referenced paths in the example manifests exist
- track ids are unique
- capabilities values are lowercase strings
- selected subset-specific checks for bundled examples
- edit_graph edge references for bundled AI-editable examples

It does not cover the entire AIM specification and must not be treated as a
complete conformance validator.
"""

from __future__ import annotations
import json
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'examples' / 'packages'


def load_json(path: Path):
    return json.loads(path.read_text(encoding='utf-8'))


def collect_paths(manifest: dict) -> list[str]:
    paths = []
    for track in manifest.get('tracks', []):
        for key in ['archive_path', 'preview_path', 'peaks_path', 'waveform_path']:
            if key in track:
                paths.append(track[key])
    for section_name in ['refs', 'edits']:
        section = manifest.get(section_name, {})
        stack = [section]
        while stack:
            cur = stack.pop()
            if isinstance(cur, dict):
                for k, v in cur.items():
                    if k.endswith('_path') and isinstance(v, str):
                        paths.append(v)
                    elif isinstance(v, dict):
                        stack.append(v)
    return paths

def is_lowercase_string_list(values: list[object]) -> bool:
    return all(isinstance(v, str) and v == v.lower() for v in values)


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_package(pkg: Path) -> list[str]:
    errors: list[str] = []
    sig = pkg / 'aim' / 'signature.txt'
    manifest_path = pkg / 'aim' / 'manifest.json'
    if not sig.exists():
        errors.append('missing aim/signature.txt')
        return errors
    if sig.read_text(encoding='utf-8').strip() != 'AIMPKG1':
        errors.append('signature.txt does not equal AIMPKG1')
    if not manifest_path.exists():
        errors.append('missing aim/manifest.json')
        return errors
    manifest = load_json(manifest_path)
    if manifest.get('format') != 'aim':
        errors.append('manifest.format must equal aim')
    if manifest.get('magic') != 'AIMPKG1':
        errors.append('manifest.magic must equal AIMPKG1')
    if not isinstance(manifest.get('tracks'), list) or not manifest['tracks']:
        errors.append('manifest.tracks must contain at least one track')
    track_ids = [t.get('track_id') for t in manifest.get('tracks', [])]
    if len(track_ids) != len(set(track_ids)):
        errors.append('track_id values must be unique')
    for rel in collect_paths(manifest):
        if rel.startswith('/') or rel.startswith('..') or ':\\' in rel:
            errors.append(f'illegal path style: {rel}')
        if not (pkg / rel).exists():
            errors.append(f'missing referenced path: {rel}')
    caps = manifest.get('capabilities', [])
    if not is_lowercase_string_list(caps):
        errors.append('capabilities values must be lowercase strings')
    if 'web_streaming' in caps:
        if not any('preview_path' in t and str(t.get('preview_content_type', '')).startswith('audio/') for t in manifest.get('tracks', [])):
            errors.append('web_streaming example must contain an audio preview')
    if 'karaoke_scoring' in caps:
        refs = manifest.get('refs', {})
        if 'lyrics' not in refs or 'scoring' not in refs:
            errors.append('karaoke_scoring example must contain refs.lyrics and refs.scoring')
    if 'web_streaming' in caps:
        for track in manifest.get('tracks', []):
            if 'archive_path' in track and 'preview_path' in track:
                archive = pkg / track['archive_path']
                preview = pkg / track['preview_path']
                if archive.exists() and preview.exists() and sha256_file(archive) == sha256_file(preview):
                    errors.append('web_streaming example preview must not be byte-identical to the archive payload')

    if 'ai_editable' in caps:
        edits = manifest.get('edits', {})
        if 'edit_graph_path' not in edits:
            errors.append('ai_editable example must contain edits.edit_graph_path')
        else:
            graph_path = pkg / edits['edit_graph_path']
            if graph_path.exists():
                graph = load_json(graph_path)
                node_ids = {node.get('id') for node in graph.get('nodes', []) if isinstance(node, dict)}
                for edge in graph.get('edges', []):
                    if not isinstance(edge, dict):
                        errors.append('edit_graph edges must be objects')
                        continue
                    if edge.get('from') not in node_ids or edge.get('to') not in node_ids:
                        errors.append('edit_graph edges must reference existing node ids')
                        break
    return errors


def main() -> int:
    failed = False
    for pkg in sorted(ROOT.iterdir()):
        if not pkg.is_dir():
            continue
        errors = check_package(pkg)
        if errors:
            failed = True
            print(f'FAIL: {pkg.name}')
            for err in errors:
                print(f'  - {err}')
        else:
            print(f'OK: {pkg.name}')
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
