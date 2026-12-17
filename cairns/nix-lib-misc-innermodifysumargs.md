+++
name = "nix-lib-misc-innermodifysumargs"
description = "lib.misc.innerModifySumArgs -- innerModifySumArgs lib.misc.innerModifySumArgs Docs pulled from | This Revision | 16 minutes ago Deprecated Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-innermodifysumargs", "lib-innermodifysumargs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.innerModifySumArgs

source: https://noogle.dev/f/lib/misc/innerModifySumArgs/ (fetched 2026-12-08T03:41:13Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.innerModifySumArgs`

### innerModifySumArgs

## lib.misc.innerModifySumArgs

Docs pulled from | This Revision | 16 minutes ago

Deprecated

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.innerModifySumArgs

### Implementation

The following is the current implementation of this function.

```
f: x: a: b:
    if b == null then (f a b) // x else innerModifySumArgs f x (a // b)

```
