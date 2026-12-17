+++
name = "nix-lib-types-attrswith"
description = "lib.types.attrsWith -- `types.attrsWith` { *`elemType`*, *`lazy`* ?"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-attrswith"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.attrsWith

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:1430` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/types/attrsWith/

`types.attrsWith` { *`elemType`*, *`lazy`* ? false, *`placeholder`* ? "name" }

An attribute set where all the values are of *`elemType`* type.

Multiple definitions will be merged in the resulting attribute set.

**Parameters**

`elemType` (Required)
: Specifies the type of the values contained in the attribute set.

[`lazy`]{#sec-option-types-composed-attrsWith-lazy}
: Determines whether the set of attribute names is evaluated before or after evaluating any attribute values.

  `lazy = true` is a preferable choice in principle, but requires extra effort if the option value is used as a whole (e.g. `attrNames` or `toJSON`).

  When `lazy` is `true`, the attribute names are determined by looking at the definitions without evaluating them.

  ::: {.warning}
  With `lazy = true`, an attribute whose definitions are all `mkIf false` still counts as present, so `foo ? attr` is `true`.
  Accessing `foo.attr` then throws an error, unless the element type defines `emptyValue` (e.g. `nullOr`), in which case that value is returned.
  :::

  When `lazy` is `false`, the attribute names are determined by evaluating the definitions to see if they are `mkIf` false, but this also causes the evaluation of regular non-`mkIf` definitions.
  Evaluating too much causes multiple problems:
    - infinite recursion if an attribute definition depends on a sibling attribute
    - irrelevant errors are triggered, despite an attribute not really being used
    - performance is worse, if any of the values are expensive to evaluate

  Maintainers of this code recommend:
  - If the attribute set is used _in aggregate_ (e.g. `attrNames`, `toJSON`), use the default `lazy = false;`, so that `mkIf` conditions are evaluated *before* the attribute names are returned.
  - If attributes are accessed _in isolation_ (e.g. `config.foo`), use `lazy = true;` so that `mkIf` conditions are evaluated *after* the attribute names are returned.
    This will be more robust and efficient, as the attribute values are not computed until they are needed.

  It is possible to combine both behaviors using `submodule` with `freeformType = attrsWith { lazy = false; ... }` instead of `attrsWith`, in which case the declared options are allowed to refer to each other, but *only* through the submodule's module arguments. See the following example.

  ::: {#ex-freeform-attrsWith-recursive .example}
  Free-form submodule with recursion
  ---

  This module demonstrates use of a free-form submodule with recursion:

  ```nix
  { lib, ... }:
  let
    inherit (lib) mkOption types;
  in
  {
    options.foo.settings = mkOption {
      type = types.submodule ({ config, ... }: {
        freeformType = types.attrsWith {
          lazy = false;
          elemType = types.str;
        };
        options = {
          name = mkOption { type = types.str; };
          displayName = mkOption { type = types.str; };
        };
      });
    };
    config.foo.settings = { config, ... }: {
      name = "foo";
      displayName = config.name;
      extra = "bar";
      ghost = lib.mkIf false "this disappears";
    };
  }
  ```

  It evaluates to the following configuration:

  ```nix
  {
    foo.settings = {
      name = "foo";
      displayName = "foo";
      extra = "bar";
    };
  }
  ```
  :::

`placeholder` (`String`, default: `name` )
: Placeholder string in documentation for the attribute names.
  The default value `name` results in the placeholder `<name>`

**Behavior**

- `attrsWith { elemType = t; }` is equivalent to `attrsOf t`
- `attrsWith { lazy = true; elemType = t; }` is equivalent to `lazyAttrsOf t`
- `attrsWith { placeholder = "id"; elemType = t; }`

  Displays the option as `foo.<id>` in the manual.
