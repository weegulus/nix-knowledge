---
source: cairns/nix-man-language-string-context-clearing-string-contexts.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-string-context-clearing-string-contexts

> nix 2.35.6+jobserver (live) manual, language/string-context.md: Clearing string contexts -- `builtins.unsafeDiscardStringContext` will make a copy of a string, but with an empty string context.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/string-context.md`
url: https://nix.dev/manual/nix/latest/language/string-context.html

## Clearing string contexts

[`builtins.unsafeDiscardStringContext`](./builtins.md#builtins-unsafeDiscardStringContext) will make a copy of a string, but with an empty string context.
The returned string can be used in more ways, e.g. by operators that require the string context to be empty.
The requirement to explicitly discard the string context in such use cases helps ensure that string context elements are not lost by mistake.
The "unsafe" marker is only there to remind that Nix normally guarantees that dependencies are tracked, whereas the returned string has lost them.

## Related cairns

- [[nix-reference]]
