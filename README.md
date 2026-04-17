# AIM Specification

**AIM** stands for **Audio Interchange for Music**.

AIM is an open specification for **media engineering packages** that support:
- scorable karaoke
- AI-editable audio workflows
- WEB multi-track playback

The current published specification in this repository is **AIM 1.19.2 (Final)**.

## What AIM is

AIM is a package format centered on a single authoritative manifest, structured references, edit metadata, and conformance rules for writers, readers, and validators.

AIM is designed for workflows where audio is not just a file to play, but an engineering package that may also include:
- multi-track audio assets
- lyric timing references
- pitch and rhythm references for scoring
- edit lineage and patch metadata
- preview assets and waveform indexes

## Repository contents

```text
spec/
  AIM_1.19.2.md
examples/
  packages/
    minimal_multitrack/
    minimal_web_streaming/
    minimal_karaoke/
    minimal_ai_editable/
.github/
announcements/
checklists/
tools/
LICENSE
LICENSES.md
```

## Current release status

This repository is a **spec-first release**.

That means:
- the specification is public now
- example AIM packages are included now
- a small non-normative checker for bundled examples is included now
- converter, player, and editor implementations may be released later as separate or follow-up projects

## Conformance subsets covered by the examples

The bundled example packages are aligned with the main minimum subsets defined by the specification:
- minimal multi-track playback
- minimal WEB streaming
- minimal karaoke scoring
- minimal AI-editable package

These examples are intended to help implementers understand package layout, manifest structure, and minimum required references.

## Authoritative language

**English is the only public authoritative language for this repository.**

If translations are produced later, they should be treated as informative unless the project explicitly publishes a cross-language precedence rule.

## Getting started

1. Read `spec/AIM_1.19.2.md`.
2. Inspect the example packages under `examples/packages/`.
3. Run `tools/validate_examples.py` to check the bundled examples.
4. Use the examples as reference material when building a writer, reader, validator, converter, player, or editor.

## Repository scope

This repository is for the **AIM specification itself**.

It is the right place for:
- specification issues
- clarification requests
- change proposals
- example package discussion
- conformance and interoperability questions

It is not intended to be the permanent home for all future AIM applications. Reference tools may be published separately.

## Versioning and compatibility

AIM specification versions use **SemVer**.

The current release is `v1.19.2`. Future updates should preserve a clear changelog and release note trail so implementers can track compatibility expectations over time.


## License

This repository uses a **split-license model**:

- **Specification and documentation** are licensed under **CC BY 4.0**.
- **Code, scripts, implementation helpers, and example AIM packages** are licensed under **Apache-2.0**.

In practice, unless a file says otherwise:

- `spec/` and most prose documentation in the repository follow **CC BY 4.0**
- `tools/` and `examples/` follow **Apache-2.0**

See `LICENSES.md` for the repository-wide licensing map, and the following license files for the full terms:

- `LICENSE-CC-BY-4.0.txt`
- `LICENSE-Apache-2.0.txt`

## Contact

- General repository contact: `hello@vtubermate.com`
- Security contact: `security@vtubermate.com`
- Public specification questions should use GitHub Issues when appropriate.

For security reporting guidance, see `SECURITY.md`.