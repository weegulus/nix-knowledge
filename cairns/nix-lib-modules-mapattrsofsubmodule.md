+++
name = "nix-lib-modules-mapattrsofsubmodule"
description = "lib.modules.mapAttrsOfSubmodule -- Consume the `options` metadata of the submodules typed by `attrsOf submodule`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-mapattrsofsubmodule"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.mapAttrsOfSubmodule

source: https://noogle.dev/f/lib/modules/mapAttrsOfSubmodule/ (fetched 2026-12-08T03:42:55Z, noogle's nixpkgs master, not the pin this reference was generated from)

### mapAttrsOfSubmodule

## lib.modules.mapAttrsOfSubmodule

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Consume the `options` metadata of the submodules typed by `attrsOf submodule`.

It also works with `lazyAttrsOf` and `attrsWith`.

### Inputs

-

A function that takes `name: { cfg, opt }:` and returns anything. `name` is the attribute name at the level of `attrsOf`. `cfg` is the corresponding option value, as typically found in `config`. `opt` is the corresponding evaluated option, as typically found in `options`.

-

An `options` attribute value, e.g. `options.users.groups`.

### Output

An attribute set whose attribute names correspond to the definitions of the option, and whose values are the return value of the passed function.

### Type

```
mapAttrsOfSubmodule :: (String -> { cfg :: AttrSet, opt :: AttrSet } -> a) -> Option -> AttrSetOf a

```

`Option` refers to an evaluated option, retrievable from the `options` module argument or the `options` configuration attribute returned by `evalModules`. It carries attribute `_type = "option";`.

### Example

### Use `mapAttrsOfSubmodule` to distinguish which NixOS system services are explicitly enabled or disabled

```
lib.modules.mapAttrsOfSubmodule
  (name: { cfg, opt }:
    {
      isExplicit = opt.enable.highestPrio < (lib.mkOptionDefault null).priority;
      value = cfg.enable;
    })
  (pkgs.nixos { }).options.systemd.services
=>
{
  console-getty = {
    isExplicit = true;
    value = false;
  };
  "container-getty@" = {
    isExplicit = false;
    value = true;
  };
  # ...
}

```

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
mapAttrsOfSubmodule =
    f: opt:
    assert opt._type or null == "option";
    assert opt.type.name == "attrsOf" || opt.type.name == "lazyAttrsOf";
    assert opt.type.nestedTypes.elemType.name == "submodule";

    mapAttrs (
      name: attrMeta:
      f name {
        cfg = attrMeta.configuration.config;
        opt = attrMeta.configuration.options;
      }
    ) opt.valueMeta.attrs;

```
