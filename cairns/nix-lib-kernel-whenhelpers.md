+++
name = "nix-lib-kernel-whenhelpers"
description = "lib.kernel.whenHelpers -- Common patterns/legacy used in common-config/hardened/config.nix Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-kernel-whenhelpers"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.kernel.whenHelpers

source: https://noogle.dev/f/lib/kernel/whenHelpers/ (fetched 2026-12-08T03:37:11Z, noogle's nixpkgs master, not the pin this reference was generated from)

### whenHelpers

## lib.kernel.whenHelpers

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Common patterns/legacy used in common-config/hardened/config.nix

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
whenHelpers = version: {
    whenAtLeast = ver: mkIf (versionAtLeast version ver);
    whenOlder = ver: mkIf (versionOlder version ver);
    # range is (inclusive, exclusive)
    whenBetween = verLow: verHigh: mkIf (versionAtLeast version verLow && versionOlder version verHigh);
  };

```
