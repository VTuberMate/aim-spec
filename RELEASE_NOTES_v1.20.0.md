# AIM v1.20.0

AIM — Attribution & Ingestion Manifest for Music — is an open specification for media engineering packages that support:

- scorable karaoke and vocal coaching workflows
- AI-editable audio
- WEB multi-track playback
- disclosure-ready downstream rights and provenance workflows

This release publishes AIM 1.20.0 Final along with updated example packages and a refreshed non-normative checker for the bundled examples.

## Included in this release

- AIM 1.20.0 English specification
- example AIM packages for the main minimum subsets and disclosure-ready structures
- updated release and announcement materials
- a small non-normative checker for bundled examples

## Highlights

- standard AI node classes in `edit_graph.nodes[].type`
- AI provenance fields such as `model_hash`, `prompt_summary`, `inference_params`, and `is_training_input`
- `package.external_ids` and `rights` for downstream delivery metadata
- standard profiles including `aim.consumer_delivery.v1`, `aim.disclosure_ready.v1`, and `aim.signed.v1`
- informative AI disclosure cross-reference guidance for Apple, DDEX, C2PA, and EU-style disclosures

## Migration notes from 1.19.2

- readers that only need 1.19.2 structures can continue liberal reading of unknown 1.20 fields
- writers targeting 1.20 should prefer `profiles[]` and `rights` over ad-hoc extension conventions
- disclosure-oriented tools should start from `aim.disclosure_ready.v1`
- `aim.signed.v1` indicates structural readiness only; signature trust is outside the AIM spec itself

## Files to start with

- `spec/AIM_1.20.0.md`
- `examples/README.md`
- `tools/validate_examples.py`
