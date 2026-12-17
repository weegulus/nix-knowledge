+++
name = "nix-lib-misc-checkflag"
description = "lib.misc.checkFlag -- Returns true only if there is an attribute and it is true."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-checkflag", "lib-checkflag"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.checkFlag

source: https://noogle.dev/f/lib/misc/checkFlag/ (fetched 2026-12-08T03:40:55Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.checkFlag`

### checkFlag

## lib.misc.checkFlag

Docs pulled from | This Revision | 16 minutes ago

Deprecated

##### Nixpkgs manual

Returns true only if there is an attribute and it is true.

##### Noogle detected

### Aliases

- lib.checkFlag

### Implementation

The following is the current implementation of this function.

```
checkFlag =
    attrSet: name:
    if name == "true" then
      true
    else if name == "false" then
      false
    else if (elem name (attrByPath [ "flags" ] [ ] attrSet)) then
      true
    else
      attrByPath [ name ] false attrSet;

```
