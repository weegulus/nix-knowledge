---
source: cairns/nixpkgs-man-languages-frameworks-julia-julia-withpackages.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-julia-julia-withpackages

> nixpkgs manual, languages-frameworks/julia.section.md: julia.withPackages -- The basic Julia derivations only provide the built-in packages that come with the distribution.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/julia.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#julia-withpackage

## julia.withPackages {#julia-withpackage}

The basic Julia derivations only provide the built-in packages that come with the distribution.

You can build Julia environments with additional packages using the `julia.withPackages` command.
This function accepts a list of strings representing Julia package names.
For example, you can build a Julia environment with the `Plots` package as follows.

```nix
julia.withPackages [ "Plots" ]
```

Arguments can be passed using `.override`.
For example:

```nix
(julia.withPackages.override {
  precompile = false; # Turn off precompilation
})
  [ "Plots" ]
```

Here's a nice way to run a Julia environment with a shell one-liner:

```sh
nix-shell -p 'julia.withPackages ["Plots"]' --run julia
```

## Related cairns

- [[nix-reference]]
