+++
name = "nix-lib-misc-getvalue"
description = "lib.misc.getValue -- Output : its value or default."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-getvalue", "lib-getvalue"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.getValue

source: https://noogle.dev/f/lib/misc/getValue/ (fetched 2026-12-08T03:41:07Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.getValue`

### getValue

## lib.misc.getValue

Docs pulled from | This Revision | 16 minutes ago

Deprecated

##### Nixpkgs manual

Output : its value or default.

##### Noogle detected

### Aliases

- lib.getValue

### Implementation

The following is the current implementation of this function.

```
getValue =
    attrSet: argList: name:
    (attrByPath [ name ] (
      if checkFlag attrSet name then
        true
      else if argList == [ ] then
        null
      else
        let
          x = builtins.head argList;
        in
        if (head x) == name then (head (tail x)) else (getValue attrSet (tail argList) name)
    ) attrSet);

```
