+++
name = "nix-lib-options-mkpackageoption"
description = "lib.options.mkPackageOption -- Creates an Option attribute set for an option that specifies the package a module should use for some purpose."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-options-mkpackageoption", "lib-mkpackageoption"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.options.mkPackageOption

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/options.nix:309` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mkPackageOption`

noogle: https://noogle.dev/f/lib/options/mkPackageOption/

Creates an Option attribute set for an option that specifies the
package a module should use for some purpose.

The package is specified in the third argument under `default` as a list of strings
representing its attribute path in nixpkgs (or another package set).
Because of this, you need to pass nixpkgs itself (usually `pkgs` in a module;
alternatively to nixpkgs itself, another package set) as the first argument.

If you pass another package set you should set the `pkgsText` option.
This option is used to display the expression for the package set. It is `"pkgs"` by default.
If your expression is complex you should parenthesize it, as the `pkgsText` argument
is usually immediately followed by an attribute lookup (`.`).

The second argument may be either a string or a list of strings.
It provides the display name of the package in the description of the generated option
(using only the last element if the passed value is a list)
and serves as the fallback value for the `default` argument.

To include extra information in the description, pass `extraDescription` to
append arbitrary text to the generated description.

You can also pass an `example` value, either a literal string or an attribute path.

The `default` argument can be omitted if the provided name is
an attribute of pkgs (if `name` is a string) or a valid attribute path in pkgs (if `name` is a list).
You can also set `default` to just a string in which case it is interpreted as an attribute name
(a singleton attribute path, if you will).

If you wish to explicitly provide no default, pass `null` as `default`.

If you want users to be able to set no package, pass `nullable = true`.
In this mode a `default = null` will not be interpreted as no default and is interpreted literally.

# Inputs

`pkgs`

: Package set (an instantiation of nixpkgs such as pkgs in modules or another package set)

`name`

: Name for the package, shown in option description

Structured function argument
: Attribute set containing the following attributes.

  `nullable`
  : Optional whether the package can be null, for example to disable installing a package altogether. Default: `false`

  `default`
  : Optional attribute path where the default package is located. Default: `name`
    If omitted will be copied from `name`

  `example`
  : Optional string or an attribute path to use as an example. Default: `null`

  `extraDescription`
  : Optional additional text to include in the option description. Default: `""`

  `pkgsText`
  : Optional representation of the package set passed as pkgs. Default: `"pkgs"`

# Type

```
mkPackageOption :: Pkgs -> (String | [String]) -> { nullable? :: Bool; default? :: String | [String]; example? :: Null | String | [String]; extraDescription? :: String; pkgsText? :: String; } -> Option
```

# Examples
:::{.example}
## `lib.options.mkPackageOption` usage example

```nix
mkPackageOption pkgs "hello" { }
=> { ...; default = pkgs.hello; defaultText = literalExpression "pkgs.hello"; description = "The hello package to use."; type = package; }

mkPackageOption pkgs "GHC" {
  default = [ "ghc" ];
  example = "pkgs.haskellPackages.ghc.withPackages (hkgs: [ hkgs.primes ])";
}
=> { ...; default = pkgs.ghc; defaultText = literalExpression "pkgs.ghc"; description = "The GHC package to use."; example = literalExpression "pkgs.haskellPackages.ghc.withPackages (hkgs: [ hkgs.primes ])"; type = package; }

mkPackageOption pkgs [ "python3Packages" "pytorch" ] {
  extraDescription = "This is an example and doesn't actually do anything.";
}
=> { ...; default = pkgs.python3Packages.pytorch; defaultText = literalExpression "pkgs.python3Packages.pytorch"; description = "The pytorch package to use. This is an example and doesn't actually do anything."; type = package; }

mkPackageOption pkgs "nushell" {
  nullable = true;
}
=> { ...; default = pkgs.nushell; defaultText = literalExpression "pkgs.nushell"; description = "The nushell package to use."; type = nullOr package; }

mkPackageOption pkgs "coreutils" {
  default = null;
}
=> { ...; description = "The coreutils package to use."; type = package; }

mkPackageOption pkgs "dbus" {
  nullable = true;
  default = null;
}
=> { ...; default = null; description = "The dbus package to use."; type = nullOr package; }

mkPackageOption pkgs.javaPackages "OpenJFX" {
  default = "openjfx20";
  pkgsText = "pkgs.javaPackages";
}
=> { ...; default = pkgs.javaPackages.openjfx20; defaultText = literalExpression "pkgs.javaPackages.openjfx20"; description = "The OpenJFX package to use."; type = package; }
```

:::
