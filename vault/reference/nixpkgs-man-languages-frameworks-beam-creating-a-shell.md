---
source: cairns/nixpkgs-man-languages-frameworks-beam-creating-a-shell.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-beam-creating-a-shell

> nixpkgs manual, languages-frameworks/beam.section.md: Creating a Shell -- Usually, we need to create a `shell.nix` file and do our development inside the environment specified therein.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/beam.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#creating-a-shell

### Creating a Shell {#creating-a-shell}

Usually, we need to create a `shell.nix` file and do our development inside the environment specified therein. Just install your version of Erlang and any other interpreters, and then use your normal build tools. As an example, with Elixir:

```nix
{
  pkgs ? import <nixpkgs> { },
}:

with pkgs;
let
  # pin OTP via beam27Packages/beam28Packages/... and Elixir via overrideScope
  beamPackages = beam27Packages.overrideScope (final: prev: { elixir = final.elixir_1_18; });
in
mkShell { buildInputs = [ beamPackages.elixir ]; }
```

## Related cairns

- [[nix-reference]]
