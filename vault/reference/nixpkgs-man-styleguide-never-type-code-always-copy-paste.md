---
source: cairns/nixpkgs-man-styleguide-never-type-code-always-copy-paste.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-styleguide-never-type-code-always-copy-paste

> nixpkgs manual, styleguide.md: Never type code — always copy-paste -- Always copy commands and code from a terminal where you just ran them successfully.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/styleguide.md`

### Never type code — always copy-paste

Always copy commands and code from a terminal where you just ran them successfully. Never retype from memory.

**Don't:**

> Retype a command from memory into the documentation.
>
> Retype code into a code-block from memory

**Do:**

> Paste commands directly from the shell or IDE.
>
> Paste code that has been successfully validated with nix-instantiate or nix-build

Replace sensitive values with placeholders: `<YOUR-KEY>`, `<YOUR-HOST>`, `<YOUR-TOKEN>`.

Typed-from-memory commands introduce subtle errors. Even the most experienced software developers have occasional typos.

## Related cairns

- [[nix-reference]]
