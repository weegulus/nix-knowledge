+++
name = "nix-pkgs-writetext"
description = "pkgs.writeText -- or https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-text-writing Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-writetext"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.writeText

source: https://noogle.dev/f/pkgs/writeText/ (fetched 2026-12-08T04:12:32Z, noogle's nixpkgs master, not the pin this reference was generated from)

### writeText

## pkgs.writeText

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

or https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-text-writing

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
writeText =
    name: text:
    # TODO: To fully deprecate, replace the assertion with `lib.isString` and remove the warning
    assert
      lib.strings.isConvertibleWithToString text
      || throw "pkgs.writeText ${lib.strings.escapeNixString name}: The second argument should be a string, but it's a ${builtins.typeOf text} instead.";
    lib.warnIf (!lib.isString text)
      "pkgs.writeText ${lib.strings.escapeNixString name}: The second argument should be a string, but it's a ${builtins.typeOf text} instead, which is deprecated. Use `toString` to convert the value to a string first."
      writeTextFile
      { inherit name text; };

```
