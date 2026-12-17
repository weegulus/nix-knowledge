---
source: cairns/nix-man-language-constructs-lookup-path.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-constructs-lookup-path

> nix 2.35.6+jobserver (live) manual, language/constructs/lookup-path.md: Lookup path -- Syntax *lookup-path* = `<` *identifier* [ `/` *identifier* ]...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/constructs/lookup-path.md`
url: https://nix.dev/manual/nix/latest/language/constructs/lookup-path.html

# Lookup path

> **Syntax**
>
> *lookup-path* = `<` *identifier* [ `/` *identifier* ]... `>`

A lookup path is an identifier with an optional path suffix that resolves to a [path value](https://nix.dev/manual/nix/latest/language/types.html#type-path) if the identifier matches a search path entry in [`builtins.nixPath`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-nixPath).
The algorithm for lookup path resolution is described in the documentation on [`builtins.findFile`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-findFile).

> **Example**
>
> ```nix
> <nixpkgs>
>```
>
>     /nix/var/nix/profiles/per-user/root/channels/nixpkgs

> **Example**
>
> ```nix
> <nixpkgs/nixos>
>```
>
>     /nix/var/nix/profiles/per-user/root/channels/nixpkgs/nixos

## Related cairns

- [[nix-reference]]
