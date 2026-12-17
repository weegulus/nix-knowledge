+++
name = "nix-lib-attrsets-filterattrs"
description = "lib.attrsets.filterAttrs -- Filter an attribute set by removing all attributes for which the given predicate return false."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-filterattrs", "lib-filterattrs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.filterAttrs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:667` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.filterAttrs`

noogle: https://noogle.dev/f/lib/attrsets/filterAttrs/

Filter an attribute set by removing all attributes for which the
given predicate return false.

# Inputs

`pred`

: Predicate taking an attribute name and an attribute value, which returns `true` to include the attribute, or `false` to exclude the attribute.

  <!-- TIP -->
  If possible, decide on `name` first and on `value` only if necessary.
  This avoids evaluating the value if the name is already enough, making it possible, potentially, to have the argument reference the return value.
  (Depending on context, that could still be considered a self reference by users; a common pattern in Nix.)

  <!-- TIP -->
  `filterAttrs` is occasionally the cause of infinite recursion in configuration systems that allow self-references.
  To support the widest range of user-provided logic, perform the `filterAttrs` call as late as possible.
  Typically that's right before using it in a derivation, as opposed to an implicit conversion whose result is accessible to the user's expressions.

`set`

: The attribute set to filter

# Type

```
filterAttrs :: (String -> a -> Bool) -> { [String] :: a } -> { [String] :: a }
```

# Examples
:::{.example}
## `lib.attrsets.filterAttrs` usage example

```nix
filterAttrs (n: v: n == "foo") { foo = 1; bar = 2; }
=> { foo = 1; }
```

:::
