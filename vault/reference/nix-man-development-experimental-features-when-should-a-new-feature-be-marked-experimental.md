---
source: cairns/nix-man-development-experimental-features-when-should-a-new-feature-be-marked-experimental.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-experimental-features-when-should-a-new-feature-be-marked-experimental

> nix 2.35.6+jobserver (live) manual, development/experimental-features.md: When should a new feature be marked experimental? -- A change in the Nix codebase should be guarded by an experimental feature flag if it is considered likely to be reverted or adapted in a backwards-incompatib...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/experimental-features.md`
url: https://nix.dev/manual/nix/latest/development/experimental-features.html

# When should a new feature be marked experimental?

A change in the Nix codebase should be guarded by an experimental feature flag if it is considered likely to be reverted or adapted in a backwards-incompatible manner after gathering more experience with it in practice.

Examples:

- Changes to the Nix language, such as new built-ins, syntactic or semantic changes, etc.
- Changes to the command-line interface

## Related cairns

- [[nix-reference]]
