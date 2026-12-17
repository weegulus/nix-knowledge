+++
name = "nix-shop-dependency-shim"
description = "How to keep a package that nixpkgs dropped alive as a BUILD dependency by using nix-shop's engine as an overlay source, since `shop <cmd>@<ver>` runs commands but cannot feed a library to a dependent package."
type = "reference"
tags = ["nix-shop", "shop", "overlay", "nixpkgs", "orphaned", "python", "toPythonModule", "engine", "mkShopEngine", "dependency"]
related = ["nix-shop", "shop-index-generation", "restock-repo-trap", "version-attr-is-not-the-rev", "nixpkgs-multiverse", "nix-release-traps"]
status = "migrated"
verified = 2026-10-21
+++

# Keeping a dropped package as a dependency with nix-shop

`shop` is the wrong tool for a missing dependency. The ENGINE it is built on is the right one. This is true for exactly one shape of problem and false for the rest. Tool overview: [[nix-shop]].

Proven at DERIVATION level on 2026-10-21 (the dependents' derivation paths changed), and never built through a dependent.

## What shop can and cannot do

`lib/shop.nu` ends in `exec nix shell -f $env.SHOP_ENGINE <selection> --command <cmd> ...<passthru>`. It runs a COMMAND, ephemerally. So:

- A command you run by hand (`wmctrl`): `shop wmctrl@1.07` is enough. If the attribute is gone from nixpkgs, the nix-index database will not list `/bin/wmctrl`, the locate step returns nothing, and `resolve-choice` falls back to `knows-attr`, so the bare attribute name still resolves. That fallback was READ from source, not triggered: nobody ran shop against a real removal.
- A library, firmware or Python module that something else needs at BUILD time: `shop` cannot help. A missing build dependency breaks the dependent's derivation, and no command line fixes a derivation. This needs an overlay.
- A command that something else CALLS (a launcher that expects `pkgs.wmctrl` on its PATH): also an overlay, for the same reason.

## Overlay recipe (top-level attributes)

```nix
let
  engine = nix-shop.lib.mkShopEngine {
    revisionsFile = "${nix-shop}/index/revisions.json";
    indexFile = "${nix-shop}/index/versions.json";
    system = "x86_64-linux";
  };
in
nixpkgs.overlays = [
  (final: prev: { wmctrl = engine.versions.wmctrl."1.07"; })
];
```

`engine.versions.<attr>.<ver>` is a plain derivation pulled from whichever nixpkgs revision the index says last shipped that version, so nixpkgs' own dependents rebuild against it.

What was proven (2026-10-21), and at what level:

- `versions."wmctrl"."1.07"` evaluated in about 1 s (so that revision's tree was evidently already local, not checked), then realised and RUNS: `wmctrl -V` prints `1.07`.
- Extending a package set with a shimmed library changed the dependent's derivation path, and the shim's `.drv` is in `nix-store -qR` of the shimmed dependent and absent from the base. The same was shown for a second library into a second dependent.
- Nothing was built through a dependent. "The drv closure changed" is eval-level evidence that the overlay propagates. It is not evidence that the dependent builds against the old library.
- The module form `nixpkgs.overlays = [ ... ]` was NOT tested; the same functions were applied with `pkgs.extend`. Unverified, low risk.

## Python modules need a different shape

`index/versions.json` holds ZERO `python3Packages.*` keys: it is top-level attributes only, and `shop.nu` `reject-nested` refuses a dotted attribute. So `engine.versions` has no `typer`. Take the whole package set of a revision with `engine.at "<yyyy-mm-dd | release | sha>"` and reach in.

Raw error from the naive attempt (`typer = old.python3Packages.typer`):

```
error: typer should use `buildPythonPackage` or `toPythonModule` if it is to be part of the Python packages set.
```

Mechanism, read from the pinned nixpkgs:

- `pkgs/development/interpreters/python/passthrufun.nix:46` throws unless the value is valid, and `python-packages-base.nix:145` defines `hasPythonModule = drv: drv ? pythonModule && drv.pythonModule == python`.
- The shim's `pythonModule` is the OLD revision's python derivation. It is `!=` the system's python even when both are 3.14, so it is rejected despite being a perfectly good module.
- Fix: re-wrap with the set's own `toPythonModule` (`python-packages-base.nix:168`, an `overrideAttrs` that only touches passthru, per its own comment "to prevent rebuilds when possible").

```nix
nixpkgs.overlays = [
  (final: prev: {
    pythonPackagesExtensions = prev.pythonPackagesExtensions ++ [
      (pf: pp: { typer = pf.toPythonModule (engine.at "2026-10-20").python3Packages.typer; })
    ];
  })
];
```

This evaluated clean and the dependents' derivation paths changed. Interpreters were 3.14.7 (shim) against 3.14.8 (system), the same minor. A different minor would mean an ABI-incompatible site-packages path. That case was not tried and should not be trusted.

## Traps

- The index points at the LAST revision that shipped a version string, not the revision you run. `tools/index.py` loops offsets ascending and overwrites `attrs[attr][version] = off`, so a version shipped across 200 revisions resolves to the newest of them. Confirmed on data: every single-version attribute (`wmctrl` and others) pointed at the tip. A shim is therefore "same version string, newest rebuild", the same class of caution as [[version-attr-is-not-the-rev]]. While the index tip IS your nixpkgs pin, the store paths are byte-identical to yours (checked 2026-10-21 on three packages); once your pin moves past the index tip they can diverge.
- The index can trail your pin. If the version you need is newer than the index tip, restock first, see [[restock-repo-trap]].
- A shim can be a downgrade. An older revision can carry an older version of the package than your pin ships, and nothing checks that the dependent tolerates it.
- Removal does not erase the index entry. By `index.py`'s logic a dropped package keeps its last-shipping offset (incremental merge keeps prior `attrs`; a `--rebuild` re-walks every cached revision). Read from source, not tested against a real removal.

## Binary cache, measured once

`nix path-info --store https://cache.nixos.org <outPath>` returns the path when it is present. Run on 2026-10-21 it returned present for every top-level and Python shim output tried, taken from a single older revision. That is a point-in-time fact. Whether they stay there is unknown: cache GC policy was not looked up. For small C libraries a local build is the fallback; it was not tested.

## Suggested order on a real removal

YAGNI until nixpkgs really drops something that is needed; the recipe is the only piece worth having ahead of time. On an actual removal: `nix eval` the attribute through the engine to confirm it is still indexed, THEN add the overlay, then rebuild and read the build log. That is the first time a dependent actually builds. An optional `lib.mkShopOverlay` helper was considered and not built, since the recipe is one line per package.

## The other route, for commands you RUN: `shop -s`

The overlay is the answer for build dependencies. For keeping an orphaned or unsupported TOOL usable by pulling an old copy as an ephemeral PATH extension, `shop -s` takes several packages: `shop -s rg@15.1.0 jq@1.8.1` opens one shell with both on PATH, each from the revision that last shipped that version. Behaviour and verification are in [[shop-choices-cache]].

- Covers: a command you type, from any indexed version, mixed across revisions, with nothing installed. `-a` names a package that has no `/bin` entry in the nix-index database.
- Does NOT cover: a library another package links at build time. That stays the overlay recipe above.
- Not built: a way to print or export the resulting PATH for a script. Piping commands into the shell is the only scripted form so far.
- Untested on the case that motivates it: an old package that no longer builds or substitutes from the binary cache. Only ripgrep and jq (both cached) were used.

## Repository

- https://github.com/weegs710/nix-shop
