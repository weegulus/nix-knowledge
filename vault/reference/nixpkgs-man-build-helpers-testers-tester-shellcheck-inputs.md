---
source: cairns/nixpkgs-man-build-helpers-testers-tester-shellcheck-inputs.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-testers-tester-shellcheck-inputs

> nixpkgs manual, build-helpers/testers.chapter.md: Inputs -- `name` (string, optional) : The name of the test.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/testers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#tester-shellcheck-inputs

### Inputs {#tester-shellcheck-inputs}

`name` (string, optional)
: The name of the test.
  `name` will be required at a future point because it massively improves traceability of test failures, but is kept optional for now to avoid breaking existing usages.
  Defaults to `run-shellcheck`.
  The name of the derivation produced by the tester is `shellcheck-${name}` when `name` is supplied.

`src` (path-like)
: The path to the shell script(s) to check.
  This can be a single file or a directory containing shell files.
  All files in `src` will be checked, so you may want to provide `fileset`-based source instead of a whole directory.

## Related cairns

- [[nix-reference]]
