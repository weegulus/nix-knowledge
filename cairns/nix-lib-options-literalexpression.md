+++
name = "nix-lib-options-literalexpression"
description = "lib.options.literalExpression -- For use in the `defaultText` and `example` option attributes."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-options-literalexpression", "lib-literalexpression"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.options.literalExpression

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/options.nix:715` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.literalExpression`

noogle: https://noogle.dev/f/lib/options/literalExpression/

For use in the `defaultText` and `example` option attributes. Causes the
given string to be rendered verbatim in the documentation as Nix code. This
is necessary for complex values, e.g. functions, or values that depend on
other values or packages.

# Examples
:::{.example}
## `literalExpression` usage example

```nix
llvmPackages = mkOption {
  type = types.str;
  description = ''
    Version of llvm packages to use for
    this module
  '';
  example = literalExpression ''
    llvmPackages = pkgs.llvmPackages_20;
  '';
};
```

:::

# Inputs

`text`

: The text to render as a Nix expression
