---
source: cairns/nix-man-language-string-context-constructing-string-contexts.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-string-context-constructing-string-contexts

> nix 2.35.6+jobserver (live) manual, language/string-context.md: Constructing string contexts -- [`builtins.appendContext`] will create a copy of a string, but with additional string context elements.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/string-context.md`
url: https://nix.dev/manual/nix/latest/language/string-context.html

## Constructing string contexts

[`builtins.appendContext`] will create a copy of a string, but with additional string context elements.
The context is specified explicitly by an [attribute set] in the format that [`builtins.hasContext`] produces.
A string with arbitrary contexts can be made like this:

1. Create a string with the desired string context elements.
   (The contents of the string do not matter.)
2. Dump its context with [`builtins.getContext`].
3. Combine it with a base string and repeated [`builtins.appendContext`] calls.

[`builtins.appendContext`]: ./builtins.md#builtins-appendContext

## Related cairns

- [[nix-reference]]
