+++
name = "nix-lib-generators-toyaml"
description = "lib.generators.toYAML -- YAML has been a strict superset of JSON since 1.2, so we use toJSON."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-generators-toyaml"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.generators.toYAML

source: https://noogle.dev/f/lib/generators/toYAML/ (fetched 2026-12-08T03:34:58Z, noogle's nixpkgs master, not the pin this reference was generated from)

### toYAML

## lib.generators.toYAML

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

YAML has been a strict superset of JSON since 1.2, so we use toJSON. Before it only had a few differences referring to implicit typing rules, so it should work with older parsers as well.

### Inputs

Options

Empty set, there may be configuration options in the future

Value

The value to be converted to YAML

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
toYAML = { }: lib.strings.toJSON;

```
