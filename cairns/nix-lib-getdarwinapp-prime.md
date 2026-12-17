+++
name = "nix-lib-getdarwinapp-prime"
description = "lib.getDarwinApp' -- Get the path of an darwin app for a derivation."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-getdarwinapp-prime"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.getDarwinApp'

source: https://noogle.dev/f/lib/getDarwinApp'/ (fetched 2026-12-08T03:35:10Z, noogle's nixpkgs master, not the pin this reference was generated from)

### getDarwinApp'

## lib.getDarwinApp'

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Get the path of an darwin app for a derivation.

### Inputs

`x`

1. Function argument

`y`

2. Function argument

### Type

```
getDarwinApp' :: Derivation -> String -> StorePath

```

### Examples

### `lib.meta.getDarwinApp'` usage example

```
getDarwinApp' pkgs.linear "Linear.app"
=> "/nix/store/z4vh6ldb2vpspv307q7mk6wazfmh5dic-linear-1.30.2/Applications/Linear.app"
getDarwinApp' pkgs.vscodium "VSCodium.app"
=> "/nix/store/0y95mgmlrs8cayv2cnj23xjfljwhlib0-vscodium-1.121.03429/Applications/VSCodium.app"

```

(lib.meta.getDarwinApp')

##### Noogle detected

### Aliases

- lib.meta.getDarwinApp'

### Implementation

The following is the current implementation of this function.

```
getDarwinApp' =
    x: y:
    assert
      isDerivation x
      || throw "lib.meta.getDarwinApp': The first argument is of type ${typeOf x}, but it should be a derivation instead.";
    assert
      isString y
      || throw "lib.meta.getDarwinApp': The second argument is of type ${typeOf y}, but it should be a string instead.";
    assert
      lib.hasInfix "/" y == false
      || throw "lib.meta.getDarwinApp': The second argument \"${y}\" is a nested path with a \"/\" character, but it should just be the name of the app instead.";
    assert
      lib.hasSuffix ".app" y
      || throw "lib.meta.getDarwinApp': The second argument \"${y}\" must end in `.app`";
    "${lib.getOutput "out" x}/Applications/${y}";

```
