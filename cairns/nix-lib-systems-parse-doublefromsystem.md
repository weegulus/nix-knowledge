+++
name = "nix-lib-systems-parse-doublefromsystem"
description = "lib.systems.parse.doubleFromSystem -- doubleFromSystem lib.systems.parse.doubleFromSystem Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-systems-parse-doublefromsystem"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.systems.parse.doubleFromSystem

source: https://noogle.dev/f/lib/systems/parse/doubleFromSystem/ (fetched 2026-12-08T03:51:18Z, noogle's nixpkgs master, not the pin this reference was generated from)

### doubleFromSystem

## lib.systems.parse.doubleFromSystem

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
{
      cpu,
      kernel,
      abi,
      ...
    }:
    if kernel.families ? darwin then "${cpu.name}-darwin" else "${cpu.name}-${kernelName kernel}"

```
