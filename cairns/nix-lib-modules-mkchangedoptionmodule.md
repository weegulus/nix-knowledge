+++
name = "nix-lib-modules-mkchangedoptionmodule"
description = "lib.modules.mkChangedOptionModule -- Single \"from\" version of mkMergedOptionModule."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-mkchangedoptionmodule", "lib-mkchangedoptionmodule"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.mkChangedOptionModule

source: https://noogle.dev/f/lib/modules/mkChangedOptionModule/ (fetched 2026-12-08T03:43:16Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mkChangedOptionModule`

### mkChangedOptionModule

## lib.modules.mkChangedOptionModule

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Single "from" version of mkMergedOptionModule. Returns a module that causes a warning to be shown if the "from" option is defined; the defined value can be used in the "mergeFn" to set the "to" value. This function can be used to change an option into another that has a different type.

"mergeFn" takes the module "config" as a parameter and must return a value of "to" option type.

mkChangedOptionModule [ "a" "b" "c" ] [ "x" "y" "z" ] (config: let value = getAttrFromPath [ "a" "b" "c" ] config; in if value > 100 then "high" else "normal")

- options.a.b.c is a removed int option
- options.x.y.z is a new str option that supersedes a.b.c

This show a warning if a.b.c is set, and set the value of x.y.z to the result of the change function

### Inputs

`from`

1. Function argument

`to`

2. Function argument

`changeFn`

3. Function argument

##### Noogle detected

### Aliases

- lib.mkChangedOptionModule

### Implementation

The following is the current implementation of this function.

```
mkChangedOptionModule =
    from: to: changeFn:
    mkMergedOptionModule [ from ] to changeFn;

```
