+++
name = "nix-lib-modules-mergemodules"
description = "lib.modules.mergeModules -- Merge a list of modules."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-mergemodules", "lib-mergemodules"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.mergeModules

source: https://noogle.dev/f/lib/modules/mergeModules/ (fetched 2026-12-08T03:43:00Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mergeModules`

### mergeModules

## lib.modules.mergeModules

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Merge a list of modules. This will recurse over the option declarations in all modules, combining them into a single set. At the same time, for each option declaration, it will merge the corresponding option definitions in all machines, returning them in the ‘value’ attribute of each option.

This returns a set like { # A recursive set of options along with their final values matchedOptions = { foo = { _type = "option"; value = "option value of foo"; ... }; bar.baz = { _type = "option"; value = "option value of bar.baz"; ... }; ... }; # A list of definitions that weren't matched by any option unmatchedDefns = [ { file = "file.nix"; prefix = [ "qux" ]; value = "qux"; } ... ]; }

### Inputs

`prefix`

1. Function argument

`modules`

2. Function argument

##### Noogle detected

### Aliases

- lib.mergeModules

### Implementation

The following is the current implementation of this function.

```
mergeModules =
    prefix: modules:
    mergeModules' prefix modules (
      concatMap (
        { _file, config, ... }:
        # Fast path for the common case of no property to push down.
        if config ? _type then
          map (value: {
            file = _file;
            inherit value;
          }) (pushDownProperties config)
        else
          [
            {
              file = _file;
              value = config;
            }
          ]
      ) modules
    );

```
