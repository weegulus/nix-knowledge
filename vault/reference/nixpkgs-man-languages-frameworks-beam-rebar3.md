---
source: cairns/nixpkgs-man-languages-frameworks-beam-rebar3.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-beam-rebar3

> nixpkgs manual, languages-frameworks/beam.section.md: Rebar3 -- We provide a version of Rebar3, under `beamPackages.rebar3`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/beam.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#beam-build-tools-rebar3

### Rebar3 {#beam-build-tools-rebar3}

We provide a version of Rebar3, under `beamPackages.rebar3`. We also provide a helper to fetch Rebar3 dependencies from a lockfile under `beamPackages.fetchRebar3Deps`.

We also provide a version on Rebar3 with plugins included, under `beamPackages.rebar3WithPlugins`. This package is a function which takes two arguments: `plugins`, a list of nix derivations to include as plugins (loaded only when specified in `rebar.config`), and `globalPlugins`, which should always be loaded by rebar3. Example: `beamPackages.rebar3WithPlugins { globalPlugins = [beamPackages.pc]; }`.

When adding a new plugin it is important that the `name` attribute is the same as the atom used by rebar3 to refer to the plugin.

## Related cairns

- [[nix-reference]]
