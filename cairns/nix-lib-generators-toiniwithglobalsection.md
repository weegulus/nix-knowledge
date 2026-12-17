+++
name = "nix-lib-generators-toiniwithglobalsection"
description = "lib.generators.toINIWithGlobalSection -- Generate an INI-style config file from an attrset specifying the global section (no header), and an attrset of sections to an attrset of key-value pairs."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-generators-toiniwithglobalsection"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.generators.toINIWithGlobalSection

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/generators.nix:337` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/generators/toINIWithGlobalSection/

Generate an INI-style config file from an attrset
specifying the global section (no header), and an
attrset of sections to an attrset of key-value pairs.

# Inputs

1\. Structured function argument

: mkSectionName (optional, default: `(name: escape [ "[" "]" ] name)`)
  : apply transformations (e.g. escapes) to section names

: mkKeyValue (optional, default: `{} "="`)
  : format a setting line from key and value

: listsAsDuplicateKeys (optional, default: `false`)
  : allow lists as values for duplicate keys

2\. Structured function argument

: globalSection (required)
  : global section key-value pairs

: sections (optional, default: `{}`)
  : attrset of sections to key-value pairs

# Examples
:::{.example}
## `lib.generators.toINIWithGlobalSection` usage example

```nix
generators.toINIWithGlobalSection {} {
  globalSection = {
    someGlobalKey = "hi";
  };
  sections = {
    foo = { hi = "${pkgs.hello}"; ciao = "bar"; };
    baz = { "also, integers" = 42; };
}

> someGlobalKey=hi
>
> [baz]
> also, integers=42
>
> [foo]
> ciao=bar
> hi=/nix/store/y93qql1p5ggfnaqjjqhxcw0vqw95rlz0-hello-2.10
```

The mk* configuration attributes can generically change
the way sections and key-value strings are generated.

For more examples see the test cases in ./tests/misc.nix.

:::

If you don’t need a global section, you can also use
`generators.toINI` directly, which only takes
the part in `sections`.
