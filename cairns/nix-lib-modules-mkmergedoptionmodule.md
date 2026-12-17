+++
name = "nix-lib-modules-mkmergedoptionmodule"
description = "lib.modules.mkMergedOptionModule -- Returns a module that causes a warning to be shown if any of the \"from\" option is defined; the defined values can be used in the \"mergeFn\" to set the \"to\" value."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-mkmergedoptionmodule", "lib-mkmergedoptionmodule"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.mkMergedOptionModule

source: https://noogle.dev/f/lib/modules/mkMergedOptionModule/ (fetched 2026-12-08T03:43:28Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mkMergedOptionModule`

### mkMergedOptionModule

## lib.modules.mkMergedOptionModule

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Returns a module that causes a warning to be shown if any of the "from" option is defined; the defined values can be used in the "mergeFn" to set the "to" value. This function can be used to merge multiple options into one that has a different type.

"mergeFn" takes the module "config" as a parameter and must return a value of "to" option type.

mkMergedOptionModule [ [ "a" "b" "c" ] [ "d" "e" "f" ] ] [ "x" "y" "z" ] (config: let value = p: getAttrFromPath p config; in if (value [ "a" "b" "c" ]) == true then "foo" else if (value [ "d" "e" "f" ]) == true then "bar" else "baz")

- options.a.b.c is a removed boolean option
- options.d.e.f is a removed boolean option
- options.x.y.z is a new str option that combines a.b.c and d.e.f functionality

This show a warning if any a.b.c or d.e.f is set, and set the value of x.y.z to the result of the merge function

### Inputs

`from`

1. Function argument

`to`

2. Function argument

`mergeFn`

3. Function argument

##### Noogle detected

### Aliases

- lib.mkMergedOptionModule

### Implementation

The following is the current implementation of this function.

```
mkMergedOptionModule =
    from: to: mergeFn:
    { config, options, ... }:
    {
      options = foldl' recursiveUpdate { } (
        map (
          path:
          setAttrByPath path (mkOption {
            visible = false;
            # To use the value in mergeFn without triggering errors
            default = "_mkMergedOptionModule";
          })
        ) from
      );

      config = {
        warnings = filter (x: x != "") (
          map (
            f:
            let
              val = getAttrFromPath f config;
              opt = getAttrFromPath f options;
            in
            optionalString (val != "_mkMergedOptionModule")
              "The option `${showOption f}' defined in ${showFiles opt.files} has been changed to `${showOption to}' that has a different type. Please read `${showOption to}' documentation and update your configuration accordingly."
          ) from
        );
      }
      // setAttrByPath to (
        mkMerge (
          optional (any (f: (getAttrFromPath f config) != "_mkMergedOptionModule") from) (mergeFn config)
        )
      );
    };

```
