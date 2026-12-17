---
source: cairns/nix-lib-trivial-inpureevalmode.md
tags: [nix-ref-generated, nix-ref-lib, lib-trivial-inpureevalmode]
type: reference
status: active
verified: 2026-12-08
---

> lib.trivial.inPureEvalMode -- Determine whether the function is being called from inside pure-eval mode by seeing whether `builtins` contains `currentSystem`.

# lib.trivial.inPureEvalMode

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:572` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

Determine whether the function is being called from inside pure-eval mode
by seeing whether `builtins` contains `currentSystem`. If not, we must be in
pure-eval mode.

# Type

```
inPureEvalMode :: Bool
```

## Related cairns

- [[nix-reference]]
