+++
name = "nix-lib-systems-parse-kernelname"
description = "lib.systems.parse.kernelName -- kernelName lib.systems.parse.kernelName Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-systems-parse-kernelname"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.systems.parse.kernelName

source: https://noogle.dev/f/lib/systems/parse/kernelName/ (fetched 2026-12-08T03:51:23Z, noogle's nixpkgs master, not the pin this reference was generated from)

### kernelName

## lib.systems.parse.kernelName

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
kernel: if kernel ? version then kernel.name + toString kernel.version else kernel.name

```
