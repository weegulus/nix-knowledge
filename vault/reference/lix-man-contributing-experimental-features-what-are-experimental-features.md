---
source: cairns/lix-man-contributing-experimental-features-what-are-experimental-features.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-contributing-experimental-features-what-are-experimental-features

> lix 2.96.0 manual, contributing/experimental-features.md: What are experimental features? -- Experimental features are considered unstable, which means that they can be changed or removed at any time.

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/contributing/experimental-features.md`

# What are experimental features?

Experimental features are considered unstable, which means that they can be changed or removed at any time.
Users must explicitly enable them by toggling the associated [experimental feature flags](https://docs.lix.systems/manual/lix/stable/command-ref/conf-file.html#conf-experimental-features).
This allows accessing unstable functionality without unwittingly relying on it.

Experimental feature flags were first introduced in [Nix 2.4](https://docs.lix.systems/manual/lix/stable/release-notes/rl-2.4.html).
Before that, Nix did have experimental features, but they were not guarded by flags and were merely documented as unstable.
This was a source of confusion and controversy.

## Related cairns

- [[nix-reference]]
