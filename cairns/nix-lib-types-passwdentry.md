+++
name = "nix-lib-types-passwdentry"
description = "lib.types.passwdEntry -- passwdEntry lib.types.passwdEntry Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-passwdentry"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.passwdEntry

source: https://noogle.dev/f/lib/types/passwdEntry/ (fetched 2026-12-08T03:54:35Z, noogle's nixpkgs master, not the pin this reference was generated from)

### passwdEntry

## lib.types.passwdEntry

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
entryType:
    addCheck entryType (str: !(hasColonInfix str || hasNewlineInfix str))
    // {
      name = "passwdEntry ${entryType.name}";
      description = "${
        optionDescriptionPhrase (class: class == "noun") entryType
      }, not containing newlines or colons";
      descriptionClass = "nonRestrictiveClause";
    }

```
