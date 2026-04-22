# Versioning

This repository follows the specification version published in the AIM document.

## Principles

- `manifest.version` uses SemVer.
- patch releases should prefer editorial clarifications, errata, and security hardening.
- avoid normative breakage in patch releases.
- 1.x releases should preserve a clear compatibility path for readers and validators.
- if a field is superseded within 1.x, writers should receive a deprecation interval before hard failure is introduced.

## Repository tags

Recommended tag format:

- `v1.20.0`
- future examples: `v1.20.1`, `v1.21.0`
