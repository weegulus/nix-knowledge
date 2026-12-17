---
source: cairns/nixpkgs-man-languages-frameworks-python-are-python-interpreters-built-deterministically.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-python-are-python-interpreters-built-deterministically

> nixpkgs manual, languages-frameworks/python.section.md: Are Python interpreters built deterministically? -- The Python interpreters are now built deterministically.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/python.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#deterministic-builds

### Are Python interpreters built deterministically? {#deterministic-builds}

The Python interpreters are now built deterministically. Minor modifications had
to be made to the interpreters to generate deterministic bytecode. This
has security implications and is relevant for those using Python in a
`nix-shell`.

When the environment variable `DETERMINISTIC_BUILD` is set, all bytecode will
have timestamp 1. The [`buildPythonPackage`](#buildpythonpackage-function) function sets `DETERMINISTIC_BUILD=1`
and [PYTHONHASHSEED=0](https://docs.python.org/3.13/using/cmdline.html#envvar-PYTHONHASHSEED).
Both are also exported in `nix-shell`.

## Related cairns

- [[nix-reference]]
