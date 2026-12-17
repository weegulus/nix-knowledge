---
source: cairns/nix-man-development-experimental-features-what-are-experimental-features.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-experimental-features-what-are-experimental-features

> nix 2.35.6+jobserver (live) manual, development/experimental-features.md: What are experimental features? -- Experimental features are considered unstable, which means that they can be changed or removed at any time.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/experimental-features.md`
url: https://nix.dev/manual/nix/latest/development/experimental-features.html

# What are experimental features?

Experimental features are considered unstable, which means that they can be changed or removed at any time.
Users must explicitly enable them by toggling the associated [experimental feature flags](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-experimental-features).
This allows accessing unstable functionality without unwittingly relying on it.

Experimental feature flags were first introduced in [Nix 2.4](https://nix.dev/manual/nix/latest/release-notes/rl-2.4.html).
Before that, Nix did have experimental features, but they were not guarded by flags and were merely documented as unstable.
This was a source of confusion and controversy.

## Related cairns

- [[nix-reference]]
