---
source: cairns/nix-lib-sources-trace.md
tags: [nix-ref-generated, nix-ref-lib, lib-sources-trace]
type: reference
status: active
verified: 2026-12-08
---

> lib.sources.trace -- Add logging to a source, for troubleshooting the filtering behavior.

# lib.sources.trace

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/sources.nix:192` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/sources/trace/

Add logging to a source, for troubleshooting the filtering behavior.

# Inputs

`src`

: Source to debug. The returned source will behave like this source, but also log its filter invocations.

# Type

```
sources.trace :: SourceLike -> Source
```

## Related cairns

- [[nix-reference]]
