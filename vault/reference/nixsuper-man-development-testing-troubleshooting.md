---
source: cairns/nixsuper-man-development-testing-troubleshooting.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixsuper-man-development-testing-troubleshooting

> nixsuper 2.35.0pre-b327961 manual, development/testing.md: Troubleshooting -- Sometimes running tests in the development shell may leave artefacts in the local repository.

source: `/nix/store/qxln0kp6mi6v66958ipwdc9fcf47h8n7-source/doc/manual/source/development/testing.md`

### Troubleshooting

Sometimes running tests in the development shell may leave artefacts in the local repository.
To remove any traces of that:

```console
git clean -x --force tests
```

## Related cairns

- [[nix-reference]]
