+++
name = "nix-pkgs-makeimpuretest"
description = "pkgs.makeImpureTest -- makeImpureTest pkgs.makeImpureTest Docs pulled from | This Revision | 16 minutes ago Applied 2 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-makeimpuretest"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.makeImpureTest

source: https://noogle.dev/f/pkgs/makeImpureTest/ (fetched 2026-12-08T04:06:12Z, noogle's nixpkgs master, not the pin this reference was generated from)

### makeImpureTest

## pkgs.makeImpureTest

Docs pulled from | This Revision | 16 minutes ago

###### Applied 2 times

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

-

Improve position tracking

Contribute to Noogle

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
args:
    let
      f = if isFunction fn then fn else import fn;
      fargs = functionArgs f;

      # All arguments that will be passed to the function
      # This includes automatic ones and ones passed explicitly
      allArgs = intersectAttrs fargs autoArgs // args;

      # arguments that weren't passed automatically to the function
      unpassedArgs = removeAttrs fargs (attrNames allArgs);

    in
    # if nonempty, check if the function has defaults for those other args
    if unpassedArgs == { } || all (value: value) (attrValues unpassedArgs) then
      makeOverridable f allArgs
    else
      # Only show the error for the first missing argument
      # This needs to be an abort so it can't be caught with `builtins.tryEval`,
      # which is used by nix-env and ofborg to filter out packages that don't evaluate.
      # This way we're forced to fix such errors in Nixpkgs,
      # which is especially relevant with allowAliases = false
      abort (makeErrorMessage autoArgs fn args fargs unpassedArgs)

```
