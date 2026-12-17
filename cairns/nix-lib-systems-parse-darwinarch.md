+++
name = "nix-lib-systems-parse-darwinarch"
description = "lib.systems.parse.darwinArch -- darwinArch lib.systems.parse.darwinArch Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-systems-parse-darwinarch"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.systems.parse.darwinArch

source: https://noogle.dev/f/lib/systems/parse/darwinArch/ (fetched 2026-12-08T03:51:16Z, noogle's nixpkgs master, not the pin this reference was generated from)

### darwinArch

## lib.systems.parse.darwinArch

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
cpu: if cpu.name == "aarch64" then "arm64" else cpu.name

```
