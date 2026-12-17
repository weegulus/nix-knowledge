+++
name = "nix-lib-modules-mkrenamedoptionmodulewith"
description = "lib.modules.mkRenamedOptionModuleWith -- mkRenamedOptionModuleWith lib.modules.mkRenamedOptionModuleWith Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-mkrenamedoptionmodulewith", "lib-mkrenamedoptionmodulewith"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.mkRenamedOptionModuleWith

source: https://noogle.dev/f/lib/modules/mkRenamedOptionModuleWith/ (fetched 2026-12-08T03:43:36Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mkRenamedOptionModuleWith`

### mkRenamedOptionModuleWith

## lib.modules.mkRenamedOptionModuleWith

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.mkRenamedOptionModuleWith

### Implementation

The following is the current implementation of this function.

```
{
      /**
        Old option path as list of strings.
      */
      from,
      /**
        New option path as list of strings.
      */
      to,
      /**
        Release number of the first release that contains the rename, ignoring backports.
        Set it to the upcoming release, matching the nixpkgs/.version file.
      */
      sinceRelease,
    }:
    doRename {
      inherit from to;
      visible = false;
      warn = oldestSupportedReleaseIsAtLeast sinceRelease;
      use = warnIf (oldestSupportedReleaseIsAtLeast sinceRelease) "Obsolete option `${showOption from}' is used. It was renamed to `${showOption to}'.";
    }

```
