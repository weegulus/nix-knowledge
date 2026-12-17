+++
name = "nix-lib-systems-parse-types-parsedplatform-verify"
description = "lib.systems.parse.types.parsedPlatform.verify -- verify lib.systems.parse.types.parsedPlatform.verify Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-systems-parse-types-parsedplatform-verify"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.systems.parse.types.parsedPlatform.verify

source: https://noogle.dev/f/lib/systems/parse/types/parsedPlatform/verify/ (fetched 2026-12-08T03:51:43Z, noogle's nixpkgs master, not the pin this reference was generated from)

### verify

## lib.systems.parse.types.parsedPlatform.verify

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
        vendor,
        kernel,
        abi,
      }:
      verifyCpu cpu && verifyVendor vendor && verifyKernel kernel && verifyAbi abi

```
