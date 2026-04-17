# AIM 1.19.2 Specification

> AIM = **Audio Interchange for Music**  
> Purpose: a media engineering format that uniformly supports **scorable karaoke**, **AI-editable audio**, and **WEB multi-track playback**.

---

# Cover Information

| Item | Value |
|---|---|
| Specification Name | AIM |
| Current Version | `1.19.2` |
| Container Identifier | `AIMPKG1` |
| Recommended Extension | `.aim` |
| Document Status | Final |
| Packaging Form | Directory Mode / Single-File Mode (ZIP) |

---

# A. Main Specification

## 1. Scope

**Purpose:** Define the intended scope and boundaries of AIM.

**1.1** AIM is used to describe a **media engineering package**, not merely a compressed collection of audio tracks.  
**1.2** AIM can carry multi-track audio media, lyrics and scoring references, AI editing lineage and patches, and WEB-side previews and waveform indexes.  
**1.3** This specification defines:
- the logical package directory structure
- the authoritative fields of `aim/manifest.json`
- format constraints for reference files, editing files, and waveform files
- conformance requirements for writers, readers, and validators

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
3. derived index files such as `aim/index.json`

**2.3.2** Readers **MUST NOT** infer semantics from filenames or directory names unless explicitly allowed by the main text.

### 2.4 Conflict Arbitration

**2.4.1** If `aim/index.json` conflicts with `aim/manifest.json`, readers **MUST** use `aim/manifest.json`.  
**2.4.2** If `codec` conflicts with `content_type`, readers **MUST** use `content_type`.  
**2.4.3** If `edges[]` conflicts with `derived_from`, readers **MUST** use `edges[]`.  
**2.4.4** If `waveform.json` conflicts with a track object on `channels` or `window_ms`:
- if `waveform.json` exists, readers **MUST** use `waveform.json`;
- otherwise readers **MUST** use the track object.

**2.4.5** Writers **MUST** ensure semantic consistency for all redundant information above.

### 2.5 Version Rules

**2.5.1** `manifest.version` **MUST** be compared using **SemVer**.  
**2.5.2** Readers **MUST NOT** compare versions using string lexicographic order.  
**2.5.3** Internal file format versions (for example `waveform.json.version`) are independent from the AIM specification version.

### 2.6 Extension Field Convention

**2.6.1** If a writer needs to attach custom fields outside the specification to any AIM object, it **SHOULD** use the `x_` prefix, for example `x_vendor_tag` or `x_app_context`.  
**2.6.2** The `x_` prefix helps avoid naming conflicts with future standard fields.  
**2.6.3** Readers **MUST** ignore all unknown fields, including `x_`-prefixed fields.  
**2.6.4** Validators **SHOULD NOT** treat unknown fields as conformance errors, but **MAY** emit warnings for unknown fields without the `x_` prefix.  
**2.6.5** Custom fields must not override or alter the semantics of fields defined by this specification.

---

## 3. Identification and Packaging

**Purpose:** Define the basic identifiers, signature file, and packaging modes of an AIM package.

| Item | Value | Level |
|---|---|---|
| Format Name | `AIM` | MUST |
| Current Spec Version | `1.19.2` | MUST |
| Container Identifier | `AIMPKG1` | MUST |
| File Extension | `.aim` | SHOULD |
| Packaging Form | Directory Mode / Single-File Mode | MAY |

### 3.1 Signature File

**3.1.1** Path: `aim/signature.txt`  
**3.1.2** Content: `AIMPKG1\n`  
**3.1.3** In both directory mode and single-file mode, `aim/signature.txt` **MUST** exist.

### 3.2 Liberal Reading Principle

**3.2.1** If a reader encounters `manifest.version > 1.19.2`, the reader:
1. **SHOULD** emit a warning;
2. **SHOULD** continue parsing known fields;
3. **MUST NOT** fail solely because unknown fields are present.

---

## 4. Design Principles

**Purpose:** Provide overall constraints for implementation and review.

**4.1** `tracks[]` **MUST** contain at least one track object.  
**4.2** `aim/manifest.json` **MUST** be the sole authoritative source.  
**4.3** `track_id` **MAY** use any valid business-defined name.  
**4.4** Playback, scoring, and editing **SHOULD** share a unified time basis.  
**4.5** AIM expresses a **media engineering state**, not a simple collection of media files.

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

  edits/
    edit_graph.json
    patches/
      patch_0001.json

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
  "version": "1.19.2",

  "package": {},
  "media": {},
  "tracks": [],
  "assets": [],
  "refs": {},
  "edits": {},
  "web": {},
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
| `capabilities` | array | MAY | Capability declarations |
| `integrity` | object | MAY | Integrity information |
| `compatibility` | object | MAY | Compatibility information |

---

## 7. Top-Level Objects

**Purpose:** Define the fields and constraints of each top-level object in `manifest.json`.

### 7.1 `package`

| Field | Type | Level | Description |
|---|---|---|---|
| `package_id` | string | SHOULD | Unique package identifier |
| `created_at` | string | SHOULD | ISO timestamp |
| `generator` | string | SHOULD | Generator name and version |
| `source_filename` | string | MAY | Source filename |

### 7.2 `media`

| Field | Type | Level | Description |
|---|---|---|---|
| `duration_ms` | integer | MUST | Package duration |
| `sample_rate` | integer | SHOULD | Global reference sample rate |
| `channels` | integer | SHOULD | Global reference channel count |
| `alignment_ref` | string | SHOULD | Alignment reference clock |
| `score_target_track_id` | string | MAY | Package-level default scoring target track |
| `preview_mix_path` | string | MAY | Package-level mixed preview path |

**7.2.1** `media.preview_mix_path` is the sole authoritative path for the package-level mixed preview.  
**7.2.2** The `web` object **MUST NOT** re-declare `preview_mix_path`.  
**7.2.3** If both `media.score_target_track_id` and `refs.scoring.target_track_id` exist, the writer **MUST** ensure they are equal; otherwise the package is invalid.  
**7.2.4** When both exist and are consistent:
- `media.score_target_track_id` denotes the package-level default scoring target track;
- `refs.scoring.target_track_id` denotes the authoritative target track for scoring reference files.  
**7.2.5** If a reader encounters a non-conforming package where `media.score_target_track_id` and `refs.scoring.target_track_id` differ, the reader **MUST** use `refs.scoring.target_track_id` as the authoritative scoring-reference target track.  
**7.2.6** `media.duration_ms` defines the package-level timeline span, while `tracks[].duration_ms` defines the duration of an individual track. They are different semantic layers, and readers **MUST NOT** treat differences between them as a direct conflict.  
**7.2.7** `media.alignment_ref` defines the package-level default alignment reference. If a track declares `tracks[].alignment_ref`, readers **MUST** use `tracks[].alignment_ref` for that track and ignore the default effect of `media.alignment_ref` for that track.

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

#### 7.3.4 Rules

- If the `refs.lyrics` object exists, `refs.lyrics.target_track_id` **MUST** exist.
- If the `refs.scoring` object exists, `refs.scoring.target_track_id` **MUST** exist.
- If any path field exists, the referenced file **MUST** exist.

### 7.4 `edits`

| Field | Type | Level | Description |
|---|---|---|---|
| `edit_graph_path` | string | MAY | Edit graph path |
| `has_patches` | boolean | MAY | Whether patches exist |
| `patches_dir` | string | MAY | Patch directory |

#### 7.4.1 Rules

- If `edit_graph_path` exists, its file **MUST** exist.
- If `capabilities` includes `ai_editable`, `edit_graph_path` **MUST** exist.
- If `has_patches = true`, `patches_dir` **MUST** exist and contain at least one patch file.

### 7.5 `web`

| Field | Type | Level | Description |
|---|---|---|---|
| `has_track_previews` | boolean | MAY | Whether track previews exist |
| `streaming_hint` | string | MAY | Streaming-read hint |
| `index_authority` | string | MAY | Index authority marker |

#### 7.5.1 Rules

- If the `web` object exists, `index_authority` **MUST** equal `"manifest"`.
- If `has_track_previews = true`, at least one track’s `preview_path` **MUST** exist.

### 7.6 `capabilities`

Recommended values:
- `karaoke_scoring`
- `ai_editable`
- `web_streaming`

Rules:
- All values in the `capabilities` array **MUST** be lowercase strings, and comparison is case-sensitive.
- For example, `Karaoke_Scoring` is not equivalent to `karaoke_scoring`.
- Readers and validators **MUST NOT** perform case-insensitive matching on capability values.

### 7.7 `compatibility`

| Field | Type | Level |
|---|---|---|
| `recommended_reader_version` | string | MAY |
| `min_reader_version` | string | MAY |

### 7.8 `integrity`

| Field | Type | Level | Description |
|---|---|---|---|
| `package_sha256` | string | MAY | Digest of the full `.aim` byte stream |

### 7.9 `assets[]`

| Field | Type | Level | Description |
|---|---|---|---|
| `asset_id` | string | SHOULD | Asset identifier |
| `asset_type` | string | SHOULD | Semantic type |
| `archive_path` | string | MUST | In-package path |
| `content_type` | string | SHOULD | MIME type |
| `size_bytes` | integer | SHOULD | File size |
| `sha256` | string | MAY | Digest |

**7.9.1** `asset_type` **SHOULD** use semantic naming rather than MIME-style hybrid naming.

### 7.10 `tracks[]`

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
| `preview_path` | string | MAY | WEB preview path |
| `preview_content_type` | string | MAY | Preview MIME type |
| `peaks_path` | string | MAY | Binary peaks path |
| `peaks_window_ms` | integer | MAY | Peaks window |
| `waveform_path` | string | MAY | JSON waveform path |
| `sha256` | string | MAY | Digest |
| `derived_from` | array | MAY | Redundant derived-source list |
| `flags` | object | MAY | Track flags |

#### 7.10.1 `track_id` Constraints

- **MUST** be unique within the package
- Recommended character set: `[a-z0-9._-]`
- Recommended maximum length: 64

#### 7.10.2 `role` and `playback_role`

- `role` defines **what the track is** (a physical / semantic attribute describing the audio content itself)
- `playback_role` defines **how the business logic consumes it** (a logical / playback attribute describing runtime use)

Recommended `role` values (open for extension, not a closed enumeration):
- `lead_vocal` — lead vocal track
- `backing_vocal` — backing vocal track
- `harmony_vocal` — harmony vocal track
- `guide_vocal` — guide vocal track
- `vocals_all` — combined all-vocals track (lead, harmony, guide, etc.; excludes instruments)
- `accompaniment` — accompaniment track (may contain partial vocals)
- `instrumental` — pure instrumental track (contains no vocals at all)
- `custom` — business-defined custom track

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

Recommended mapping table (recommendation, not mandatory):

| role | Example valid `playback_role` values |
|---|---|
| `lead_vocal` | `lead`, `score_target`, `guide` |
| `backing_vocal` | `backing_mix`, `hidden` |
| `harmony_vocal` | `harmony`, `backing_mix`, `hidden` |
| `guide_vocal` | `guide`, `hidden` |
| `vocals_all` | `default_mix`, `hidden` |
| `accompaniment` | `accompaniment`, `backing_mix` |
| `instrumental` | `accompaniment`, `default_mix` |
| `custom` | `custom` or any business-defined custom value |

Notes:
- `vocals_all` and `instrumental` form a complementary pair: the sum of the two should be equivalent to the full mix at the audio level. In karaoke scenarios, `vocals_all` may be muted while `instrumental` is played as the pure accompaniment.
- `instrumental` explicitly means no vocals whatsoever, which differs from `accompaniment` (which may still contain harmony vocals).
- If `role` and `playback_role` conflict semantically (for example `role: lead_vocal` but `playback_role: hidden`), `playback_role` determines runtime behavior, while `role` remains an audio-semantic description only. In such cases, writers **SHOULD** explain the reason in `flags` or an `x_` extension field.

#### 7.10.3 `flags`

| Field | Type | Level | Description |
|---|---|---|---|
| `editable` | boolean | MAY | Whether editing is allowed |
| `score_reference` | boolean | MAY | Redundant flag indicating scoring reference track |
| `default_muted` | boolean | MAY | Whether muted by default |
| `web_preview` | boolean | MAY | Whether a WEB preview exists |

**7.10.3.1** `playback_role = "score_target"` is the authoritative business marker for playback / scoring semantics.  
**7.10.3.2** `flags.score_reference` is a redundant boolean hint field.  
**7.10.3.3** If both exist, the writer **MUST** ensure:
- when `playback_role = "score_target"`, `flags.score_reference` is `true`;
- when `flags.score_reference = true`, `playback_role` **MUST** be `"score_target"`.  
**7.10.3.4** If a reader encounters inconsistency between the two, the reader **MUST** use `playback_role = "score_target"` as the authoritative business marker for the scoring reference track.  
**7.10.3.5** The same package **MUST NOT** contain multiple tracks that all declare `playback_role = "score_target"`.  
**7.10.3.6** If the `refs.scoring` object exists and the package contains a track with `playback_role = "score_target"`, that track’s `track_id` **MUST** equal `refs.scoring.target_track_id`; violating this rule makes the package invalid.

#### 7.10.4 `codec` and `content_type`

- `content_type` is the authoritative format declaration
- `codec` is a redundant hint field
- if they conflict, readers **MUST** use `content_type`
- writers **MUST NOT** generate conflicting values

#### 7.10.5 Track Preview

- If a track has a WEB preview file, the writer **MUST** explicitly declare it via `preview_path`.
- Readers **MUST NOT** infer preview files from filenames.
- If `flags.web_preview = true`, `preview_path` **MUST** exist.
- If `preview_path` exists, `preview_content_type` **SHOULD** exist and **SHOULD** start with `audio/`; if missing, readers **MAY** infer the format from the file extension.

---

## 8. `aim/index.json`

**Purpose:** Define the non-authoritative status, recommended fields, and synchronization requirements of the index file.

### 8.1 Field Table

| Field | Type | Level | Description |
|---|---|---|---|
| `manifest_version` | string | SHOULD | Mirrors `manifest.version`, used for consistency checks |
| `title` | string | MAY | Title display field |
| `artist` | string | MAY | Artist display field |
| `duration_ms` | integer | MAY | Package-level display duration |
| `score_target_track_id` | string | MAY | Mirror of the package-level default scoring target track |
| `track_count` | integer | MAY | Mirror of track count |
| `capabilities` | array | MAY | Mirror of capability declarations |

Notes:
- `manifest_version` mirrors `manifest.version` so that readers can quickly check whether `index.json` is synchronized with `manifest.json`.
- `index.json` does not carry independent semantics; all fields are read-only mirrors of `manifest.json`.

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
| `language` | string | MAY | Language tag, used for per-word language annotation (for example Chinese-English mixed lyrics) |

### 9.4 Rules

- If the `refs.lyrics` object exists, `line_timing.json.target_track_id` and `word_timing.json.target_track_id` **MUST** match `refs.lyrics.target_track_id`.
- If `refs.lyrics` does not exist, the `target_track_id` inside each lyrics file is authoritative by itself, but **SHOULD** match `refs.scoring.target_track_id`.
- If `word_timing.json.words[].line_id` exists, its value **MUST** exactly match one line record in `line_timing.json`.
- If `lines[].end_ms` is missing, readers **SHOULD** infer it as the next line’s `start_ms`; for the last line, readers **SHOULD** use `media.duration_ms`.
- If `words[].end_ms` is missing, readers **SHOULD** infer it as the next word’s `start_ms`; for the last word in a line, readers **SHOULD** use that line’s `end_ms`.

---

## 10. Scoring Reference Files

**Purpose:** Define the minimum field sets and consistency rules required for scoring references.

### 10.1 `score_map.json`

Required fields:

| Field | Type | Level |
|---|---|---|
| `version` | integer | MUST |
| `timebase` | string | MUST |
| `target_track_id` | string | MUST |
| `segments` | array | MUST |

#### 10.1.1 `score_map.json.segments[]`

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
- If all `segments[]` have `score_weight = 0`, readers **SHOULD** treat all segments as equally weighted (equivalent to all values being `1.0`) to avoid division-by-zero errors.

### 10.2 `pitch_ref.json`

Field table:

| Field | Type | Level | Description |
|---|---|---|---|
| `version` | integer | MUST | Internal file format version |
| `timebase` | string | MUST | Time base, fixed as `ms` |
| `target_track_id` | string | MUST | Scoring target track |
| `frame_hz` | number | SHOULD | Sampling frame rate (frames per second); when declared it may be used for consistency checks and future format optimization |
| `f0` | array | MUST | Fundamental-frequency frame array |

#### 10.2.1 `pitch_ref.json.f0[]`

| Field | Type | Level | Description |
|---|---|---|---|
| `t_ms` | integer | MUST | Frame timestamp in milliseconds |
| `hz` | number | MUST | Fundamental frequency in Hz; meaningless when `voiced = false`, and **SHOULD** be `0` in that case |
| `voiced` | boolean | MUST | Whether the frame is voiced |
| `confidence` | number | MAY | F0 confidence, recommended range `[0,1]` |

Rules:

- `target_track_id` **MUST** match `refs.scoring.target_track_id`.
- If `frame_hz` exists, its value **MUST** be positive (`frame_hz > 0`).
- Frames in `f0[]` **MUST** be strictly increasing by `t_ms` (that is, for any `n`, `f0[n+1].t_ms > f0[n].t_ms`).
- If `frame_hz` exists, then for frame `n` (starting from `0`, with `f0[0]` as the first frame), its `t_ms` **MUST** satisfy:  
  `|f0[n].t_ms − (f0[0].t_ms + round(n × 1000.0 / frame_hz))| ≤ 1`  
  (tolerance ±1 ms; this first-frame-anchored formula avoids cumulative drift from floating-point frame intervals and makes validator behavior mechanically executable).
- If `frame_hz` does not exist, readers **MUST** parse frame-by-frame according to the actual `t_ms` sequence in `f0[]`.

> **Non-normative Note A: Recommended writer-side computation**  
> To avoid cumulative drift, writers **SHOULD** generate `t_ms` using the following pseudocode rather than by floating-point accumulation:
> ```text
> start_ms = f0[0].t_ms         # first-frame timestamp (typically 0)
> interval = 1000.0 / frame_hz  # floating-point frame interval
> for n in range(len(f0)):
>     f0[n].t_ms = start_ms + round(n * interval)
> ```
> This keeps the error of each frame independently within ±1 ms and avoids growth with frame count.

> **Non-normative Note B: Future optimization path**  
> For a 5-minute song at 10 ms per frame, `f0[]` contains 30,000 objects, and carrying `t_ms` on every frame significantly increases JSON size.  
> In a future version (AIM 2.x is recommended for consideration), if `frame_hz` becomes MUST, `f0[]` could be allowed to degrade into an **object array that omits `t_ms`**:
> `"f0": [{"hz": 0, "voiced": false}, {"hz": 329.6, "voiced": true}, ...]`  
> The start time would be determined by a new top-level MAY field `start_ms`, and frame spacing would be derived from `frame_hz`, thereby omitting per-frame `t_ms`.  
> This is different from a true numeric-only array such as `[329.6, 0.0, ...]`—each frame remains an object, only without the `t_ms` key.  
> AIM 1.x keeps `t_ms` as MUST to preserve the highest timing precision; the compressed format above is only a reserved path and is not defined by this version.

### 10.3 `rhythm_ref.json`

Required fields:

| Field | Type | Level |
|---|---|---|
| `version` | integer | MUST |
| `timebase` | string | MUST |
| `target_track_id` | string | MUST |
| `anchors` | array | MUST |

#### 10.3.1 `rhythm_ref.json.anchors[]`

| Field | Type | Level | Description |
|---|---|---|---|
| `anchor_id` | string | SHOULD | Anchor identifier |
| `t_ms` | integer | MUST | Expected anchor timestamp |
| `kind` | string | MUST | Anchor type; known values: `onset` and `offset` |
| `line_id` | string | MAY | Related lyrics line identifier |
| `word_id` | string | MAY | Related word identifier |
| `tolerance_ms` | integer | MAY | Allowed timing deviation in milliseconds, used to declare scoring tolerance |

Rules:

- `target_track_id` **MUST** match `refs.scoring.target_track_id`.

---

## 11. AI Editing Files

**Purpose:** Define the minimum rules for edit lineage and localized replacement.

### 11.1 `edit_graph.json`

Top-level fields:

| Field | Type | Level |
|---|---|---|
| `version` | integer | MUST |
| `nodes` | array | MUST |
| `edges` | array | MUST |

#### 11.1.1 `nodes[]`

| Field | Type | Level | Description |
|---|---|---|---|
| `id` | string | MUST | Unique node identifier within the package |
| `type` | string | MUST | Node type; known values are listed below |
| `track_id` | string | MAY | Related track identifier |
| `derived_from` | array | MAY | Redundant list of source node IDs |
| `model` | string | MAY | Generating model name |
| `model_version` | string | MAY | Generating model version |

Known legal values for `nodes[].type` (open for extension):

| Value | Meaning |
|---|---|
| `track` | Original source-track node |
| `derived_track` | Track node derived from other nodes |

#### 11.1.2 `edges[]`

| Field | Type | Level | Description |
|---|---|---|---|
| `from` | string | MUST | Source node `id` |
| `to` | string | MUST | Target node `id` |
| `kind` | string | MUST | Relationship type; known values are listed below |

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

### 11.2 `patches/*.json`

Top-level fields:

| Field | Type | Level | Description |
|---|---|---|---|
| `version` | integer | MUST | Internal file format version |
| `patch_id` | string | SHOULD | Unique patch identifier |
| `target_track_id` | string | MUST | Target track being replaced |
| `replacement_track_id` | string | MUST | Replacement source track |
| `op` | string | MUST | Operation type; known value: `replace_range` |
| `segments` | array | MUST | Replacement time-range list |

#### 11.2.1 `segments[]`

| Field | Type | Level |
|---|---|---|
| `start_ms` | integer | MUST |
| `end_ms` | integer | MUST |

Rules:

- `replacement_track_id` **MUST** point to a track already declared in `tracks[]`.
- `target_track_id` **MUST** point to a track already declared in `tracks[]`.

---

## 12. Waveform and Peak Indexes

**Purpose:** Define the role boundaries of JSON waveforms and binary peak indexes.

### 12.1 `waveform.json`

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
- AIM 1.19.2 recommends `version: 3`.

**12.1.1** Meaning of each `version` value:

| version | Format description |
|---|---|
| `1` | legacy flat float array format (`"peaks": [0.12, 0.18, ...]`), with no min/max split and no channel distinction |
| `2` | object-array format whose multi-channel inner field is named `channels` (deprecated name) |
| `3` | object-array format whose multi-channel inner field is named `per_channel` (currently recommended) |

Reader compatibility rules for old versions:
- When encountering `version: 1`, readers **SHOULD** emit a warning and **MAY** degrade the flat-array values into directionless per-frame peaks.
- When encountering `version: 2`, readers **SHOULD** emit a warning and **MAY** treat the inner `channels` field as `per_channel` for compatibility.
- When encountering `version > 3`, readers **SHOULD** emit a warning and attempt best-effort parsing under the liberal reading principle.

**12.1.2** Data model for `version: 3`

When `channels = 1`, each `peaks[]` element **MUST** use the following form:

```json
{
  "t_ms": 0,
  "min": -0.12,
  "max": 0.15
}
```

When `channels > 1`, each `peaks[]` element **MUST** use the following form:

```json
{
  "t_ms": 0,
  "per_channel": [
    {"min": -0.12, "max": 0.15},
    {"min": -0.10, "max": 0.13}
  ]
}
```

And the following constraints apply:

1. the length of `per_channel` **MUST** equal the top-level `channels`;
2. in multi-channel mode, a single element **MUST NOT** also use top-level `min` / `max` as a mixed value;
3. when `channels = 1`, an element **MUST NOT** use `per_channel`;
4. readers **MUST** parse this in per-channel mode.

### 12.2 `peaks.bin`

- Data type: `float32`
- Byte order: little-endian

**12.2.1** Each frame **MUST** write `(min, max)` pairs in channel order.  
**12.2.2** Single-channel frame layout: `min0, max0`.  
**12.2.3** Stereo frame layout: `min0, max0, min1, max1`.  
**12.2.4** N-channel frame layout: `min0, max0, min1, max1, ... , minN-1, maxN-1`.  
**12.2.5** Frame size in bytes = `channels × 2 × 4` (`float32` takes 4 bytes). Total frame count **MUST** be computed as `file_size_bytes / (channels × 2 × 4)`, where `file_size_bytes` is the total file size in bytes. If the file size is not divisible by the frame size, the file is invalid: validators **MUST** report an error; readers **SHOULD** refuse to parse the file and report upward; readers **MUST NOT** silently continue rendering by truncation or zero-padding.  
**12.2.6** The arbitration rule for `channels/window_ms` is defined in Section 2.4.

---

## 13. Conformance Subsets

**Purpose:** Define the minimum conformance subsets for multi-track playback, karaoke, WEB streaming, and AI editing.

### 13.1 Karaoke Conformance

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

### 13.2 Minimum Multi-Track Playback Package

A minimum multi-track playback package **MUST** satisfy all of the following:

1. `aim/manifest.json` exists;
2. `tracks[]` contains at least one track object;
3. at least one playable audio file exists.

**13.2.1** In this specification, a “playable audio file” means either:
- a file referenced by `tracks[].archive_path` whose `content_type` starts with `audio/`; or
- a file referenced by `tracks[].preview_path` whose `preview_content_type` starts with `audio/`.

### 13.3 Minimum Karaoke Scoring Package

A minimum karaoke scoring package **MUST** satisfy all of the following:

1. it satisfies 13.2;
2. `capabilities` includes `karaoke_scoring`;
3. it satisfies 13.1.

### 13.4 Minimum WEB Streaming Package

A minimum WEB streaming package **MUST** satisfy all of the following:

1. it satisfies 13.2;
2. `capabilities` includes `web_streaming`;
3. at least one track has `preview_path`, and that track’s `preview_content_type` starts with `audio/`.

### 13.5 Minimum AI-Editable Package

A minimum AI-editable package **MUST** satisfy all of the following:

1. it satisfies 13.2;
2. `capabilities` includes `ai_editable`;
3. `edits.edit_graph_path` exists;
4. at least one of the following is true:
   - `edit_graph.json` contains at least one `derived_track` node, and that node’s `track_id` **MUST** exist in `tracks[]`;
   - the `patches/` directory contains at least one patch file.

---

## 14. Conformance Parties

**Purpose:** Define the conformance responsibilities of writers, readers, and validators.

### 14.1 Writer Conformance

Writers **MUST** ensure:

1. `aim/manifest.json` and `aim/index.json` (if present) are synchronized;
2. `tracks[]` contains at least one track object;
3. `derived_from` and `edges[]` are semantically consistent;
4. `codec` does not conflict with `content_type`;
5. `replacement_track_id` points to a track declared in `tracks[]`;
6. all path fields appearing in `tracks[]`, `assets[]`, `refs`, `edits`, and `web` point to files that truly exist; these path fields include, but are not limited to, `archive_path`, `preview_path`, `peaks_path`, `waveform_path`, and all `*_path` fields;
7. custom extension fields **SHOULD** use the `x_` prefix (see Section 2.6);
8. all path fields (`archive_path`, `preview_path`, `peaks_path`, `waveform_path`, all `*_path` fields, and so on) **MUST NOT** contain path traversal sequences such as `../` or `..\`, nor absolute paths such as `/...` or `C:\...`; all paths **MUST** be valid relative paths from the package root.

### 14.2 Reader Conformance

Readers **MUST** follow these rules:

1. use `aim/manifest.json` as the authoritative source;
2. ignore unknown fields, including `x_` extension fields;
3. warn on higher versions and parse known fields on a best-effort basis;
4. when `content_type` conflicts with `codec`, use `content_type`;
5. parse `peaks.bin` `channels/window_ms` according to the rules in this specification.

### 14.3 Validator Conformance

Validators **SHOULD** at least check:

1. existence of required files and paths;
2. uniqueness of `track_id`;
3. consistency of `codec/content_type`;
4. consistency of `edges[]/derived_from`;
5. consistency between karaoke / WEB / AI capability declarations and the corresponding minimum conformance subsets;
6. if both exist, `media.score_target_track_id` and `refs.scoring.target_track_id` must be equal;
7. if a track with `playback_role = "score_target"` exists, its `track_id` must match `refs.scoring.target_track_id`, and there must be no duplicate declaration within the same package;
8. if `frame_hz` exists, check that it is positive, that `f0[]` is strictly increasing, and that each frame’s `t_ms` satisfies the first-frame-anchored tolerance rule (±1 ms);
9. all path fields **MUST NOT** contain `../`, `..\`, or absolute-path prefixes; violating packages **MUST** be rejected;
10. `peaks.bin` file size must be divisible by the frame size (`file_size_bytes % (channels × 2 × 4) == 0`);
11. all values in the `capabilities` array are lowercase strings.

---

# B. Validation Appendix

## B.1 Semantic Source Matrix

| Semantic Item | Authoritative Field / File | Consistency Mirror / Secondary Source | Conflict Arbitration |
|---|---|---|---|
| Package version | `manifest.version` | `index.manifest_version` | `manifest` wins |
| Package mixed preview | `media.preview_mix_path` | none | single authority |
| Scoring target track (scoring reference) | `refs.scoring.target_track_id` | `target_track_id` inside scoring files | `refs.scoring` wins |
| Default scoring track (package level) | `media.score_target_track_id` | none | package-level default; if it conflicts with `refs.scoring.target_track_id`, readers follow 7.2.5 |
| Lyrics target track | `refs.lyrics.target_track_id` | `target_track_id` inside lyrics files | `refs.lyrics` wins |
| Track format | `content_type` | `codec` | `content_type` wins |
| Editing lineage | `edges[]` | `derived_from` | `edges[]` wins |
| Waveform channel count | `waveform.json.channels` | track `channels` | `waveform` wins |
| Waveform window | `waveform.json.window_ms` | `peaks_window_ms` | `waveform` wins |

## B.2 Existence Matrix

| Capability | Required manifest fields | Required files / paths |
|---|---|---|
| Multi-track playback | `tracks[]` | At least one track whose `archive_path` points to a file with `content_type` starting with `audio/`, or at least one track whose `preview_path` points to a file with `preview_content_type` starting with `audio/` (either condition is sufficient) |
| Karaoke scoring | `media.score_target_track_id`, `refs.lyrics.target_track_id`, `refs.lyrics.line_timing_path`, `refs.lyrics.word_timing_path`, `refs.scoring.target_track_id`, `refs.scoring.score_map_path`, and at least one of `refs.scoring.pitch_ref_path` or `refs.scoring.rhythm_ref_path` | `line_timing.json`, `word_timing.json`, `score_map.json`, and either `pitch_ref.json` or `rhythm_ref.json` |
| WEB streaming | At least one track whose `preview_path` exists and whose `preview_content_type` starts with `audio/` | At least one audio file referenced by `preview_path` |
| AI editable | `edits.edit_graph_path` | `edit_graph.json`, plus at least one `derived_track` node or patch file |

## B.3 Invalid Cases

### B.3.1 Repeated Authoritative Path (Invalid)

The following are invalid:

- re-declaring `preview_mix_path` inside `web`
- using directory naming outside `manifest` to replace `preview_path`

### B.3.2 Track Conflicts (Invalid)

The following are invalid:

- two tracks use the same `track_id`
- `codec` and `content_type` obviously conflict
- `replacement_track_id` points to an undeclared track
- `media.score_target_track_id` and `refs.scoring.target_track_id` both exist but differ
- multiple tracks in the same package all declare `playback_role = "score_target"`
- a track declaring `playback_role = "score_target"` has a `track_id` that differs from `refs.scoring.target_track_id` (when `refs.scoring` exists)

### B.3.3 Editing Lineage Conflicts (Invalid)

The following are invalid:

- `edges[]` and `derived_from` are semantically inconsistent
- `ai_editable` is declared but `edit_graph_path` is missing
- an `id` referenced by `edges[]` does not exist in `nodes[]`

### B.3.4 Incomplete Karaoke Scoring (Invalid)

If and only if `capabilities` includes `karaoke_scoring`, the following are invalid:

- missing `refs.lyrics.target_track_id`
- missing `refs.scoring.target_track_id`
- `score_map_path` exists but `line_timing_path` does not
- `line_id` exists but cannot be matched to a corresponding lyrics line

### B.3.5 Path Safety (Invalid)

The following are invalid for all packages regardless of capability declaration:

- any path field contains `../` or `..\`
- any path field is absolute (for example starting with `/` or a drive prefix such as `C:\`)
- total byte size of `peaks.bin` is not divisible by the frame size

---

# C. Glossary

| Term | Definition |
|---|---|
| track | A single media track object in `tracks[]` |
| target track (`target_track_id`) | The primary track targeted by a reference file or logic |
| preview | A low-cost media variant intended for WEB or quick audition |
| authority | The information source that must be trusted first when conflicts occur |
| derived track (`derived_track`) | A new track produced from other tracks or model operations |
| patch | A localized replacement or editing declaration applied to an existing track |
| internal file format version | The version of an individual file format, distinct from the AIM specification version |
| extension field | A business-defined custom field using the `x_` prefix and not defined by the specification |
| `vocals_all` | A combined vocals-only track (lead, harmony, guide, etc.) that excludes instruments |
| `instrumental` | A purely instrumental track containing no vocals |

---

# D. Clause Index

| Clause | Topic |
|---|---|
| 2.1 | keyword definitions |
| 2.2 | list inheritance rules |
| 2.3 | authoritative sources |
| 2.4 | conflict arbitration |
| 2.5 | version rules |
| 2.6 | extension field convention |
| 3.1 | signature file |
| 5.1 | directory existence |
| 6.2 | manifest top-level fields |
| 7.2 | media |
| 7.3 | refs |
| 7.4 | edits |
| 7.5 | web |
| 7.6 | capabilities (case rules) |
| 7.10 | tracks |
| 7.10.2 | role and playback_role |
| 7.10.3 | flags |
| 9.3 | lyrics element fields |
| 9.4 | lyrics consistency rules |
| 10.1 | score_map |
| 10.2 | pitch_ref (including frame_hz rules) |
| 10.3 | rhythm_ref |
| 11.1 | editing lineage (edit_graph) |
| 11.2 | patches |
| 12.1 | waveform.json |
| 12.2 | peaks.bin |
| 13.1 | karaoke conformance |
| 13.2 | minimum multi-track playback package |
| 13.3 | minimum karaoke scoring package |
| 13.4 | minimum WEB streaming package |
| 13.5 | minimum AI-editable package |
| 14.1 | writer conformance (including path safety) |
| 14.2 | reader conformance |
| 14.3 | validator conformance (including path safety, peaks.bin, and capabilities case rules) |

---

# E. Change Log (Document Layer)

## E.1 1.12 -> 1.13

- corrected the recommended version wording for `waveform.json`
- changed `web.index_authority` to conditional MUST
- added the `karaoke_scoring` precondition to the invalid case where `score_map_path` exists without `line_timing_path`
- clarified the roles and consistency requirements of `media.score_target_track_id` and `refs.scoring.target_track_id`
- clarified the existence mapping from capabilities to `refs` / `edits` / `web`
- explicitly defined the multi-channel JSON pattern of `waveform.json` `peaks[]`
- added an existence level for `aim/index.json`
- raised the reader requirement that `manifest` is authoritative to MUST
- added field definitions for the `flags` object
- removed ambiguity around the subject of `line_id`
- reduced `edit_graph_path` in the field table to MAY and kept conditional MUST only in the rules section
- removed the misleading semantic-source hierarchy that treated filenames / directory naming as authoritative
- added the requirement that `derived_track` used by the minimum AI-editable package must land in `tracks[]`
- completed the clause index

## E.2 1.13 -> 1.14

- tightened the constraint from SHOULD to MUST for `flags.web_preview = true` requiring `preview_path`
- raised the requirement that `derived_track.track_id` must land in `tracks[]` into a general rule
- rewrote the Karaoke row in Appendix B.2 so that the listed manifest fields are explicitly equivalent to main-text Section 13.1

## E.3 1.14 -> 1.15

- unified the document version marker as 1.15.0
- restored and clarified the `peaks.bin` frame layouts for single-channel, stereo, and N-channel cases
- explicitly defined the meaning of `waveform.json version: 3` and its multi-channel JSON model
- added the reader-side arbitration rule when `media.score_target_track_id` and `refs.scoring.target_track_id` differ
- explicitly added `refs.scoring.target_track_id` into the karaoke conformance checklist
- added field-level MUST definition tables for `score_map.json`, `pitch_ref.json`, and `rhythm_ref.json`
- clarified that `media.duration_ms` and `tracks[].duration_ms` belong to different semantic layers
- clarified that `media.alignment_ref` is the package-level default while `tracks[].alignment_ref` is the per-track override
- rewrote the WEB row in Appendix B.2 so that it is explicitly equivalent to main-text Section 13.4
- renamed the multi-channel inner field in waveform data from `channels` to `per_channel` to avoid confusion with the top-level `channels`

## E.4 1.15 -> 1.16

- added unified existence requirements for path fields in `tracks[]`, `assets[]`, `refs`, `edits`, and `web`
- raised the invalidity of inconsistency between `media.score_target_track_id` and `refs.scoring.target_track_id` into a general rule
- explicitly added scoring-target consistency checks into the karaoke conformance checklist
- tightened lyrics-file `target_track_id` consistency from SHOULD to MUST
- added field-level definitions for `waveform.json`, `score_map.json`, `pitch_ref.json`, `rhythm_ref.json`, `edit_graph.json`, and `patches/*.json`
- added total frame count calculation and invalid conditions for `peaks.bin`
- clarified the recommended field set of `aim/index.json`
- clarified that legacy `phrase_ref.json` is no longer a reference file defined by this specification and should be treated by readers as an unknown extension and ignored

## E.5 1.16 -> 1.17

- unified the full-document version marker as 1.17.0 and corrected the residual version number in Section 3
- added a recommended field table for `aim/index.json`, clarified the meaning of `manifest_version`, and removed the ambiguous `version` field
- added element-field definitions for `score_map.json.segments[]`, `pitch_ref.json.f0[]`, and `rhythm_ref.json.anchors[]`
- added field tables for `edit_graph.json` and `patches/*.json`, and added the `op` field
- clarified reader compatibility behavior for old waveform versions (`1` / `2`)
- clarified the `waveform.json version: 3` field pattern and explicitly forbade `per_channel` in single-channel mode
- added total-frame-count calculation and divisibility invalid conditions for `peaks.bin`
- raised consistency between lyrics-file `target_track_id` and `refs.lyrics.target_track_id` to MUST
- rewrote the definition of “playable audio file” in the minimum multi-track playback package into an operable rule based on the `content_type` prefix
- rewrote the clause index to eliminate duplicates and disorder

## E.6 1.17 -> 1.18

- added Section 2.6, the extension field convention, introducing the `x_` prefix naming rule
- added `vocals_all` and `instrumental` to the recommended `role` set and supplemented the mapping-table explanation
- completed field definitions for `f0[]` (`t_ms`, `hz`, `voiced`, `confidence`) in 10.2.1
- completed field definitions for `anchors[]` (`anchor_id`, `t_ms`, `kind`, `line_id`, `word_id`, `tolerance_ms`) in 10.3.1
- added known-legal-value tables for `nodes[].type` and `edges[].kind` as open extension sets
- fixed the missing `op` field in the `patches/*.json` field table (`replace_range`) and supplemented the `target_track_id` existence rule
- added the edge reference integrity rule for `edit_graph.json`: all node IDs referenced by `edges[]` must exist in `nodes[]`
- added the prerequisite “if `refs.lyrics` exists” to the MUST consistency rule on `target_track_id` in Section 9.4, and defined the fallback rule when `refs.lyrics` does not exist
- added inference rules when `lines[].end_ms` or `words[].end_ms` is missing
- added the all-zero `score_weight` handling rule (equivalent to all 1.0) to avoid division-by-zero
- corrected the change-log numbering (the old E.6 became E.5; this entry is E.6)
- rewrote Appendix D (clause index) to remove duplicate `12.2`, reorder all entries by clause number, and fill missing entries such as `2.6`, `7.10.2`, and `10.1`–`10.3`
- added the terms `vocals_all`, `instrumental`, and `extension field` to Appendix C
- added the invalid case where `edges[]` references a non-existent node to Appendix B.3.3
- added a scoring-target consistency check item to validator conformance in Section 14.3

## E.7 1.18 -> 1.19

- promoted top-level `frame_hz` in `pitch_ref.json` from a MAY in the note to a formal SHOULD field in the field table, with type and description
- added the initial consistency rule between `frame_hz` and `f0[].t_ms`
- clarified that when `frame_hz` is absent, readers MUST parse frame-by-frame from the actual `t_ms` sequence
- recorded the future compact-array optimization path in a non-normative note
- added a formal field-table style for `pitch_ref.json`, aligned with `score_map.json` and `rhythm_ref.json`
- updated the Appendix D description for Section 10.2

## E.8 1.19 -> 1.19.1

**This version is a closure patch that does not expand the scope of the specification and resolves only four pre-release issues:**

**Issue 1: `frame_hz` validation was not mechanically executable (10.2)**
- added: `frame_hz` MUST be positive (`frame_hz > 0`)
- added: `f0[]` MUST be strictly increasing by `t_ms`
- replaced the adjacent-frame SHOULD rule with the first-frame-anchored formula: `|f0[n].t_ms − (f0[0].t_ms + round(n × 1000.0 / frame_hz))| ≤ 1` (±1 ms tolerance), eliminating implementation divergence caused by cumulative drift

**Issue 2: recommended `playback_role` values and mapping table were inconsistent (7.10.2)**
- added `default_mix` into the recommended `playback_role` list so it matches the mapping for `vocals_all` and `instrumental`

**Issue 3: scoring target track had a dual-authority risk (7.10.3)**
- added 7.10.3.5: the same package MUST NOT contain multiple tracks declaring `playback_role = "score_target"`
- added 7.10.3.6: if `refs.scoring` exists and the package contains a track with `playback_role = "score_target"`, that track’s `track_id` MUST equal `refs.scoring.target_track_id`
- correspondingly added two invalid cases to Appendix B.3.2 and a new validator check item in 14.3

**Issue 4: the minimum WEB streaming package condition was too loose (13.4)**
- tightened condition 3 to require that `preview_path` exists and `preview_content_type` starts with `audio/`
- correspondingly updated the WEB row in Appendix B.2 so the appendix remains consistent with the main text

## E.9 1.19.1 -> 1.19.2

**This version is a text-errata and security-hardening patch that does not expand the specification scope:**

**Erratum 1: the “multi-track playback” row in Appendix B.2 was out of sync with main-text 13.2.1**
- updated the B.2 multi-track playback row from “at least one primary audio file” to an equivalent dual-path wording matching 13.2.1 (either archive or preview is sufficient)

**Erratum 2: the non-normative phrase “pure numeric array” was inaccurate (10.2)**
- corrected it to “object array that omits `t_ms`” and explicitly distinguished it from true numeric-only formats such as `[329.6, 0.0, ...]`

**Optimization 1: `preview_content_type` SHOULD (7.10.5)**
- added: if `preview_path` exists, `preview_content_type` SHOULD exist and SHOULD start with `audio/`; if missing, readers MAY infer from the file extension

**Security hardening: path traversal protection (14.1 / 14.3 / B.3.5)**
- added item 8 to writer conformance in 14.1: all path fields MUST NOT contain `../`, `..\`, or absolute path prefixes
- added the corresponding validator check in item 9 of 14.3
- added the “Path Safety” invalid-case category in Appendix B.3.5

**Operational improvement (10.2)**
- added non-normative Note A providing recommended `t_ms` pseudocode for writers (first-frame-anchored loop) to prevent validation failure caused by naïve accumulation

**`capabilities` case rule (7.6)**
- clarified that all capability values MUST be lowercase strings and comparisons are case-sensitive
- added item 11 to validator conformance in 14.3

**`peaks.bin` error-handling rule (12.2.5)**
- clarified that `file_size_bytes` is measured in bytes
- clarified that validators MUST report non-divisible sizes as errors, readers SHOULD refuse parsing, and readers MUST NOT silently continue via truncation or zero-padding

**Behavior note for semantic conflict between `role` and `playback_role` (7.10.2)**
- added the semantic distinction sentence: role = “what it is”, playback_role = “how it is used”
- added the note that runtime behavior is determined by `playback_role` when the two conflict

**Appendix B.3 / Clause Index D synchronized**
- added the B.3.5 path-safety invalid-case category
- added 7.6, 14.1, 14.3, and B.3.5 into the clause index