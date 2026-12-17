+++
name = "nix-lib-generators-tojson"
description = "lib.generators.toJSON -- Generates JSON from an arbitrary (non-function) value."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-generators-tojson"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.generators.toJSON

source: https://noogle.dev/f/lib/generators/toJSON/ (fetched 2026-12-08T03:34:51Z, noogle's nixpkgs master, not the pin this reference was generated from)

### toJSON

## lib.generators.toJSON

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Generates JSON from an arbitrary (non-function) value. For more information see the documentation of the builtin.

### Inputs

Options

Empty set, there may be configuration options in the future

Value

The value to be converted to JSON

##### Nix manual

Return a string containing a JSON representation of e. Strings, integers, floats, booleans, nulls and lists are mapped to their JSON equivalents. Sets (except derivations) are represented as objects. Derivations are translated to a JSON string containing the derivation’s output path. Paths are copied to the store and represented as a JSON string of the resulting store path.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
toJSON = { }: lib.strings.toJSON;

```
