+++
name = "nix-lib-modules-filteroverrides"
description = "lib.modules.filterOverrides -- Given a list of config values, process the mkOverride properties, that is, return the values that have the highest (that is, numerically lowest) priority, and strip the mkOverride properties."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-filteroverrides", "lib-filteroverrides"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.filterOverrides

source: https://noogle.dev/f/lib/modules/filterOverrides/ (fetched 2026-12-08T03:42:45Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.filterOverrides`

### filterOverrides

## lib.modules.filterOverrides

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Given a list of config values, process the mkOverride properties, that is, return the values that have the highest (that is, numerically lowest) priority, and strip the mkOverride properties. For example,

[ { file = "/1"; value = mkOverride 10 "a"; } { file = "/2"; value = mkOverride 20 "b"; } { file = "/3"; value = "z"; } { file = "/4"; value = mkOverride 10 "d"; } ]

yields

[ { file = "/1"; value = "a"; } { file = "/4"; value = "d"; } ]

Note that "z" has the default priority 100.

### Inputs

`defs`

1. Function argument

##### Noogle detected

### Aliases

- lib.filterOverrides

### Implementation

The following is the current implementation of this function.

```
filterOverrides = defs: (filterOverrides' defs).values;

```
