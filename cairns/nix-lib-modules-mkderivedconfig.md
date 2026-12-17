+++
name = "nix-lib-modules-mkderivedconfig"
description = "lib.modules.mkDerivedConfig -- mkDerivedConfig : Option a -> (a -> Definition b) -> Definition b Create config definitions with the same priority as the definition of another option."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-mkderivedconfig", "lib-mkderivedconfig"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.mkDerivedConfig

source: https://noogle.dev/f/lib/modules/mkDerivedConfig/ (fetched 2026-12-08T03:43:20Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mkDerivedConfig`

### mkDerivedConfig

## lib.modules.mkDerivedConfig

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

mkDerivedConfig : Option a -> (a -> Definition b) -> Definition b

Create config definitions with the same priority as the definition of another option. This should be used for option definitions where one option sets the value of another as a convenience. For instance a config file could be set with a `text` or `source` option, where text translates to a `source` value using `mkDerivedConfig options.text (pkgs.writeText "filename.conf")`.

It takes care of setting the right priority using `mkOverride`.

### Inputs

`opt`

1. Function argument

`f`

2. Function argument

##### Noogle detected

### Aliases

- lib.mkDerivedConfig

### Implementation

The following is the current implementation of this function.

```
mkDerivedConfig = opt: f: mkOverride (opt.highestPrio or defaultOverridePriority) (f opt.value);

```
