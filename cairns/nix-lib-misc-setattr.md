+++
name = "nix-lib-misc-setattr"
description = "lib.misc.setAttr -- adds / replaces an attribute of an attribute set Noogle detected Aliases - lib.setAttr Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-setattr", "lib-setattr"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.setAttr

source: https://noogle.dev/f/lib/misc/setAttr/ (fetched 2026-12-08T03:41:49Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.setAttr`

### setAttr

## lib.misc.setAttr

Docs pulled from | This Revision | 16 minutes ago

Deprecated

##### Nixpkgs manual

adds / replaces an attribute of an attribute set

##### Noogle detected

### Aliases

- lib.setAttr

### Implementation

The following is the current implementation of this function.

```
setAttr =
    set: name: v:
    set // (nvs name v);

```
