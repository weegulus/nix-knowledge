+++
name = "nix-lib-genattrs-prime"
description = "lib.genAttrs' -- Like `genAttrs`, but allows the name of each attribute to be specified in addition to the value."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-genattrs-prime"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.genAttrs'

source: https://noogle.dev/f/lib/genAttrs'/ (fetched 2026-12-08T03:34:37Z, noogle's nixpkgs master, not the pin this reference was generated from)

### genAttrs'

## lib.genAttrs'

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Like `genAttrs`, but allows the name of each attribute to be specified in addition to the value. The applied function should return both the new name and value as a `nameValuePair`.

In case of attribute name collision the first entry determines the value, all subsequent conflicting entries for the same name are silently ignored.

### Inputs

`xs`

A list of strings `s` used as generator.

`f`

A function, given a string `s` from the list `xs`, returns a new `nameValuePair`.

### Type

```
genAttrs' :: [a] -> (a -> { name :: String; value :: b; }) -> { [String] :: b }

```

### Examples

### `lib.attrsets.genAttrs'` usage example

```
genAttrs' [ "foo" "bar" ] (s: nameValuePair ("x_" + s) ("y_" + s))
=> { x_foo = "y_foo"; x_bar = "y_bar"; }

```

(lib.attrsets.genAttrs')

##### Noogle detected

### Aliases

- lib.attrsets.genAttrs'

### Implementation

The following is the current implementation of this function.

```
genAttrs' = xs: f: listToAttrs (map f xs);

```
