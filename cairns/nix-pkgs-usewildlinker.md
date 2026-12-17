+++
name = "nix-pkgs-usewildlinker"
description = "pkgs.useWildLinker -- useWildLinker pkgs.useWildLinker Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-usewildlinker"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.useWildLinker

source: https://noogle.dev/f/pkgs/useWildLinker/ (fetched 2026-12-08T04:10:33Z, noogle's nixpkgs master, not the pin this reference was generated from)

### useWildLinker

## pkgs.useWildLinker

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
stdenv:
    if !stdenv.targetPlatform.isLinux then
      throw "Wild only supports building Linux ELF files from Linux hosts."
    else
      stdenv.override (
        prev:
        {
          allowedRequisites = null;
          cc = prev.cc.override {
            bintools = prev.cc.bintools.override {
              extraBuildCommands = ''
                ln -fs ${pkgs.buildPackages.wild}/bin/* "$out/bin"
              '';
            };
          };
        }
        //
          lib.optionalAttrs
            (stdenv.cc.isClang || (stdenv.cc.isGNU && lib.versionAtLeast stdenv.cc.version "16"))
            {
              mkDerivationFromStdenv = extendMkDerivationArgs prev (args: {
                env = (args.env or { }) // {
                  NIX_CFLAGS_LINK = toString (args.env.NIX_CFLAGS_LINK or "") + " -fuse-ld=wild";
                };
              });
            }
      )

```
