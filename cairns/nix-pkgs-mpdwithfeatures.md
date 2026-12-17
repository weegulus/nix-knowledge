+++
name = "nix-pkgs-mpdwithfeatures"
description = "pkgs.mpdWithFeatures -- Change the arguments with which a certain function is called."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-mpdwithfeatures"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.mpdWithFeatures

source: https://noogle.dev/f/pkgs/mpdWithFeatures/ (fetched 2026-12-08T04:06:53Z, noogle's nixpkgs master, not the pin this reference was generated from)

### mpdWithFeatures

## pkgs.mpdWithFeatures

Functor

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Change the arguments with which a certain function is called.

In some cases, you may find a list of possible attributes to pass in this function's `__functionArgs` attribute, but it will not be complete for an original function like `args@{foo, ...}: ...`, which accepts arbitrary attributes.

This function was provided by `lib.makeOverridable`.

##### Noogle detected

This is a Functor

Learn about functors

### Implementation

The following is the current implementation of this function.

```
newArgs: f' (origArgs // (if isFunction newArgs then newArgs origArgs else newArgs))

```
