+++
name = "nix-pkgs-python3packages-buildpythonapplication"
description = "pkgs.python3Packages.buildPythonApplication -- buildPythonApplication pkgs.python3Packages.buildPythonApplication Functor Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-python3packages-buildpythonapplication"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.python3Packages.buildPythonApplication

source: https://noogle.dev/f/pkgs/python3Packages/buildPythonApplication/ (fetched 2026-12-08T04:07:24Z, noogle's nixpkgs master, not the pin this reference was generated from)

### buildPythonApplication

## pkgs.python3Packages.buildPythonApplication

Functor

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

This is a Functor

Learn about functors

### Implementation

The following is the current implementation of this function.

```
origArgs':
      let
        # Transparently transition `disabled` -> `meta.problems.unsupportedPython`
        origArgs =
          if isFunction origArgs' then
            finalAttrs:
            let
              fixedOrigArgs' = origArgs' finalAttrs;
            in
            if fixedOrigArgs' ? disabled then handleDisabledArg fixedOrigArgs' else fixedOrigArgs'
          else if origArgs' ? disabled then
            handleDisabledArg origArgs'
          else
            origArgs';
        result = f origArgs;
        overrideWith =
          newArgs:
          # Only build a fixed-point when origArgs or newArgs are functions
          # or when we need to handle the `disabled` argument taken by `<pkg>.overridePyhtonAttrs`
          # to reduce allocation/GC.
          if isFunction origArgs || isFunction newArgs || newArgs ? disabled then
            # In-lined `lib.extends` with custom filter logic.
            finalAttrs:
            let
              previousArgs = if isFunction origArgs then origArgs finalAttrs else origArgs;
              updatingArgs = if isFunction newArgs then toExtension newArgs finalAttrs previousArgs else newArgs;
            in
            if updatingArgs ? disabled then
              # Remove disabled from newArgs
              # and add `meta.problems.buildPythonPackage-internal-disabled-overridePythonAttrs`.
              recursiveUpdate (
                previousArgs // removeAttrs updatingArgs boilerplateDisabledAttrNames
              ) boilerplateProblems
            else
              previousArgs // updatingArgs
          else
            origArgs // newArgs;
      in
      if lib.isAttrs result then
        result
        // {
          overridePythonAttrs = newArgs: makeOverridablePythonPackage f (overrideWith newArgs);
          overrideAttrs =
            newArgs: makeOverridablePythonPackage (args: (f args).overrideAttrs newArgs) origArgs;
        }
      else
        result

```
