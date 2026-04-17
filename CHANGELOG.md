# Changelog

All notable changes to the AIM specification repository should be documented in this file.

## [1.19.2] - 2026-04-17

### Added
- English public release materials
- example AIM packages for minimal multitrack, web streaming, karaoke, and AI-editable subsets
- repository starter documents for contribution, support, security, and release operations
- a small non-normative checker for bundled examples

### Specification status
- AIM 1.19.2 is the current public Final specification in this repository.

### Specification highlights
- clarifies mechanical validation for `pitch_ref.json.frame_hz` and `f0[].t_ms`
- binds `playback_role = "score_target"` to `refs.scoring.target_track_id`
- tightens minimum WEB streaming requirements around `preview_path` and `preview_content_type`
- adds lowercase, case-sensitive rules for `capabilities` values
- strengthens path safety and `peaks.bin` error handling requirements

## [Unreleased]
- reserved for future errata and editorial improvements
