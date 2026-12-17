+++
name = "nix-lib-sources-trace"
description = "lib.sources.trace -- Add logging to a source, for troubleshooting the filtering behavior."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-sources-trace"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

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
