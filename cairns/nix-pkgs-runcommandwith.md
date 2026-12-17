+++
name = "nix-pkgs-runcommandwith"
description = "pkgs.runCommandWith -- runCommandWith pkgs.runCommandWith Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-runcommandwith"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.runCommandWith

source: https://noogle.dev/f/pkgs/runCommandWith/ (fetched 2026-12-08T04:08:38Z, noogle's nixpkgs master, not the pin this reference was generated from)

### runCommandWith

## pkgs.runCommandWith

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
      # which stdenv to use, defaults to a stdenv with a C compiler, pkgs.stdenv
      stdenv ? defaultStdenv,
      # whether to build this derivation locally instead of substituting
      runLocal ? false,
      derivationArgs ? { },
      # name of the resulting derivation
      name,
      # TODO(@Artturin): enable strictDeps always
    }:
    buildCommand:
    stdenv.mkDerivation (
      finalAttrs:
      let
        userAttrs = lib.toFunction derivationArgs finalAttrs;
      in
      {
        enableParallelBuilding = true;
        inherit name;
        buildCommand = lib.toFunction buildCommand finalAttrs;
        passAsFile = defaultPassAsFile ++ (userAttrs.passAsFile or [ ]);
        ${if !userAttrs ? meta then "pos" else null} =
          let
            args = builtins.attrNames userAttrs;
          in
          if builtins.length args > 0 then builtins.unsafeGetAttrPos (builtins.head args) userAttrs else null;
        ${if runLocal then "preferLocalBuild" else null} = true;
        ${if runLocal then "allowSubstitutes" else null} = false;
      }
      // removeAttrs userAttrs removedNames
    )

```
