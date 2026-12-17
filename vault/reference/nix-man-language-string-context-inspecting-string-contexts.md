---
source: cairns/nix-man-language-string-context-inspecting-string-contexts.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-string-context-inspecting-string-contexts

> nix 2.35.6+jobserver (live) manual, language/string-context.md: Inspecting string contexts -- Most basically, [`builtins.hasContext`] will tell whether a string has a non-empty context.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/string-context.md`
url: https://nix.dev/manual/nix/latest/language/string-context.html

## Inspecting string contexts

Most basically, [`builtins.hasContext`] will tell whether a string has a non-empty context.

When more granular information is needed, [`builtins.getContext`] can be used.
It creates an [attribute set] representing the string context, which can be inspected as usual.

[`builtins.hasContext`]: ./builtins.md#builtins-hasContext
[`builtins.getContext`]: ./builtins.md#builtins-getContext
[attribute set]: ./types.md#type-attrs

## Related cairns

- [[nix-reference]]
