# AIM 1.20.0 Specification (Final)

> AIM = **Attribution & Ingestion Manifest for Music**  
> Purpose: an open **consumer-side audio engineering delivery format** for **scorable karaoke**, **AI-editable audio**, **WEB multi-track playback**, and **downstream rights / provenance workflows**.

---

# Cover Information

| Item | Value |
|---|---|
| Specification Name | AIM |
| Current Version | `1.20.0` |
| Container Identifier | `AIMPKG1` |
| Recommended Extension | `.aim` |
| Document Status | Final |
| Packaging Form | Directory Mode / Single-File Mode (ZIP) |

---

# A. Main Specification

## 1. Scope

**Purpose:** Define the intended scope and boundaries of AIM.

**1.1** AIM is used to describe a **consumer-side media engineering package**, not merely a compressed collection of audio tracks.

**1.2** AIM is intended for **delivery and downstream consumption** across:
- karaoke and singing-scoring engines,
- music-education applications,
- WEB multi-track preview and playback,
- AI-audio editing interchange,
- packaging outputs from upstream tools,
- rights, provenance, and ingestion workflows.

**1.3** AIM can carry:
- multi-track audio media,
- lyrics and scoring references,
- AI editing lineage and localized replacement patches,
- WEB previews and waveform indexes,
- packaging provenance and delivery policy metadata,
- references to external provenance artifacts such as C2PA manifests.

**1.4** AIM is **not** intended to be a full-fidelity replacement for DAW session interchange formats.

**1.5** AIM is **not** a signature, certificate, or authenticity-verification system by itself.

**1.6** This specification defines:
- the logical package directory structure,
- the authoritative fields of `aim/manifest.json`,
- format constraints for reference files, editing files, and waveform files,
- standard profile contracts for downstream interoperability,
- conformance requirements for writers, readers, and validators.

---

## 2. Normative Conventions

**Purpose:** Standardize keywords, authoritative sources, conflict arbitration, version comparison, and interpretation rules.

### 2.1 Keywords

**2.1.1** Keywords in this document are interpreted as follows:

- **MUST**
- **MUST NOT**
- **SHOULD**
- **SHOULD NOT**
- **MAY**

**2.1.2** If the main body conflicts with any appendix, readers, writers, and validators **MUST** follow the clauses in the main body.

### 2.2 List Inheritance Rules

**2.2.1** If a clause introduces a subsequent list using normative keywords such as `MUST`, `SHOULD`, or `MAY`, each list item inherits that normative level by default unless the item explicitly states otherwise.

**2.2.2** If a list is intended only as an example or explanation, its parent clause **SHOULD** explicitly use wording such as “examples”, “recommended values”, “optional values”, or similar language.

**2.2.3** Readers, writers, and validators **MUST NOT** interpret an “example list” as a closed enumeration unless the main text explicitly declares it to be a closed set.

### 2.3 Authoritative Sources

**2.3.1** The priority of semantic information sources inside an AIM package is:

1. `aim/manifest.json`
2. explicit path fields in `manifest.json`
3. target files referenced by those path fields
4. derived index files such as `aim/index.json`

**2.3.2** Readers **MUST NOT** infer semantics from filenames or directory names unless explicitly allowed by the main text.

### 2.4 Conflict Arbitration

**2.4.1** If `aim/index.json` conflicts with `aim/manifest.json`, readers **MUST** use `aim/manifest.json`.

**2.4.2** If `codec` conflicts with `content_type`, readers **MUST** use `content_type`.

**2.4.3** If `edges[]` conflicts with `derived_from`, readers **MUST** use `edges[]`.

**2.4.4** If `waveform.json` conflicts with a track object on `channels` or `window_ms`:
- if `waveform.json` exists, readers **MUST** use `waveform.json`;
- otherwise readers **MUST** use the track object.

**2.4.5** If `refs.scoring.target_track_id` conflicts with `media.score_target_track_id`, readers **MUST** use `refs.scoring.target_track_id` as the authoritative target track for scoring reference files.

**2.4.6** If a track declares `playback_role = "score_target"` and that conflicts with `flags.score_reference`, readers **MUST** use `playback_role = "score_target"` as the authoritative business marker.

**2.4.7** Writers **MUST** ensure semantic consistency for all redundant information above.

### 2.5 Version Rules

**2.5.1** `manifest.version` **MUST** be compared using **SemVer**.

**2.5.2** Readers **MUST NOT** compare versions using string lexicographic order.

**2.5.3** Internal file format versions (for example `waveform.json.version`) are independent from the AIM specification version.

**2.5.4** AIM 1.x readers **SHOULD** apply a liberal-reading principle to unknown fields and unknown profile values.

### 2.6 Extension Field Convention

**2.6.1** If a writer needs to attach custom fields outside the specification to any AIM object, it **SHOULD** use the `x_` prefix, for example `x_vendor_tag` or `x_app_context`.

**2.6.2** The `x_` prefix helps avoid naming conflicts with future standard fields.

**2.6.3** Readers **MUST** ignore all unknown fields, including `x_`-prefixed fields.

**2.6.4** Validators **SHOULD NOT** treat unknown fields as conformance errors, but **MAY** emit warnings for unknown fields without the `x_` prefix.

**2.6.5** Custom fields **MUST NOT** override or alter the semantics of fields defined by this specification.

---

## 3. Identification and Packaging

**Purpose:** Define the basic identifiers, signature file, and packaging modes of an AIM package.

| Item | Value | Level |
|---|---|---|
| Format Name | `AIM` | MUST |
| Current Spec Version | `1.20.0` | MUST |
| Container Identifier | `AIMPKG1` | MUST |
| File Extension | `.aim` | SHOULD |
| Packaging Form | Directory Mode / Single-File Mode | MAY |

### 3.1 Signature File

**3.1.1** Path: `aim/signature.txt`

**3.1.2** Content: `AIMPKG1\n`

**3.1.3** In both directory mode and single-file mode, `aim/signature.txt` **MUST** exist.

### 3.2 Liberal Reading Principle

**3.2.1** If a reader encounters `manifest.version > 1.20.0`, the reader:
1. **SHOULD** emit a warning;
2. **SHOULD** continue parsing known fields;
3. **MUST NOT** fail solely because unknown fields are present.

**3.2.2** If a reader encounters unknown `profiles[]` values, the reader **MUST NOT** fail solely because those values are unknown.

---

## 4. Design Principles

**Purpose:** Provide overall constraints for implementation and review.

**4.1** `tracks[]` **MUST** contain at least one track object.

**4.2** `aim/manifest.json` **MUST** be the sole authoritative source.

**4.3** AIM expresses a **media engineering delivery state**, not a simple collection of media files.

**4.4** Playback, scoring, preview, and editing **SHOULD** share a unified time basis.

**4.5** AIM prioritizes **consumer-side delivery and downstream interoperability** over full-fidelity authoring-session preservation.

**4.6** AIM is designed to **coexist** with DAW session formats, provenance formats, streaming protocols, and archival formats.

**4.7** `profiles[]` are intended to define concrete interoperability contracts; `capabilities[]` are intended to declare broad feature categories.

---

## 5. Logical Directory Structure

**Purpose:** Define the logical layout shared by directory mode and single-file mode.

```text
package.aim/
  aim/
    signature.txt
    manifest.json
    index.json

  tracks/
    <track_id>/
      audio.flac
      audio.opus
      preview.m4a
      peaks.bin
      waveform.json

  refs/
    lyrics/
      line_timing.json
      word_timing.json
    scoring/
      score_map.json
      pitch_ref.json
      rhythm_ref.json
    analysis/
      guidance.json
      structure_score.json
    provenance/
      content.c2pa
      ai_disclosure.json
      source_claims.json

  edits/
    edit_graph.json
    process/
      rvc_01.json
    patches/
      patch_0001.json

  rights/
    license.json

  assets/
    source_video.mp4
    mix_preview.opus
    poster.jpg
```

### 5.1 Existence Constraints

**5.1.1** `aim/manifest.json` **MUST** exist.

**5.1.2** `aim/signature.txt` **MUST** exist.

**5.1.3** `aim/index.json` **SHOULD** exist.

**5.1.4** `tracks/` **MUST** exist.

**5.1.5** `tracks[]` **MUST** contain at least one track object.

**5.1.6** `assets/` **MAY** exist.

**5.1.7** If `capabilities` includes `karaoke_scoring`, `refs/` **MUST** exist.

**5.1.8** If `capabilities` includes `ai_editable`, `edits/` **MUST** exist.

**5.1.9** If `capabilities` includes `web_streaming`, the `web` object **SHOULD** exist.

**5.1.10** If `rights.license_ref_path` exists, the `rights/` directory **SHOULD** exist.

### 5.2 Mode Constraints

**5.2.1** Directory mode is suitable for engineering directories, CDNs, and multi-file caches.

**5.2.2** Single-file mode uses ZIP as its carrier.

**5.2.3** In single-file mode, internal paths **MUST** follow the logical structure defined in this chapter.

---

## 6. `aim/manifest.json`

**Purpose:** Define the structure and field levels of the sole authoritative manifest file of an AIM package.

### 6.1 Top-Level Structure

```json
{
  "format": "aim",
  "magic": "AIMPKG1",
  "version": "1.20.0",

  "package": {},
  "media": {},
  "tracks": [],
  "assets": [],
  "refs": {},
  "edits": {},
  "web": {},
  "rights": {},
  "profiles": [],
  "capabilities": [],
  "integrity": {},
  "compatibility": {}
}
```

### 6.2 Top-Level Field Table

| Field | Type | Level | Description |
|---|---|---|---|
| `format` | string | MUST | Fixed value `aim` |
| `magic` | string | MUST | Fixed value `AIMPKG1` |
| `version` | string | MUST | AIM specification version |
| `package` | object | MUST | Package-level metadata |
| `media` | object | MUST | Global media metadata |
| `tracks` | array | MUST | Track array, at least one item |
| `assets` | array | MAY | Asset object array |
| `refs` | object | MAY | Reference-file path mapping |
| `edits` | object | MAY | Editing-file path mapping |
| `web` | object | MAY | WEB hints and capability declarations |
| `rights` | object | MAY | Delivery policy and licensing metadata |
| `profiles` | array | MAY | Interoperability profile declarations |
| `capabilities` | array | MAY | Broad capability declarations |
| `integrity` | object | MAY | Integrity information |
| `compatibility` | object | MAY | Compatibility information |

---

## 7. Top-Level Objects

**Purpose:** Define the fields and constraints of each top-level object in `manifest.json`.

### 7.1 `package`

| Field | Type | Level | Description |
|---|---|---|---|
| `package_id` | string | SHOULD | Unique package identifier |
| `title` | string | SHOULD | Package display title |
| `primary_artist` | string | SHOULD | Primary artist or creator display name |
| `language` | string | MAY | Primary language tag |
| `created_at` | string | SHOULD | ISO timestamp |
| `generator` | string | SHOULD | Generator name and version |
| `source_filename` | string | MAY | Source filename |
| `external_ids` | object | MAY | External business identifiers |
| `import` | object | MAY | Source-format and converter provenance |

#### 7.1.1 `package.external_ids`

Known open fields include:
- `isrc`
- `iswc`
- `upc`
- `catalog_number`

All fields are **MAY** and open for extension.

#### 7.1.2 `package.import`

| Field | Type | Level | Description |
|---|---|---|---|
| `source_format` | string | SHOULD | Upstream source format or export family |
| `source_tool` | string | MAY | Source tool name |
| `source_tool_version` | string | MAY | Source tool version |
| `converter` | string | MAY | Converter or packager name |
| `converter_version` | string | MAY | Converter or packager version |
| `import_profile` | string | MAY | Import profile name |
| `source_exported_at` | string | MAY | ISO timestamp of upstream export |

Rules:
- `package.import` is descriptive metadata only; it **MUST NOT** override authoritative package semantics.
- Writers **SHOULD** populate `package.import.source_format` when the package was converted from another ecosystem format.

### 7.2 `media`

| Field | Type | Level | Description |
|---|---|---|---|
| `duration_ms` | integer | MUST | Package duration |
| `sample_rate` | integer | SHOULD | Global reference sample rate |
| `channels` | integer | SHOULD | Global reference channel count |
| `alignment_ref` | string | SHOULD | Alignment reference clock |
| `score_target_track_id` | string | MAY | Package-level default scoring target track |
| `preview_mix_path` | string | MAY | Package-level mixed preview path |
| `preview_mix_content_type` | string | MAY | Mixed preview MIME type |
| `preview_mix_variants` | array | MAY | Alternate mixed preview variants |

**7.2.1** `media.preview_mix_path` is the sole authoritative path for the package-level default mixed preview.

**7.2.2** The `web` object **MUST NOT** re-declare `preview_mix_path`.

**7.2.3** If both `media.score_target_track_id` and `refs.scoring.target_track_id` exist, the writer **MUST** ensure they are equal; otherwise the package is invalid.

**7.2.4** When both exist and are consistent:
- `media.score_target_track_id` denotes the package-level default scoring target track;
- `refs.scoring.target_track_id` denotes the authoritative target track for scoring reference files.

**7.2.5** If a reader encounters a non-conforming package where `media.score_target_track_id` and `refs.scoring.target_track_id` differ, the reader **MUST** use `refs.scoring.target_track_id` as the authoritative scoring-reference target track.

**7.2.6** `media.duration_ms` defines the package-level timeline span, while `tracks[].duration_ms` defines the duration of an individual track. They are different semantic layers, and readers **MUST NOT** treat differences between them as a direct conflict.

**7.2.7** `media.alignment_ref` defines the package-level default alignment reference. If a track declares `tracks[].alignment_ref`, readers **MUST** use `tracks[].alignment_ref` for that track and ignore the default effect of `media.alignment_ref` for that track.

#### 7.2.8 `media.preview_mix_variants[]`

| Field | Type | Level | Description |
|---|---|---|---|
| `path` | string | MUST | In-package preview path |
| `content_type` | string | SHOULD | MIME type |
| `bitrate_kbps` | integer | MAY | Bitrate hint |
| `sample_rate` | integer | MAY | Sample rate |
| `channels` | integer | MAY | Channel count |
| `usage` | string | MAY | Intended usage, for example `default` or `streaming` |

Rules:
- If `preview_mix_variants[]` exists, all referenced files **MUST** exist.
- If `media.preview_mix_path` exists and `preview_mix_variants[]` exists, the path in `media.preview_mix_path` **SHOULD** match one item in `preview_mix_variants[]`.
- Readers **MAY** ignore `preview_mix_variants[]` and still be conforming if they support the default `media.preview_mix_path`.

### 7.3 `refs`

#### 7.3.1 `refs.lyrics`

| Field | Type | Level | Description |
|---|---|---|---|
| `target_track_id` | string | MAY / conditional MUST | Lyrics target track |
| `line_timing_path` | string | MAY | Line-level lyrics path |
| `word_timing_path` | string | MAY | Word-level lyrics path |

#### 7.3.2 `refs.scoring`

| Field | Type | Level | Description |
|---|---|---|---|
| `target_track_id` | string | MAY / conditional MUST | Scoring target track |
| `score_map_path` | string | MAY | Scoring segment map path |
| `pitch_ref_path` | string | MAY | Pitch reference path |
| `rhythm_ref_path` | string | MAY | Rhythm reference path |

#### 7.3.3 `refs.analysis`

| Field | Type | Level | Description |
|---|---|---|---|
| `guidance_path` | string | MAY | Guide-vocal / analysis path |
| `structure_score_path` | string | MAY | Structural score path |

#### 7.3.4 `refs.provenance`

| Field | Type | Level | Description |
|---|---|---|---|
| `c2pa_manifest_path` | string | MAY | Path to an attached external C2PA manifest or claim artifact |
| `disclosure_path` | string | MAY | Path to human- or machine-readable AI disclosure metadata |
| `source_claims_path` | string | MAY | Path to source-claim metadata |

#### 7.3.5 Rules

- If the `refs.lyrics` object exists, `refs.lyrics.target_track_id` **MUST** exist.
- If the `refs.scoring` object exists, `refs.scoring.target_track_id` **MUST** exist.
- If any path field exists, the referenced file **MUST** exist.
- `refs.provenance` is descriptive and referential; AIM **MUST NOT** be interpreted as normatively defining the internal semantics of C2PA or any external provenance specification.

### 7.4 `edits`

| Field | Type | Level | Description |
|---|---|---|---|
| `edit_graph_path` | string | MAY | Edit graph path |
| `has_patches` | boolean | MAY | Whether patches exist |
| `patches_dir` | string | MAY | Patch directory |
| `process_dir` | string | MAY | Directory containing auxiliary process parameter files |

#### 7.4.1 Rules

- If `edit_graph_path` exists, its file **MUST** exist.
- If `capabilities` includes `ai_editable`, `edit_graph_path` **MUST** exist.
- If `has_patches = true`, `patches_dir` **MUST** exist and contain at least one patch file.
- If `process_dir` exists, it **MUST** exist as a directory in the package.

### 7.5 `web`

| Field | Type | Level | Description |
|---|---|---|---|
| `has_track_previews` | boolean | MAY | Whether track previews exist |
| `streaming_hint` | string | MAY | Streaming-read hint |
| `index_authority` | string | MAY | Index authority marker |
| `default_preview_mode` | string | MAY | Preferred preview mode |
| `allow_waveform_lazy_load` | boolean | MAY | Whether waveform data may be lazy-loaded |

#### 7.5.1 Rules

- If the `web` object exists, `index_authority` **MUST** equal `"manifest"`.
- If `has_track_previews = true`, at least one track’s `preview_path` **MUST** exist.
- `web` is advisory only; it **MUST NOT** redefine authoritative media or track paths.

### 7.6 `rights`

| Field | Type | Level | Description |
|---|---|---|---|
| `license_ref_path` | string | MAY | Path to package-level license or delivery policy document |
| `ai_training_allowed` | boolean | MAY | Whether AI training use is allowed |
| `derivative_allowed` | boolean | MAY | Whether derivatives are allowed |
| `commercial_use_allowed` | boolean | MAY | Whether commercial use is allowed |
| `territory` | string or array | MAY | Applicable territory or territory list |
| `expires_at` | string | MAY | ISO timestamp for policy expiry |

Rules:
- If `license_ref_path` exists, the referenced file **MUST** exist.
- Missing `rights` fields **MUST NOT** be interpreted as permissive authorization.
- `rights` is descriptive delivery metadata and **MUST NOT** be interpreted as replacing underlying legal agreements.
- If `rights.ai_training_allowed = false`, validators **SHOULD** warn when AI-derived nodes are present but `nodes[].is_training_input` is omitted.

### 7.7 `profiles`

Recommended standard values:
- `aim.consumer_delivery.v1`
- `aim.karaoke.basic.v1`
- `aim.web_preview.basic.v1`
- `aim.ai_editable.basic.v1`
- `aim.c2pa.attached.v1`
- `aim.disclosure_ready.v1`
- `aim.signed.v1`

Rules:
- All values in `profiles` **MUST** be case-sensitive strings.
- Standard AIM profile names **SHOULD** use the `aim.` prefix.
- Vendor or experimental profile names **SHOULD** use an `x_` prefix or another stable namespace convention.
- Readers **MUST NOT** fail solely because a package declares an unknown profile.

### 7.8 `capabilities`

Recommended values:
- `karaoke_scoring`
- `ai_editable`
- `web_streaming`

Rules:
- All values in the `capabilities` array **MUST** be lowercase strings, and comparison is case-sensitive.
- Readers and validators **MUST NOT** perform case-insensitive matching on capability values.

### 7.9 `compatibility`

| Field | Type | Level |
|---|---|---|
| `recommended_reader_version` | string | MAY |
| `min_reader_version` | string | MAY |

### 7.10 `integrity`

| Field | Type | Level | Description |
|---|---|---|---|
| `package_sha256` | string | MAY | Digest of the full `.aim` byte stream |

### 7.11 `assets[]`

| Field | Type | Level | Description |
|---|---|---|---|
| `asset_id` | string | SHOULD | Asset identifier |
| `asset_type` | string | SHOULD | Semantic type |
| `archive_path` | string | MUST | In-package path |
| `content_type` | string | SHOULD | MIME type |
| `size_bytes` | integer | SHOULD | File size |
| `sha256` | string | MAY | Digest |

**7.11.1** `asset_type` **SHOULD** use semantic naming rather than MIME-style hybrid naming.

### 7.12 `tracks[]`

| Field | Type | Level | Description |
|---|---|---|---|
| `track_id` | string | MUST | Unique track identifier within the package |
| `label` | string | MAY | Display name |
| `category` | string | MAY | Category |
| `role` | string | MAY | Audio semantic role |
| `playback_role` | string | MAY | Business playback / scoring role |
| `archive_path` | string | MUST | Primary audio path |
| `codec` | string | MAY | Codec hint |
| `content_type` | string | SHOULD | MIME type |
| `size_bytes` | integer | SHOULD | File size |
| `sample_rate` | integer | SHOULD | Sample rate |
| `channels` | integer | SHOULD | Channel count |
| `bit_depth` | integer | MAY | Bit depth |
| `duration_ms` | integer | SHOULD | Duration |
| `start_offset_ms` | integer | MAY | Start offset |
| `alignment_ref` | string | MAY | Alignment reference |
| `preview_path` | string | MAY | Default WEB preview path |
| `preview_content_type` | string | MAY | Preview MIME type |
| `preview_variants` | array | MAY | Alternate track preview variants |
| `peaks_path` | string | MAY | Binary peaks path |
| `peaks_window_ms` | integer | MAY | Peaks window |
| `waveform_path` | string | MAY | JSON waveform path |
| `sha256` | string | MAY | Digest |
| `derived_from` | array | MAY | Redundant derived-source list |
| `flags` | object | MAY | Track flags |

#### 7.12.1 `track_id` Constraints

- **MUST** be unique within the package.
- Recommended character set: `[a-z0-9._-]`
- Recommended maximum length: 64

#### 7.12.2 `role` and `playback_role`

- `role` defines **what the track is** (a physical / semantic attribute describing the audio content itself).
- `playback_role` defines **how the business logic consumes it** (a logical / playback attribute describing runtime use).

Recommended `role` values (open for extension, not a closed enumeration):
- `lead_vocal`
- `backing_vocal`
- `harmony_vocal`
- `guide_vocal`
- `vocals_all`
- `accompaniment`
- `instrumental`
- `custom`

Recommended `playback_role` values (open for extension, not a closed enumeration):
- `lead`
- `harmony`
- `backing_mix`
- `default_mix`
- `accompaniment`
- `guide`
- `score_target`
- `hidden`
- `custom`

Notes:
- `vocals_all` and `instrumental` form a complementary pair: the sum of the two should be equivalent to the full mix at the audio level.
- `instrumental` explicitly means no vocals whatsoever, which differs from `accompaniment`.
- If `role` and `playback_role` conflict semantically, `playback_role` determines runtime behavior, while `role` remains an audio-semantic description only.

#### 7.12.3 `flags`

| Field | Type | Level | Description |
|---|---|---|---|
| `editable` | boolean | MAY | Whether editing is allowed |
| `score_reference` | boolean | MAY | Redundant flag indicating scoring reference track |
| `default_muted` | boolean | MAY | Whether muted by default |
| `web_preview` | boolean | MAY | Whether a WEB preview exists |

Rules:
- `playback_role = "score_target"` is the authoritative business marker for playback / scoring semantics.
- `flags.score_reference` is a redundant boolean hint field.
- If both exist, the writer **MUST** ensure semantic consistency.
- The same package **MUST NOT** contain multiple tracks that all declare `playback_role = "score_target"`.
- If the `refs.scoring` object exists and the package contains a track with `playback_role = "score_target"`, that track’s `track_id` **MUST** equal `refs.scoring.target_track_id`; violating this rule makes the package invalid.

#### 7.12.4 `codec` and `content_type`

- `content_type` is the authoritative format declaration.
- `codec` is a redundant hint field.
- If they conflict, readers **MUST** use `content_type`.
- Writers **MUST NOT** generate conflicting values.

#### 7.12.5 Track Preview

- If a track has a WEB preview file, the writer **MUST** explicitly declare it via `preview_path`.
- Readers **MUST NOT** infer preview files from filenames.
- If `flags.web_preview = true`, `preview_path` **MUST** exist.
- If `preview_path` exists, `preview_content_type` **SHOULD** exist and **SHOULD** start with `audio/`; if missing, readers **MAY** infer the format from the file extension.

#### 7.12.6 `preview_variants[]`

| Field | Type | Level | Description |
|---|---|---|---|
| `path` | string | MUST | In-package preview path |
| `content_type` | string | SHOULD | MIME type |
| `bitrate_kbps` | integer | MAY | Bitrate hint |
| `sample_rate` | integer | MAY | Sample rate |
| `channels` | integer | MAY | Channel count |
| `usage` | string | MAY | Intended usage, for example `default` or `streaming` |

Rules:
- If `preview_variants[]` exists, all referenced files **MUST** exist.
- If `preview_path` exists and `preview_variants[]` exists, the path in `preview_path` **SHOULD** match one item in `preview_variants[]`.

---

## 8. `aim/index.json`

**Purpose:** Define the non-authoritative status, recommended fields, and synchronization requirements of the index file.

### 8.1 Field Table

| Field | Type | Level | Description |
|---|---|---|---|
| `manifest_version` | string | SHOULD | Mirrors `manifest.version`, used for consistency checks |
| `title` | string | MAY | Mirror of `package.title` |
| `artist` | string | MAY | Legacy mirror of artist display field |
| `primary_artist` | string | MAY | Mirror of `package.primary_artist` |
| `language` | string | MAY | Mirror of `package.language` |
| `duration_ms` | integer | MAY | Package-level display duration |
| `score_target_track_id` | string | MAY | Mirror of the package-level default scoring target track |
| `track_count` | integer | MAY | Mirror of track count |
| `profiles` | array | MAY | Mirror of profile declarations |
| `capabilities` | array | MAY | Mirror of capability declarations |

Notes:
- `index.json` does not carry independent semantics; all fields are read-only mirrors of `manifest.json`.
- `artist` is a legacy convenience mirror and **SHOULD** equal `package.primary_artist` when both exist.

### 8.2 Rules

**8.2.1** `aim/index.json` is a derived index file and not an authoritative source.

**8.2.2** If `aim/index.json` exists and differs from `aim/manifest.json`, readers **MUST** use `aim/manifest.json`.

**8.2.3** If a writer generates `aim/index.json`, the writer **MUST** ensure that it stays synchronized with `aim/manifest.json`.

---

## 9. Lyrics Reference Files

**Purpose:** Define the minimum field sets and consistency rules for lyrics references.

### 9.1 `line_timing.json`

Required fields:

| Field | Type | Level |
|---|---|---|
| `version` | integer | MUST |
| `timebase` | string | MUST |
| `target_track_id` | string | MUST |
| `lines` | array | MUST |

### 9.2 `word_timing.json`

Required fields:

| Field | Type | Level |
|---|---|---|
| `version` | integer | MUST |
| `timebase` | string | MUST |
| `target_track_id` | string | MUST |
| `words` | array | MUST |

### 9.3 Element Fields

#### 9.3.1 `line_timing.json.lines[]`

| Field | Type | Level | Description |
|---|---|---|---|
| `line_id` | string | SHOULD | Line identifier for cross-reference |
| `start_ms` | integer | MUST | Line start time |
| `end_ms` | integer | MAY | Line end time |
| `text` | string | MUST | Line text |
| `language` | string | MAY | Language tag |

#### 9.3.2 `word_timing.json.words[]`

| Field | Type | Level | Description |
|---|---|---|---|
| `word_id` | string | SHOULD | Word identifier |
| `line_id` | string | MAY | Parent line identifier |
| `start_ms` | integer | MUST | Word start time |
| `end_ms` | integer | MAY | Word end time |
| `text` | string | MUST | Word text |
| `language` | string | MAY | Language tag |

### 9.4 Rules

- If the `refs.lyrics` object exists, `line_timing.json.target_track_id` and `word_timing.json.target_track_id` **MUST** match `refs.lyrics.target_track_id`.
- If `refs.lyrics` does not exist, the `target_track_id` inside each lyrics file is authoritative by itself, but **SHOULD** match `refs.scoring.target_track_id`.
- If `word_timing.json.words[].line_id` exists, its value **MUST** exactly match one line record in `line_timing.json`.
- If `lines[].end_ms` is missing, readers **SHOULD** infer it as the next line’s `start_ms`; for the last line, readers **SHOULD** use `media.duration_ms`.
- If `words[].end_ms` is missing, readers **SHOULD** infer it as the next word’s `start_ms`; for the last word in a line, readers **SHOULD** use that line’s `end_ms`.

---

## 10. Scoring Reference Files

**Purpose:** Define the minimum field sets and consistency rules required for scoring references.

### 10.1 Common Metadata Fields

`score_map.json`, `pitch_ref.json`, and `rhythm_ref.json` **MAY** declare the following common top-level fields:

| Field | Type | Level | Description |
|---|---|---|---|
| `generator` | string | MAY | Generator name |
| `generator_version` | string | MAY | Generator version |
| `method` | string | MAY | Generation method summary |
| `human_verified` | boolean | MAY | Whether a human has verified the reference |
| `generated_at` | string | MAY | ISO timestamp |

These fields are descriptive metadata only and **MUST NOT** alter the required semantics of the reference files.

### 10.2 `score_map.json`

Required fields:

| Field | Type | Level |
|---|---|---|
| `version` | integer | MUST |
| `timebase` | string | MUST |
| `target_track_id` | string | MUST |
| `segments` | array | MUST |

#### 10.2.1 `score_map.json.segments[]`

| Field | Type | Level | Description |
|---|---|---|---|
| `segment_id` | string | SHOULD | Segment identifier |
| `line_id` | string | MAY | Related lyrics line identifier |
| `start_ms` | integer | MUST | Segment start time |
| `end_ms` | integer | MAY | Segment end time |
| `text` | string | MAY | Segment text |
| `score_weight` | number | MAY | Scoring weight |
| `pitch_required` | boolean | MAY | Whether pitch scoring applies |
| `rhythm_required` | boolean | MAY | Whether rhythm scoring applies |
| `breath_detection_enabled` | boolean | MAY | Whether breath detection applies |

Rules:
- `target_track_id` **MUST** match `refs.scoring.target_track_id`.
- If `score_map.segments[].line_id` exists, it **MUST** exactly match one line record in `line_timing.json`.
- Recommended range for `score_weight` is `[0,1]`, default `1.0`.
- If all `segments[]` have `score_weight = 0`, readers **SHOULD** treat all segments as equally weighted.

### 10.3 `pitch_ref.json`

Field table:

| Field | Type | Level | Description |
|---|---|---|---|
| `version` | integer | MUST | Internal file format version |
| `timebase` | string | MUST | Time base, fixed as `ms` |
| `target_track_id` | string | MUST | Scoring target track |
| `frame_hz` | number | SHOULD | Sampling frame rate |
| `f0` | array | MUST | Fundamental-frequency frame array |

#### 10.3.1 `pitch_ref.json.f0[]`

| Field | Type | Level | Description |
|---|---|---|---|
| `t_ms` | integer | MUST | Frame timestamp in milliseconds |
| `hz` | number | MUST | Fundamental frequency in Hz |
| `voiced` | boolean | MUST | Whether the frame is voiced |
| `confidence` | number | MAY | F0 confidence, recommended range `[0,1]` |

Rules:
- `target_track_id` **MUST** match `refs.scoring.target_track_id`.
- If `frame_hz` exists, its value **MUST** be positive (`frame_hz > 0`).
- Frames in `f0[]` **MUST** be strictly increasing by `t_ms`.
- If `frame_hz` exists, then for frame `n`:
  `|f0[n].t_ms − (f0[0].t_ms + round(n × 1000.0 / frame_hz))| ≤ 1`
- If `frame_hz` does not exist, readers **MUST** parse frame-by-frame according to the actual `t_ms` sequence in `f0[]`.

### 10.4 `rhythm_ref.json`

Required fields:

| Field | Type | Level |
|---|---|---|
| `version` | integer | MUST |
| `timebase` | string | MUST |
| `target_track_id` | string | MUST |
| `anchors` | array | MUST |

#### 10.4.1 `rhythm_ref.json.anchors[]`

| Field | Type | Level | Description |
|---|---|---|---|
| `anchor_id` | string | SHOULD | Anchor identifier |
| `t_ms` | integer | MUST | Expected anchor timestamp |
| `kind` | string | MUST | Anchor type; known values: `onset` and `offset` |
| `line_id` | string | MAY | Related lyrics line identifier |
| `word_id` | string | MAY | Related word identifier |
| `tolerance_ms` | integer | MAY | Allowed timing deviation in milliseconds |

Rules:
- `target_track_id` **MUST** match `refs.scoring.target_track_id`.

---

## 11. Provenance Reference Files

**Purpose:** Define the handling boundary for attached provenance artifacts.

### 11.1 General Rule

AIM **MAY** attach provenance-related artifacts through `refs.provenance.*_path`.

### 11.2 Boundary Rule

AIM 1.20 **DOES NOT** normatively define:
- the internal C2PA claim model,
- signature verification,
- certificate chains,
- provenance trust validation.

### 11.3 Reader Rule

Readers **MAY** surface, ignore, or separately validate provenance artifacts according to product policy, but **MUST NOT** treat the mere absence of `refs.provenance` as a core AIM conformance failure unless a declared profile requires it.

---

## 12. AI Editing Files

**Purpose:** Define the minimum rules for edit lineage and localized replacement.

### 12.1 `edit_graph.json`

Top-level fields:

| Field | Type | Level |
|---|---|---|
| `version` | integer | MUST |
| `nodes` | array | MUST |
| `edges` | array | MUST |

#### 12.1.1 `nodes[]`

| Field | Type | Level | Description |
|---|---|---|---|
| `id` | string | MUST | Unique node identifier within the package |
| `type` | string | MUST | Node type |
| `track_id` | string | MAY | Related track identifier |
| `derived_from` | array | MAY | Redundant list of source node IDs |
| `model` | string | MAY | Generating model name |
| `model_version` | string | MAY | Generating model version |
| `is_training_input` | boolean | MAY | Whether this node's content is allowed or intended as AI training input |
| `process` | object | MAY | Process metadata |

Known legal values for `nodes[].type` (open for extension):

| Value | Meaning | Apple disclosure hint | DDEX disclosure hint |
|---|---|---|---|
| `track` | Original source-track node | none | Original / non-AI |
| `derived_track` | Track node derived from other nodes without standard AI classification | none | Derived / implementation-specific |
| `ai_generated` | Track or segment primarily generated by an AI model from prompt, description, symbolic input, or similar source | `Track` | `AIGenerator` |
| `ai_converted` | Existing audio transformed by an AI model, such as voice conversion or timbre transfer | `Track` (partial) | `AIConverter` |
| `ai_enhanced` | Existing audio materially altered by AI enhancement such as denoise, dereverb, restoration, or corrective processing | usually omit unless materially generative | `AIEnhancer` |
| `ai_extended` | Existing audio extended, continued, infilled, or completed by an AI model | `Track` (partial) | `AIExtender` |

Rules:
- `nodes[].type` describes **what kind of output artifact a node is**.
- `nodes[].process.kind` describes **how that artifact was produced**.
- The two fields are orthogonal and **MUST NOT** be treated as interchangeable.

#### 12.1.2 `nodes[].process`

| Field | Type | Level | Description |
|---|---|---|---|
| `kind` | string | MAY | Process kind |
| `tool` | string | MAY | Tool name |
| `tool_version` | string | MAY | Tool version |
| `model` | string | MAY | Model name |
| `model_version` | string | MAY | Model version |
| `model_hash` | string | MAY | Hash or stable identifier for the exact model artifact |
| `prompt_summary` | string | MAY | Redacted or summarized generation context |
| `inference_params` | object | MAY | Key inference parameters such as seed or guidance settings |
| `human_verified` | boolean | MAY | Whether process output was human-verified |
| `params_path` | string | MAY | Path to auxiliary parameter metadata |

Recommended `process.kind` values (open for extension):
- `import`
- `separation`
- `voice_conversion`
- `pitch_correction`
- `lyrics_alignment`
- `midi_extraction`
- `denoise`
- `dereverb`
- `mastering`
- `mixdown`
- `manual_edit`

Rules:
- If `params_path` exists, the referenced file **MUST** exist.
- `nodes[].process` is descriptive metadata only; edge semantics remain authoritative in `edges[]`.
- `model_hash`, `prompt_summary`, and `inference_params` are descriptive provenance hints and **MAY** be redacted, summarized, or omitted when confidentiality, safety, or licensing requires it.

#### 12.1.3 `edges[]`

| Field | Type | Level | Description |
|---|---|---|---|
| `from` | string | MUST | Source node `id` |
| `to` | string | MUST | Target node `id` |
| `kind` | string | MUST | Relationship type |

Known legal values for `edges[].kind` (open for extension):

| Value | Meaning |
|---|---|
| `derived_from` | The target node is derived from the source node |

Rules:
- `edges[]` **MUST** exist.
- `derived_from` may be used as a redundant shortcut field.
- Readers **MUST** use `edges[]` as authoritative.
- Writers **MUST** ensure semantic consistency between the two.
- If a `derived_track` node exists in `edit_graph.json`, that node’s `track_id` **MUST** exist in `tracks[]`.
- All node `id` values referenced by `edges[]` **MUST** exist in `nodes[]`.

### 12.2 `patches/*.json`

Top-level fields:

| Field | Type | Level | Description |
|---|---|---|---|
| `version` | integer | MUST | Internal file format version |
| `patch_id` | string | SHOULD | Unique patch identifier |
| `target_track_id` | string | MUST | Target track being replaced |
| `replacement_track_id` | string | MUST | Replacement source track |
| `op` | string | MUST | Operation type; known value: `replace_range` |
| `segments` | array | MUST | Replacement time-range list |

#### 12.2.1 `segments[]`

| Field | Type | Level |
|---|---|---|
| `start_ms` | integer | MUST |
| `end_ms` | integer | MUST |

Rules:
- `replacement_track_id` **MUST** point to a track already declared in `tracks[]`.
- `target_track_id` **MUST** point to a track already declared in `tracks[]`.

---

## 13. Waveform and Peak Indexes

**Purpose:** Define the role boundaries of JSON waveforms and binary peak indexes.

### 13.1 `waveform.json`

Field table:

| Field | Type | Level |
|---|---|---|
| `version` | integer | MUST |
| `timebase` | string | MUST |
| `channels` | integer | MUST |
| `window_ms` | integer | MUST |
| `peaks` | array | MUST |

Rules:
- `waveform.json.version` is the internal file format version and is unrelated to the AIM specification version.
- AIM 1.20 recommends `version: 3`.

**13.1.1** Meaning of each `version` value:

| version | Format description |
|---|---|
| `1` | legacy flat float array format |
| `2` | object-array format whose multi-channel inner field is named `channels` |
| `3` | object-array format whose multi-channel inner field is named `per_channel` |

Reader compatibility rules for old versions:
- When encountering `version: 1`, readers **SHOULD** emit a warning and **MAY** degrade the flat-array values into directionless per-frame peaks.
- When encountering `version: 2`, readers **SHOULD** emit a warning and **MAY** treat the inner `channels` field as `per_channel` for compatibility.
- When encountering `version > 3`, readers **SHOULD** emit a warning and attempt best-effort parsing under the liberal reading principle.

**13.1.2** Data model for `version: 3`

When `channels = 1`, each `peaks[]` element **MUST** use:

```json
{
  "t_ms": 0,
  "min": -0.12,
  "max": 0.15
}
```

When `channels > 1`, each `peaks[]` element **MUST** use:

```json
{
  "t_ms": 0,
  "per_channel": [
    {"min": -0.12, "max": 0.15},
    {"min": -0.10, "max": 0.13}
  ]
}
```

Constraints:
1. the length of `per_channel` **MUST** equal the top-level `channels`;
2. in multi-channel mode, a single element **MUST NOT** also use top-level `min` / `max`;
3. when `channels = 1`, an element **MUST NOT** use `per_channel`;
4. readers **MUST** parse this in per-channel mode.

### 13.2 `peaks.bin`

- Data type: `float32`
- Byte order: little-endian

**13.2.1** Each frame **MUST** write `(min, max)` pairs in channel order.

**13.2.2** Single-channel frame layout: `min0, max0`.

**13.2.3** Stereo frame layout: `min0, max0, min1, max1`.

**13.2.4** N-channel frame layout: `min0, max0, min1, max1, ... , minN-1, maxN-1`.

**13.2.5** Frame size in bytes = `channels × 2 × 4`.

**13.2.6** Total frame count **MUST** be computed as `file_size_bytes / (channels × 2 × 4)`.

**13.2.7** If the file size is not divisible by the frame size, the file is invalid.

---

## 14. Profiles and Conformance Subsets

**Purpose:** Define standard profile contracts and minimum conformance subsets.

### 14.1 Karaoke Conformance

If `capabilities` includes `karaoke_scoring`, the package **MUST** satisfy all of the following:

1. the `refs` object exists;
2. the `refs.lyrics` object exists;
3. the `refs.scoring` object exists;
4. `media.score_target_track_id` exists;
5. `refs.lyrics.target_track_id` exists;
6. `refs.scoring.target_track_id` exists;
7. `media.score_target_track_id` equals `refs.scoring.target_track_id`;
8. `refs.lyrics.line_timing_path` exists;
9. `refs.lyrics.word_timing_path` exists;
10. `refs.scoring.score_map_path` exists;
11. at least one of `refs.scoring.pitch_ref_path` or `refs.scoring.rhythm_ref_path` exists.

### 14.2 Minimum Multi-Track Playback Package

A minimum multi-track playback package **MUST** satisfy all of the following:

1. `aim/manifest.json` exists;
2. `tracks[]` contains at least one track object;
3. at least one playable audio file exists.

**14.2.1** In this specification, a “playable audio file” means either:
- a file referenced by `tracks[].archive_path` whose `content_type` starts with `audio/`; or
- a file referenced by `tracks[].preview_path` whose `preview_content_type` starts with `audio/`.

### 14.3 Minimum Karaoke Scoring Package

A minimum karaoke scoring package **MUST** satisfy all of the following:
1. it satisfies 14.2;
2. `capabilities` includes `karaoke_scoring`;
3. it satisfies 14.1.

### 14.4 Minimum WEB Streaming Package

A minimum WEB streaming package **MUST** satisfy all of the following:
1. it satisfies 14.2;
2. `capabilities` includes `web_streaming`;
3. at least one track has `preview_path`, and that track’s `preview_content_type` starts with `audio/`.

### 14.5 Minimum AI-Editable Package

A minimum AI-editable package **MUST** satisfy all of the following:
1. it satisfies 14.2;
2. `capabilities` includes `ai_editable`;
3. `edits.edit_graph_path` exists;
4. at least one of the following is true:
   - `edit_graph.json` contains at least one `derived_track` node;
   - the `patches/` directory contains at least one patch file.

### 14.6 Standard Profiles

#### 14.6.1 `aim.consumer_delivery.v1`

A package declaring this profile **MUST** satisfy:
1. `package.title` exists;
2. `package.primary_artist` exists;
3. it satisfies 14.2;
4. at least one of `media.preview_mix_path` or `tracks[].preview_path` exists.

#### 14.6.2 `aim.karaoke.basic.v1`

A package declaring this profile **MUST** satisfy:
1. it satisfies 14.3;
2. `package.title` exists;
3. `package.primary_artist` exists.

#### 14.6.3 `aim.web_preview.basic.v1`

A package declaring this profile **MUST** satisfy:
1. it satisfies 14.4;
2. at least one of `media.preview_mix_path` or `tracks[].preview_path` exists.

#### 14.6.4 `aim.ai_editable.basic.v1`

A package declaring this profile **MUST** satisfy:
1. it satisfies 14.5;
2. `edit_graph.json` contains at least one `derived_track` node or one node with `process.kind`.

#### 14.6.5 `aim.c2pa.attached.v1`

A package declaring this profile **MUST** satisfy:
1. `refs.provenance.c2pa_manifest_path` exists;
2. the referenced file exists inside the package or at the declared external location;
3. the package **MUST NOT** imply that authenticity, trust, or signature verification succeeded merely because the pointer exists.

#### 14.6.6 `aim.disclosure_ready.v1`

A package declaring this profile **MUST** satisfy:
1. it satisfies `aim.consumer_delivery.v1`;
2. at least one of the following is true:
   - `refs.provenance.disclosure_path` exists;
   - `edit_graph.json` contains at least one node whose `type` is one of `ai_generated`, `ai_converted`, `ai_enhanced`, or `ai_extended`;
   - the package explicitly carries a no-AI disclosure document via `refs.provenance.disclosure_path`;
3. if any AI-classified node exists, at least one of `nodes[].process.model`, `nodes[].model`, or `nodes[].process.model_hash` exists for that node family.

This profile is intended as the default interoperability marker for disclosure-oriented delivery packages and pre-submission QA workflows.

#### 14.6.7 `aim.signed.v1`

A package declaring this profile **MUST** satisfy:
1. it satisfies `aim.disclosure_ready.v1`;
2. `refs.provenance.c2pa_manifest_path` exists;
3. `integrity.package_sha256` exists.

This profile signals attached integrity and provenance references, but readers **MUST NOT** infer successful external verification unless such verification has actually been performed.

---

## 15. Conformance Parties

**Purpose:** Define the conformance responsibilities of writers, readers, and validators.

### 15.1 Writer Conformance

Writers **MUST** ensure:
1. `aim/manifest.json` and `aim/index.json` (if present) are synchronized;
2. `tracks[]` contains at least one track object;
3. `derived_from` and `edges[]` are semantically consistent;
4. `codec` does not conflict with `content_type`;
5. `replacement_track_id` points to a track declared in `tracks[]`;
6. all path fields appearing in `tracks[]`, `assets[]`, `refs`, `edits`, `rights`, and `web` point to files that truly exist;
7. custom extension fields **SHOULD** use the `x_` prefix;
8. all path fields **MUST NOT** contain path traversal sequences such as `../` or `..\`, nor absolute paths such as `/...` or `C:\...`;
9. if `profiles[]` are declared, the package satisfies the corresponding declared profile contracts;
10. if both `package.primary_artist` and `index.artist` are written, the values **SHOULD** remain semantically consistent.

### 15.2 Reader Conformance

Readers **MUST** follow these rules:
1. use `aim/manifest.json` as the authoritative source;
2. ignore unknown fields, including `x_` extension fields;
3. warn on higher versions and parse known fields on a best-effort basis;
4. when `content_type` conflicts with `codec`, use `content_type`;
5. parse `peaks.bin` `channels/window_ms` according to the rules in this specification;
6. tolerate unknown `profiles[]` values without failing the package solely for that reason.

### 15.3 Validator Conformance

Validators **SHOULD** at least check:
1. existence of required files and paths;
2. uniqueness of `track_id`;
3. consistency of `codec/content_type`;
4. consistency of `edges[]/derived_from`;
5. consistency between karaoke / WEB / AI capability declarations and the corresponding minimum conformance subsets;
6. if both exist, `media.score_target_track_id` and `refs.scoring.target_track_id` must be equal;
7. if a track with `playback_role = "score_target"` exists, its `track_id` must match `refs.scoring.target_track_id`, and there must be no duplicate declaration within the same package;
8. if `frame_hz` exists, check that it is positive, that `f0[]` is strictly increasing, and that each frame’s `t_ms` satisfies the ±1 ms rule;
9. all path fields **MUST NOT** contain `../`, `..\`, or absolute-path prefixes;
10. `peaks.bin` file size must be divisible by the frame size;
11. all values in the `capabilities` array are lowercase strings;
12. if a declared standard profile is present, validate the package against that profile.

---

# B. AI Disclosure Field Cross-Reference (Informative)

This appendix provides a non-normative cross-reference between AIM disclosure-oriented fields and common downstream disclosure targets. It is intended to support interoperable export, validator guidance, and implementation consistency. Where downstream ecosystems evolve, implementers **SHOULD** treat this appendix as guidance anchored to the current AIM 1.20 model and refine mappings in later 1.x releases.

## B.1 AIM node classification to Apple `<ai_transparencies>`

| AIM source | Suggested Apple export | Notes |
|---|---|---|
| `nodes[].type = ai_generated` | `<ai_transparency value="Track"/>` | Use when the released track or a material portion is AI-generated |
| `nodes[].type = ai_converted` | `<ai_transparency value="Track"/>` | Typically partial AI involvement in released vocal or track content |
| `nodes[].type = ai_enhanced` | usually omit | Enhancement-only workflows may fall below a material-generation threshold; implementations should follow product policy |
| `nodes[].type = ai_extended` | `<ai_transparency value="Track"/>` | Use when AI materially extends or completes released content |

## B.2 AIM node classification to DDEX AI-credit concepts

| AIM source | Suggested DDEX concept | Notes |
|---|---|---|
| `nodes[].type = ai_generated` | AI generator contribution | Usually paired with a generated resource or contributor record |
| `nodes[].type = ai_converted` | AI conversion contribution | Suitable for voice-conversion or timbre-transfer style workflows |
| `nodes[].type = ai_enhanced` | AI enhancement contribution | Suitable for denoise, dereverb, restoration, repair, or corrective workflows |
| `nodes[].type = ai_extended` | AI extension contribution | Suitable for continuation, infill, or completion workflows |
| `nodes[].process.model` / `nodes[].process.model_hash` | model/tool identifier | Use as the basis for model-identification fields where supported |
| `tracks[].role` | resource/contributor role context | Used together with node classification to determine the exported DDEX role granularity |

## B.3 AIM provenance references to EU Article 50-style machine-readable disclosure

| AIM source | Suggested disclosure JSON basis | Notes |
|---|---|---|
| `refs.provenance.disclosure_path` | primary machine-readable disclosure artifact | Preferred explicit disclosure document |
| `edit_graph.nodes[].type` | AI-involvement classification | Use when generating derived disclosure from package structure |
| `nodes[].process.model_hash` | model identity hint | Optional but useful for traceability |
| `nodes[].process.prompt_summary` | generation-context summary | May be redacted or summarized |
| `nodes[].is_training_input` | training-input declaration | Useful where contractual or policy disclosures require it |

## B.4 AIM provenance reference to C2PA pointer

| AIM source | Suggested interpretation | Notes |
|---|---|---|
| `refs.provenance.c2pa_manifest_path` | pointer to attached external C2PA manifest or claim artifact | AIM does not define internal C2PA claim semantics and does not itself perform verification |

---

# C. Validation Appendix

## C.1 Semantic Source Matrix

| Semantic Item | Authoritative Field / File | Consistency Mirror / Secondary Source | Conflict Arbitration |
|---|---|---|---|
| Package version | `manifest.version` | `index.manifest_version` | `manifest` wins |
| Package title | `package.title` | `index.title` | `manifest` wins |
| Primary artist | `package.primary_artist` | `index.primary_artist` / `index.artist` | `manifest` wins |
| Package mixed preview | `media.preview_mix_path` | `media.preview_mix_variants[]` | default path wins |
| Scoring target track (scoring reference) | `refs.scoring.target_track_id` | `target_track_id` inside scoring files | `refs.scoring` wins |
| Default scoring track (package level) | `media.score_target_track_id` | none | if it conflicts with `refs.scoring.target_track_id`, readers follow Section 2.4 |
| Lyrics target track | `refs.lyrics.target_track_id` | `target_track_id` inside lyrics files | `refs.lyrics` wins |
| Track format | `content_type` | `codec` | `content_type` wins |
| Editing lineage | `edges[]` | `derived_from` | `edges[]` wins |
| AI artifact classification | `edit_graph.nodes[].type` | `edit_graph.nodes[].process.kind` | `nodes[].type` wins for disclosure mapping; `process.kind` remains descriptive detail |
| Waveform channel count | `waveform.json.channels` | track `channels` | `waveform` wins |
| Waveform window | `waveform.json.window_ms` | `peaks_window_ms` | `waveform` wins |

## C.2 Existence Matrix

| Capability / Profile | Required manifest fields | Required files / paths |
|---|---|---|
| Multi-track playback | `tracks[]` | At least one playable audio file |
| Karaoke scoring | `media.score_target_track_id`, `refs.lyrics.*`, `refs.scoring.*` | lyrics files and scoring files |
| WEB streaming | At least one track preview | At least one audio file referenced by `preview_path` |
| AI editable | `edits.edit_graph_path` | `edit_graph.json`, plus one `derived_track` node or patch file |
| `aim.consumer_delivery.v1` | `package.title`, `package.primary_artist` | playable audio and at least one preview |
| `aim.c2pa.attached.v1` | `refs.provenance.c2pa_manifest_path` | attached provenance file |
| `aim.disclosure_ready.v1` | `package.title`, `package.primary_artist`, disclosure metadata or AI-classified nodes | playable audio, at least one preview, and disclosure basis |
| `aim.signed.v1` | all `aim.disclosure_ready.v1` fields plus `integrity.package_sha256` | disclosure basis and attached provenance file |

## C.3 Invalid Cases

The following are invalid and validators **MUST** report them as errors:
1. missing `aim/manifest.json`;
2. missing `aim/signature.txt`;
3. duplicate `track_id`;
4. a path field that escapes the package root;
5. `refs.scoring.target_track_id` that does not exist in `tracks[]` when a scoring target track is declared in track business roles;
6. declared standard profile requirements not satisfied;
7. a referenced file path that does not exist.

---

# D. Compatibility Notes

## D.1 AIM 1.19.x to 1.20.0

AIM 1.20.0 remains within the AIM 1.x compatibility promise. 1.x releases **MUST NOT** introduce breaking changes to required package structure or invalidate previously conforming 1.x packages without an explicit deprecation process and migration guidance.

### Additive Changes
The following are additive in 1.20:
- `package.title`
- `package.primary_artist`
- `package.language`
- `package.external_ids`
- `package.import`
- `refs.provenance`
- `rights`
- `profiles`
- `media.preview_mix_variants`
- `tracks[].preview_variants`
- `nodes[].process`
- common scoring metadata fields

### Deprecation Guidance
When a field or convention is superseded within 1.x, writers **SHOULD** continue emitting the older form for at least one full minor release unless the specification explicitly states otherwise, and validators **SHOULD** report such cases as warnings before errors.

### Reader Guidance
AIM 1.19.x readers encountering 1.20 packages **SHOULD** ignore unknown fields and continue parsing known fields according to the liberal reading principle.

### Writer Guidance
Writers upgrading from 1.19.x **SHOULD**:
1. move display identity into `package.title` and `package.primary_artist`;
2. keep `index.json` synchronized as a mirror;
3. use `profiles[]` for interoperability contracts rather than overloading `capabilities[]`;
4. use `refs.provenance` for attached provenance artifacts instead of custom ad hoc fields.

---

# E. Non-Normative Example Manifest Skeleton

```json
{
  "format": "aim",
  "magic": "AIMPKG1",
  "version": "1.20.0",
  "package": {
    "package_id": "pkg_demo_001",
    "title": "Demo Song",
    "primary_artist": "Demo Artist",
    "language": "en",
    "created_at": "2026-04-20T10:00:00Z",
    "generator": "aim-packager/1.20.0",
    "import": {
      "source_format": "suno_export",
      "source_tool": "suno",
      "converter": "suno-to-aim",
      "converter_version": "0.1.0"
    }
  },
  "media": {
    "duration_ms": 180000,
    "sample_rate": 48000,
    "channels": 2,
    "alignment_ref": "timeline_ms",
    "score_target_track_id": "lead_vocal",
    "preview_mix_path": "assets/mix_preview.opus",
    "preview_mix_content_type": "audio/ogg"
  },
  "tracks": [],
  "refs": {
    "provenance": {
      "c2pa_manifest_path": "refs/provenance/content.c2pa"
    }
  },
  "rights": {
    "ai_training_allowed": false,
    "derivative_allowed": true
  },
  "profiles": [
    "aim.consumer_delivery.v1"
  ],
  "capabilities": [
    "web_streaming"
  ]
}
```
