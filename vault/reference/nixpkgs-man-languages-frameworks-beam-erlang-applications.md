---
source: cairns/nixpkgs-man-languages-frameworks-beam-erlang-applications.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-beam-erlang-applications

> nixpkgs manual, languages-frameworks/beam.section.md: Erlang Applications -- Rebar3 Packages The builder `beamPackages.buildRebar3` can be used to build a derivation that understands how to build a Rebar3 project.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/beam.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#packaging-erlang-applications

### Erlang Applications {#packaging-erlang-applications}

#### Rebar3 Packages {#rebar3-packages}

The builder `beamPackages.buildRebar3` can be used to build a derivation that understands how to build a Rebar3 project.

#### Erlang.mk Packages {#erlang-mk-packages}

Erlang.mk functions similarly to Rebar3, except we use `beamPackages.buildErlangMk` instead of `beamPackages.buildRebar3`.

If a package needs to compile native code via Erlang.mk's port compilation mechanism, add `compilePorts = true;` to the derivation.

## Related cairns

- [[nix-reference]]
