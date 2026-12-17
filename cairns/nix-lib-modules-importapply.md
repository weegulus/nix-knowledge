+++
name = "nix-lib-modules-importapply"
description = "lib.modules.importApply -- `importApply file arg :: Path -> a -> Module`, where `import file :: a -> Module` `importApply` imports a Nix expression file much like the module system would, after passing an extra positional ar..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-importapply"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.importApply

source: https://noogle.dev/f/lib/modules/importApply/ (fetched 2026-12-08T03:42:51Z, noogle's nixpkgs master, not the pin this reference was generated from)

### importApply

## lib.modules.importApply

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

`importApply file arg :: Path -> a -> Module`, where `import file :: a -> Module`

`importApply` imports a Nix expression file much like the module system would, after passing an extra positional argument to the function in the file.

This function should be used when declaring a module in a file that refers to values from a different scope, such as that in a flake.

It solves the problems of alternative solutions:

-

While `importApply file arg` is mostly equivalent to `import file arg`, the latter returns a module without a location, as `import` only returns the contained expression. This leads to worse error messages.

-

Using `specialArgs` to provide arguments to all modules. This effectively creates an incomplete module, and requires the user of the module to manually pass the `specialArgs` to the configuration, which is error-prone, verbose, and unnecessary.

The nix file must contain a function that returns a module. A module may itself be a function, so the file is often a function with two positional arguments instead of one. See the example below.

This function does not add support for deduplication and `disabledModules`, although that could be achieved by wrapping the returned module and setting the `key` module attribute. The reason for this omission is that the file path is not guaranteed to be a unique identifier for the module, as two instances of the module may reference different `arg`s in their closures.

Example

```
# lib.nix
imports = [
  (lib.modules.importApply ./module.nix { bar = bar; })
];

# module.nix
{ bar }:
{ lib, config, ... }:
{
  options = ...;
  config = ... bar ...;
}

```

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
importApply =
    modulePath: staticArg: lib.setDefaultModuleLocation modulePath (import modulePath staticArg);

```
