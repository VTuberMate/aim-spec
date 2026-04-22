# Example Packages

These example packages are small, reference-oriented examples intended to make the AIM spec easier to review and test.

## Included examples

- `minimal_multitrack` — smallest package with a playable audio track and `aim.consumer_delivery.v1`
- `minimal_web_streaming` — minimal package with `aim.web_preview.basic.v1`
- `minimal_karaoke` — minimal package with scoring and lyrics references
- `minimal_ai_editable` — minimal package with editing lineage
- `minimal_disclosure_ready_ai_generated` — minimal package with AI-classified node(s) and disclosure metadata
- `minimal_disclosure_ready_no_ai` — minimal package with an explicit no-AI disclosure file
- `minimal_signed_attached` — minimal package with C2PA pointer structure and `aim.signed.v1`

## Notes

- These examples are intentionally small.
- Audio payloads are simple WAV assets created for repository distribution.
- The checker in `tools/validate_examples.py` is non-normative and only validates a practical subset needed for the bundled examples.
- The disclosure-ready examples demonstrate profile structure and field relationships, not signature trust or full DSP transport behavior.
