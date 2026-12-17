+++
name = "nix-lib-mapattrs-prime"
description = "lib.mapAttrs' -- Like `mapAttrs`, but allows the name of each attribute to be changed in addition to the value."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-mapattrs-prime"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.mapAttrs'

source: https://noogle.dev/f/lib/mapAttrs'/ (fetched 2026-12-08T03:39:23Z, noogle's nixpkgs master, not the pin this reference was generated from)

### mapAttrs'

## lib.mapAttrs'

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Like `mapAttrs`, but allows the name of each attribute to be changed in addition to the value. The applied function should return both the new name and value as a `nameValuePair`.

### Inputs

`f`

A function, given an attribute's name and value, returns a new `nameValuePair`.

`set`

Attribute set to map over.

### Type

```
mapAttrs' :: (String -> a -> { name :: String; value :: b; }) -> { [String] :: a } -> { [String] :: b }

```

### Examples

### `lib.attrsets.mapAttrs'` usage example

```
mapAttrs' (name: value: nameValuePair ("foo_" + name) ("bar-" + value))
   { x = "a"; y = "b"; }
=> { foo_x = "bar-a"; foo_y = "bar-b"; }

```

(lib.attrsets.mapAttrs')

##### Noogle detected

### Aliases

- lib.attrsets.mapAttrs'

### Implementation

The following is the current implementation of this function.

```
mapAttrs' = f: set: listToAttrs (mapAttrsToList f set);

```
