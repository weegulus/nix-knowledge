---
source: cairns/nixpkgs-man-languages-frameworks-beam-mix.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-beam-mix

> nixpkgs manual, languages-frameworks/beam.section.md: Mix -- For Elixir applications that use mix release, use the `mixRelease` builder to make a release.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/beam.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#beam-build-tools-mix

### Mix {#beam-build-tools-mix}

For Elixir applications that use [mix release](https://hexdocs.pm/mix/Mix.Release.html), use the `mixRelease` builder to make a release. See examples for more details.

There is also a `buildMix` helper, whose behavior is closer to that of `buildErlangMk` and `buildRebar3`. The primary difference is that `mixRelease` makes a release, while `buildMix` only builds the package, which is more useful for libraries and other dependencies.

## Related cairns

- [[nix-reference]]
