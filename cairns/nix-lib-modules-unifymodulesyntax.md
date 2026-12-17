+++
name = "nix-lib-modules-unifymodulesyntax"
description = "lib.modules.unifyModuleSyntax -- Massage a module into canonical form, that is, a set consisting of ‘options’, ‘config’ and ‘imports’ attributes."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-unifymodulesyntax", "lib-unifymodulesyntax"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.unifyModuleSyntax

source: https://noogle.dev/f/lib/modules/unifyModuleSyntax/ (fetched 2026-12-08T03:43:42Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.unifyModuleSyntax`

### unifyModuleSyntax

## lib.modules.unifyModuleSyntax

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Massage a module into canonical form, that is, a set consisting of ‘options’, ‘config’ and ‘imports’ attributes.

In the future, this will no longer be accessible outside of Nixpkgs.

### Inputs

`file`

1. Function argument

`key`

2. Function argument

`m`

3. Function argument

##### Noogle detected

### Aliases

- lib.unifyModuleSyntax

### Implementation

The following is the current implementation of this function.

```
unifyModuleSyntax =
    file: key: m:
    # Internal representation uses
    unifyModuleSyntax' m key file;

```
