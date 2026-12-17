+++
name = "nix-pkgs-makestaticbinaries"
description = "pkgs.makeStaticBinaries -- binaries."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-makestaticbinaries"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.makeStaticBinaries

source: https://noogle.dev/f/pkgs/makeStaticBinaries/ (fetched 2026-12-08T04:06:28Z, noogle's nixpkgs master, not the pin this reference was generated from)

### makeStaticBinaries

## pkgs.makeStaticBinaries

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

binaries.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
makeStaticBinaries =
    stdenv0:
    stdenv0.override (
      old:
      {
        mkDerivationFromStdenv = withOldMkDerivation old (
          stdenv: mkDerivationSuper: args:
          if stdenv.hostPlatform.isDarwin then
            throw "Cannot build fully static binaries on Darwin/macOS"
          else
            (mkDerivationSuper args).overrideAttrs (
              args:
              (
                # OpenBSD's rcrt0 expects the linker-provided _DYNAMIC symbol
                # emitted for static PIE executables.
                if (args ? NIX_CFLAGS_LINK) then
                  lib.warn
                    (
                      "NIX_CFLAGS_LINK is an environment variable and should be defined inside `env`"
                      + lib.optionalString (args ? pname) " for package ${args.pname}"
                      + lib.optionalString (args ? version) "-${args.version}"
                    )
                    {
                      NIX_CFLAGS_LINK =
                        toString (args.NIX_CFLAGS_LINK or "")
                        + " -static"
                        + lib.optionalString stdenv.hostPlatform.isOpenBSD " -pie";
                    }
                else
                  {
                    env = (args.env or { }) // {
                      NIX_CFLAGS_LINK =
                        toString (args.env.NIX_CFLAGS_LINK or "")
                        + " -static"
                        + lib.optionalString stdenv.hostPlatform.isOpenBSD " -pie";
                    };
                  }
              )
              // lib.optionalAttrs (!(args.dontAddStaticConfigureFlags or false)) {
                configureFlags = (args.configureFlags or [ ]) ++ [
                  "--disable-shared" # brrr...
                ];
                cmakeFlags = (args.cmakeFlags or [ ]) ++ [ "-DCMAKE_SKIP_INSTALL_RPATH=On" ];
              }
            )
        );
      }
      // lib.optionalAttrs (stdenv0.hostPlatform.libc == "glibc") {
        extraBuildInputs = (old.extraBuildInputs or [ ]) ++ [
          pkgs.glibc.static
        ];
      }
    );

```
