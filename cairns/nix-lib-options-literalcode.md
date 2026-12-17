+++
name = "nix-lib-options-literalcode"
description = "lib.options.literalCode -- For use in the `defaultText` and `example` option attributes."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-options-literalcode"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.options.literalCode

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/options.nix:760` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/options/literalCode/

For use in the `defaultText` and `example` option attributes. Causes the
given string to be rendered verbatim in the documentation as a code
block with the language bassed on the provided input tag.

If you wish to render Nix code, please see `literalExpression`.

# Examples
:::{.example}
## `literalCode` usage example

```nix
myPythonScript = mkOption {
  type = types.str;
  description = ''
    Example python script used by a module
  '';
  example = literalCode "python" ''
    print("Hello world!")
  '';
};
```

:::

# Inputs

`languageTag`

: The language tag to use when producing the code block (i.e. `js`, `rs`, etc).

`text`

: The text to render as a Nix expression
