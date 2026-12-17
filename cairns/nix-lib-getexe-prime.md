+++
name = "nix-lib-getexe-prime"
description = "lib.getExe' -- Get the path of a program of a derivation."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-getexe-prime"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.getExe'

source: https://noogle.dev/f/lib/getExe'/ (fetched 2026-12-08T03:35:14Z, noogle's nixpkgs master, not the pin this reference was generated from)

### getExe'

## lib.getExe'

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Get the path of a program of a derivation.

### Inputs

`x`

1. Function argument

`y`

2. Function argument

### Type

```
getExe' :: Derivation -> String -> StorePath

```

### Examples

### `lib.meta.getExe'` usage example

```
getExe' pkgs.hello "hello"
=> "/nix/store/g124820p9hlv4lj8qplzxw1c44dxaw1k-hello-2.12/bin/hello"
getExe' pkgs.imagemagick "convert"
=> "/nix/store/5rs48jamq7k6sal98ymj9l4k2bnwq515-imagemagick-7.1.1-15/bin/convert"

```

(lib.meta.getExe')

##### Noogle detected

### Aliases

- lib.meta.getExe'

### Implementation

The following is the current implementation of this function.

```
getExe' =
    x: y:
    assert
      isDerivation x
      || throw "lib.meta.getExe': The first argument is of type ${typeOf x}, but it should be a derivation instead.";
    assert
      isString y
      || throw "lib.meta.getExe': The second argument is of type ${typeOf y}, but it should be a string instead.";
    assert
      match ".*/.*" y == null
      || throw "lib.meta.getExe': The second argument \"${y}\" is a nested path with a \"/\" character, but it should just be the name of the executable instead.";
    "${getBin x}/bin/${y}";

```
