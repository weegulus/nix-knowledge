+++
name = "nix-lib-misc-ifenable"
description = "lib.misc.ifEnable -- of the second argument."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-ifenable", "lib-ifenable"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.ifEnable

source: https://noogle.dev/f/lib/misc/ifEnable/ (fetched 2026-12-08T03:41:09Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.ifEnable`

### ifEnable

## lib.misc.ifEnable

Docs pulled from | This Revision | 16 minutes ago

Deprecated

##### Nixpkgs manual

of the second argument.

##### Noogle detected

### Aliases

- lib.ifEnable

### Implementation

The following is the current implementation of this function.

```
ifEnable =
    cond: val:
    if cond then
      val
    else if builtins.isList val then
      [ ]
    else if builtins.isAttrs val then
      { }
    # else if builtins.isString val then ""
    else if val == true || val == false then
      false
    else
      null;

```
