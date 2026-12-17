---
source: cairns/nixpkgs-man-build-helpers-special-buildenv-build-time-exceptions.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-special-buildenv-build-time-exceptions

> nixpkgs manual, build-helpers/special/buildenv.section.md: Build-time exceptions -- There are situations where the specified `paths` might not produce sensible profile layout.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/buildenv.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-buildEnv-exceptions

## Build-time exceptions {#sec-buildEnv-exceptions}

There are situations where the specified `paths` might not produce sensible profile layout.
By default, the builder fails early upon detecting these exceptions.
`buildEnv` provides arguments to fine-tune or ignore certain exceptions.

## Related cairns

- [[nix-reference]]
