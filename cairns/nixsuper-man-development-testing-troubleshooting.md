+++
name = "nixsuper-man-development-testing-troubleshooting"
description = "nixsuper 2.35.0pre-b327961 manual, development/testing.md: Troubleshooting -- Sometimes running tests in the development shell may leave artefacts in the local repository."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/qxln0kp6mi6v66958ipwdc9fcf47h8n7-source/doc/manual/source/development/testing.md`

### Troubleshooting

Sometimes running tests in the development shell may leave artefacts in the local repository.
To remove any traces of that:

```console
git clean -x --force tests
```
