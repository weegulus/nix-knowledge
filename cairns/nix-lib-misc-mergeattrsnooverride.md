+++
name = "nix-lib-misc-mergeattrsnooverride"
description = "lib.misc.mergeAttrsNoOverride -- ! deprecated, use mergeAttrByFunc instead Noogle detected Aliases - lib.mergeAttrsNoOverride Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-mergeattrsnooverride", "lib-mergeattrsnooverride"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.mergeAttrsNoOverride

source: https://noogle.dev/f/lib/misc/mergeAttrsNoOverride/ (fetched 2026-12-08T03:41:42Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mergeAttrsNoOverride`

### mergeAttrsNoOverride

## lib.misc.mergeAttrsNoOverride

Docs pulled from | This Revision | 16 minutes ago

Deprecated

##### Nixpkgs manual

! deprecated, use mergeAttrByFunc instead

##### Noogle detected

### Aliases

- lib.mergeAttrsNoOverride

### Implementation

The following is the current implementation of this function.

```
mergeAttrsNoOverride =
    {
      mergeLists ? [
        "buildInputs"
        "propagatedBuildInputs"
      ],
      overrideSnd ? [ "buildPhase" ],
    }:
    attrs1: attrs2:
    foldr (
      n: set:
      setAttr set n (
        if set ? ${n} then # merge
          if
            elem n mergeLists # attribute contains list, merge them by concatenating
          then
            attrs2.${n} ++ attrs1.${n}
          else if elem n overrideSnd then
            attrs1.${n}
          else
            throw "error mergeAttrsNoOverride, attribute ${n} given in both attributes - no merge func defined"
        else
          attrs2.${n} # add attribute not existing in attr1
      )
    ) attrs1 (attrNames attrs2);

```
