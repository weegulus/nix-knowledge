+++
name = "nix-pkgs-uselibsfrom"
description = "pkgs.useLibsFrom -- Copy the libstdc++ from the model stdenv to the target stdenv."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-uselibsfrom"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.useLibsFrom

source: https://noogle.dev/f/pkgs/useLibsFrom/ (fetched 2026-12-08T04:10:30Z, noogle's nixpkgs master, not the pin this reference was generated from)

### useLibsFrom

## pkgs.useLibsFrom

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Copy the libstdc++ from the model stdenv to the target stdenv.

TODO(@connorbaker): This interface provides behavior which should be revisited prior to the release of 24.05. For a more detailed explanation and discussion, see https://github.com/NixOS/nixpkgs/issues/283517.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
useLibsFrom =
    modelStdenv: targetStdenv:
    let
      ccForLibs = modelStdenv.cc.cc;
      /*
        NOTE(@connorbaker):
        This assumes targetStdenv.cc is a cc-wrapper.
      */
      cc = targetStdenv.cc.override {
        /*
          NOTE(originally by rrbutani):
          Normally the `useCcForLibs`/`gccForLibs` mechanism is used to get a
          clang based `cc` to use `libstdc++` (from gcc).

          Here we (ab)use it to use a `libstdc++` from a different `gcc` than our
          `cc`.

          Note that this does not inhibit our `cc`'s lib dir from being added to
          cflags/ldflags (see `cc_solib` in `cc-wrapper`) but this is okay: our
          `gccForLibs`'s paths should take precedence.
        */
        useCcForLibs = true;
        gccForLibs = ccForLibs;
      };
    in
    overrideCC targetStdenv cc;

```
