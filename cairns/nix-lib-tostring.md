+++
name = "nix-lib-tostring"
description = "lib.toString -- toString lib.toString Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments e Convert the expression e to a string."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-tostring", "builtins-tostring"]
related = ["nix-reference", "nix-builtin-tostring"]
status = "active"
verified = "2026-12-08"
+++

# lib.toString

source: https://noogle.dev/f/lib/toString/ (fetched 2026-12-08T03:52:19Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.toString`

### toString

## lib.toString

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

e

Convert the expression e to a string. e can be:

-

A string (in which case the string is returned unmodified).

-

A path (e.g., `toString /foo/bar` yields `"/foo/bar"`.

-

A set containing `{ __toString = self: ...; }` or `{ outPath = ...; }`.

-

An integer.

-

A list, in which case the string representations of its elements are joined with spaces.

-

A Boolean (`false` yields `""`, `true` yields `"1"`).

-

`null`, which yields the empty string.

##### Noogle detected

### Aliases

- builtins.toString

Detected Type

```
toString :: a -> String

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

### Implementation

The following is the current implementation of this function.

```
toString

```
