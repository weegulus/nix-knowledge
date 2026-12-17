---
source: cairns/nixpkgs-man-languages-frameworks-lean4-building-lean-4-projects-with-buildlakepackage.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-lean4-building-lean-4-projects-with-buildlakepackage

> nixpkgs manual, languages-frameworks/lean4.section.md: Building Lean 4 projects with `buildLakePackage` --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/lean4.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#lean4-buildLakePackage

## Building Lean 4 projects with `buildLakePackage` {#lean4-buildLakePackage}

```nix
leanPackages.buildLakePackage {
  pname = "my-project";
  version = "0.1.0";
  src = ./.;
  leanDeps = with leanPackages; [ mathlib ];
  lakeHash = null; # all deps nix-managed; set to lib.fakeHash for Lake-managed deps
}
```

Dependencies are declared in the lakefile for Lake and in the Nix expression for Nix. `leanDeps` provides Nix-managed libraries whose `.olean` files — the default build artifact of the Lake library facet — are reused without recompilation. `buildLakePackage` injects them via `lake --packages`, which takes precedence over Lake's own dependency resolution, producing a hermetic build.

Sui generis among nixpkgs builders, `buildLakePackage` supports heterogeneous dependency resolution, in that Nix transparently substitutes for upstream-managed dependencies at per-package granularity: Nix-managed dependencies via `leanDeps` and Lake-managed dependencies via `lakeHash` compose in the same derivation. Setting `lakeHash = lib.fakeHash` and building will report the expected hash for a fixed-output derivation that pins what Lake would normally fetch, less Nix-managed dependencies. Nix-managed dependencies take precedence by name — so moving a dependency from `lakeHash` to `leanDeps` will change the expected hash — providing an on-ramp for projects to incrementally adopt nix-managed libraries. Setting `lakeHash = null` (the default) declares that all dependencies are Nix-managed and no fixed-output fetch is performed during the build.

A `lake-manifest.json` is required at the project root. If all dependencies are Nix-managed, an empty manifest suffices:

```json
{"version":"1.1.0","packagesDir":".lake/packages","packages":[]}
```

## Related cairns

- [[nix-reference]]
