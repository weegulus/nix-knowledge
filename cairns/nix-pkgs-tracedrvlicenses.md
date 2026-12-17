+++
name = "nix-pkgs-tracedrvlicenses"
description = "pkgs.traceDrvLicenses -- Use the trace output to report all processed derivations with their license name."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-tracedrvlicenses"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.traceDrvLicenses

source: https://noogle.dev/f/pkgs/traceDrvLicenses/ (fetched 2026-12-08T04:10:25Z, noogle's nixpkgs master, not the pin this reference was generated from)

### traceDrvLicenses

## pkgs.traceDrvLicenses

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Use the trace output to report all processed derivations with their license name.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
traceDrvLicenses =
    stdenv:
    stdenv.override (old: {
      mkDerivationFromStdenv = overrideMkDerivationResult (
        pkg:
        let
          printDrvPath =
            val:
            let
              drvPath = builtins.unsafeDiscardStringContext pkg.drvPath;
              license = pkg.meta.license or null;
            in
            builtins.trace "@:drv:${toString drvPath}:${toString license}:@" val;
        in
        pkg
        // {
          outPath = printDrvPath pkg.outPath;
          drvPath = printDrvPath pkg.drvPath;
        }
      );
    });

```
