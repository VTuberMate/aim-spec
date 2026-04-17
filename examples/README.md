# Example Packages

These example packages are small, reference-oriented examples intended to make the AIM spec easier to review and test.

## Included examples
- `minimal_multitrack` — smallest package with a playable audio track
- `minimal_web_streaming` — minimal package with `web_streaming`
- `minimal_karaoke` — minimal package with scoring and lyrics references
- `minimal_ai_editable` — minimal package with editing lineage

## Notes
- These examples are intentionally small.
- Audio payloads are simple WAV assets created for repository distribution.
- The checker in `tools/validate_examples.py` is **non-normative** and only validates a practical subset needed for the bundled examples.
- The `minimal_web_streaming` example declares `size_bytes` for the archive track only. The AIM specification has no dedicated `preview_size_bytes` field; if writers wish to record the preview file size, they may do so using an `x_` prefixed extension field (see Section 2.6 of the spec).
