+++
name = "nix-pkgs-makestaticdarwin"
description = "pkgs.makeStaticDarwin -- but more portable than Nix store binaries."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-makestaticdarwin"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.makeStaticDarwin

source: https://noogle.dev/f/pkgs/makeStaticDarwin/ (fetched 2026-12-08T04:06:29Z, noogle's nixpkgs master, not the pin this reference was generated from)

### makeStaticDarwin

## pkgs.makeStaticDarwin

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

but more portable than Nix store binaries.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
makeStaticDarwin =
    stdenv:
    stdenv.override (old: {
      mkDerivationFromStdenv = withOldMkDerivation old (
        stdenv: mkDerivationSuper: args:
        (mkDerivationSuper args).overrideAttrs (
          prevAttrs:
          if prevAttrs ? env.NIX_CFLAGS_LINK then
            {
              env = prevAttrs.env // {
                NIX_CFLAGS_LINK =
                  toString (args.env.NIX_CFLAGS_LINK or "")
                  + lib.optionalString (stdenv.cc.isGNU or false) " -static-libgcc";
              };
            }
          else
            {
              NIX_CFLAGS_LINK =
                toString (prevAttrs.NIX_CFLAGS_LINK or "")
                + lib.optionalString (stdenv.cc.isGNU or false) " -static-libgcc";
            }
        )
      );
    });

```
