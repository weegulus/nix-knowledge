---
source: cairns/lix-man-contributing-experimental-features-when-should-a-new-feature-be-marked-experimental.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-contributing-experimental-features-when-should-a-new-feature-be-marked-experimental

> lix 2.96.0 manual, contributing/experimental-features.md: When should a new feature be marked experimental? -- A change in the Lix codebase should be guarded by an experimental feature flag if it is considered likely to be reverted or adapted in a backwards-incompatib...

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/contributing/experimental-features.md`

# When should a new feature be marked experimental?

A change in the Lix codebase should be guarded by an experimental feature flag if it is considered likely to be reverted or adapted in a backwards-incompatible manner after gathering more experience with it in practice.

Examples:

- Changes to the Nix language, such as new built-ins, syntactic or semantic changes, etc.
- Changes to the command-line interface

## Related cairns

- [[nix-reference]]
