---
source: cairns/nixpkgs-man-functions-debug.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-functions-debug

> nixpkgs manual, functions/debug.section.md: Debugging Nix Expressions -- Nix is a unityped, dynamic language, this means any value can potentially appear anywhere.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/functions/debug.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-debug

# Debugging Nix Expressions {#sec-debug}

Nix is a unityped, dynamic language, this means any value can potentially appear anywhere. Since it is also non-strict, evaluation order and what is ultimately evaluated might surprise you. Therefore, it is important to be able to debug Nix expressions.

In the `lib/debug.nix` file you will find a number of functions that help (pretty-)printing values while evaluation is running. You can even specify how deep these values should be printed recursively, and transform them on the fly. Please consult the docstrings in `lib/debug.nix` for usage information.

## Related cairns

- [[nix-reference]]
