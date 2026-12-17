+++
name = "nix-lib-customisation-makescopewithsplicing-prime"
description = "lib.customisation.makeScopeWithSplicing' -- Like `makeScope`, but aims to support cross compilation."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-customisation-makescopewithsplicing-prime"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.customisation.makeScopeWithSplicing'

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/customisation.nix:707` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/customisation/makeScopeWithSplicing'/

Like `makeScope`, but aims to support cross compilation. It's still ugly, but
hopefully it helps a little bit.

# Type

```
makeScopeWithSplicing' ::
  { splicePackages :: Splice -> AttrSet;
    newScope :: AttrSet -> ((AttrSet -> a) | Path) -> AttrSet -> a;
  }
  -> { otherSplices :: Splice; keep :: AttrSet -> AttrSet; extra :: AttrSet -> AttrSet; }
  -> AttrSet

Splice :: {
  pkgsBuildBuild :: AttrSet;
  pkgsBuildHost :: AttrSet;
  pkgsBuildTarget :: AttrSet;
  pkgsHostHost :: AttrSet;
  pkgsHostTarget :: AttrSet;
  pkgsTargetTarget :: AttrSet;
}
```
