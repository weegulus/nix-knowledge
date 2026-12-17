+++
name = "nix-lib-types-optiondescriptionphrase"
description = "lib.types.optionDescriptionPhrase -- ambiguity."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-optiondescriptionphrase"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.optionDescriptionPhrase

source: https://noogle.dev/f/lib/types/optionDescriptionPhrase/ (fetched 2026-12-08T03:54:34Z, noogle's nixpkgs master, not the pin this reference was generated from)

### optionDescriptionPhrase

## lib.types.optionDescriptionPhrase

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

ambiguity.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
optionDescriptionPhrase =
    unparenthesize: t:
    if unparenthesize (t.descriptionClass or null) then t.description else "(${t.description})";

```
