# Release Checklist

## Pre-release

- [ ] `spec/AIM_1.20.0.md` reviewed and marked Final
- [ ] `README.md` updated to point to AIM 1.20.0
- [ ] `CHANGELOG.md` updated with 1.20.0 entry
- [ ] `RELEASE_NOTES_v1.20.0.md` added
- [ ] `FAQ.md`, `ROADMAP.md`, and `VERSIONING.md` refreshed
- [ ] `examples/README.md` updated for 1.20 packages
- [ ] all bundled example packages open and pass the non-normative checker
- [ ] `tools/validate_examples_output.txt` regenerated from the current repository contents

## Announcement materials

- [ ] `announcements/github_release_v1.20.0.md` reviewed
- [ ] `announcements/launch_post_short.md` reviewed
- [ ] `announcements/launch_post_long.md` reviewed

## Final release step

- [ ] create repository tag `v1.20.0`
- [ ] publish GitHub release notes using `announcements/github_release_v1.20.0.md`
- [ ] verify the repository landing page points to `spec/AIM_1.20.0.md`
