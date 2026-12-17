+++
name = "nix-lib-options-showfiles"
description = "lib.options.showFiles -- showFiles lib.options.showFiles Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-options-showfiles", "lib-showfiles"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.options.showFiles

source: https://noogle.dev/f/lib/options/showFiles/ (fetched 2026-12-08T03:44:32Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.showFiles`

### showFiles

## lib.options.showFiles

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.showFiles

### Implementation

The following is the current implementation of this function.

```
files: concatStringsSep " and " (map (f: "`${f}'") files)

```
