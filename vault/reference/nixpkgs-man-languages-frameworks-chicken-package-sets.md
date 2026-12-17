---
source: cairns/nixpkgs-man-languages-frameworks-chicken-package-sets.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-chicken-package-sets

> nixpkgs manual, languages-frameworks/chicken.section.md: Package Sets -- Each major release of CHICKEN has its own package set, because eggs are compiled against a specific binary version of the compiler and cannot be shared betwe...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/chicken.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-chicken-package-sets

## Package Sets {#sec-chicken-package-sets}

Each major release of CHICKEN has its own package set, because eggs are
compiled against a specific binary version of the compiler and cannot be shared
between releases:

* `chickenPackages_5` — CHICKEN 5, and the set the unversioned attributes
  (`chicken`, `chickenPackages`, `eggDerivation`, `fetchegg`) point at.
* `chickenPackages_6` — CHICKEN 6.
* `chickenPackages_4` — CHICKEN 4; kept for the few packages that still need
  it and maintained on a best-effort basis.

Each set provides `chicken`, `eggDerivation`, `fetchegg` and an `chickenEggs`
attrset of eggs published for that release. Note that upstream has not ported
every egg to CHICKEN 6 yet, so `chickenPackages_6.chickenEggs` is considerably
smaller than its CHICKEN 5 counterpart.

CHICKEN 5 and 6 are built from the same expressions, in
`pkgs/development/compilers/chicken/common/`; the release directories next to
it hold only what differs between releases, which is the compiler's version and
its egg set. CHICKEN 4 predates that arrangement and stands on its own.

## Related cairns

- [[nix-reference]]
