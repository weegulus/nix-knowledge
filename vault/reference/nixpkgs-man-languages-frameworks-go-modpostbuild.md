---
source: cairns/nixpkgs-man-languages-frameworks-go-modpostbuild.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-go-modpostbuild

> nixpkgs manual, languages-frameworks/go.section.md: `modPostBuild` -- Shell commands to run after the build of the goModules executes `go mod vendor`, and before calculating fixed output derivation's `vendorHash`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/go.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#var-go-modPostBuild

### `modPostBuild` {#var-go-modPostBuild}

Shell commands to run after the build of the goModules executes `go mod vendor`, and before calculating fixed output derivation's `vendorHash`.
Note that if you change this attribute, you need to update the `vendorHash` attribute.

## Related cairns

- [[nix-reference]]
