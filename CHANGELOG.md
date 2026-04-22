# Changelog

All notable changes to the AIM specification repository should be documented in this file.

## [1.20.0] - 2026-04-22

### Added

- AIM 1.20.0 Final specification
- disclosure-ready and signed profile definitions
- AI node classification and AI provenance fields
- expanded example AIM packages for disclosure-ready and signed-attached structures
- updated non-normative checker for 1.20 profiles and AI edit graph basics
- release notes and launch materials for the 1.20.0 public release

### Specification status

- AIM 1.20.0 is the current public Final specification in this repository.

### Specification highlights

- adds standard AI node classes in `edit_graph.nodes[].type`
- adds `model_hash`, `prompt_summary`, `inference_params`, and `is_training_input`
- introduces `rights` and `package.external_ids` as first-class delivery metadata
- adds standard profiles including `aim.disclosure_ready.v1` and `aim.signed.v1`
- adds AI disclosure cross-reference guidance for Apple, DDEX, C2PA, and EU-style disclosures
- formalizes a clearer 1.x compatibility promise

## [1.19.2] - 2026-04-17

### Added

- English public release materials
- example AIM packages for minimal multitrack, web streaming, karaoke, and AI-editable subsets
- repository starter documents for contribution, support, security, and release operations
- a small non-normative checker for bundled examples

### Specification status

- AIM 1.19.2 was the first public Final specification in this repository.

### Specification highlights

- clarifies mechanical validation for `pitch_ref.json.frame_hz` and `f0[].t_ms`
- binds `playback_role = "score_target"` to `refs.scoring.target_track_id`
- tightens minimum WEB streaming requirements around `preview_path` and `preview_content_type`
- adds lowercase, case-sensitive rules for `capabilities` values
- strengthens path safety and `peaks.bin` error handling requirements

## [Unreleased]

- reserved for future errata and editorial improvements
