---
source: cairns/nixpkgs-man-languages-frameworks-beam-structure.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-beam-structure

> nixpkgs manual, languages-frameworks/beam.section.md: Structure -- All BEAM-related expressions are available via top-level package sets.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/beam.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#beam-structure

## Structure {#beam-structure}

All BEAM-related expressions are available via top-level package sets. It is recommended to work with a single package set to ensure consistent versions.

- `beamPackages` - default OTP version
- `beamMinimalPackages` - default OTP version, without wxwidgets, which saves ~1GB in closure size

There are also OTP version specific package sets, e.g. for OTP 28:

- `beam28Packages`
- `beamMinimal28Packages`

Inside each package set are:

- erlang itself (version comes from package set)
- interpreters: elixir (multiple versions, e.g. elixir_1_18) and lfe
- packages: rebar3, hex, etc
- builders: mixRelease, buildRebar3, etc
- hooks: for composing builders and packages

The package set is the only place Erlang and Elixir versions are chosen. Builders such as `mixRelease`, `fetchMixDeps` and `buildMix` take them from the set they are called from, and do not accept `erlang`, `elixir` or `hex` arguments.

To use a non-default Elixir, derive a new set with `overrideScope`. This keeps the rest of the set consistent, so every builder picks up the overridden Elixir:

```nix
let
  beamPackages = beam27Packages.overrideScope (final: prev: { elixir = final.elixir_1_18; });
in
beamPackages.mixRelease {
  # ...
}
```

`erlang` can be replaced the same way, which is useful for a patched OTP. Every member of the set is built from the set's own `erlang`, so overriding it rebuilds Elixir, Rebar3 and the rest against it.

## Related cairns

- [[nix-reference]]
