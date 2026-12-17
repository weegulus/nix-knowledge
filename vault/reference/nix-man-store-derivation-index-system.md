---
source: cairns/nix-man-store-derivation-index-system.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-derivation-index-system

> nix 2.35.6+jobserver (live) manual, store/derivation/index.md: System -- The system type on which the `builder` executable is meant to be run.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/derivation/index.md`
url: https://nix.dev/manual/nix/latest/store/derivation/index.html#system

### System {#system}

The system type on which the [`builder`](#builder) executable is meant to be run.

A necessary condition for Nix to schedule a given derivation on some [Nix instance] is for the "system" of that derivation to match that instance's [`system` configuration option] or [`extra-platforms` configuration option].

By putting the `system` in each derivation, Nix allows *heterogeneous* build plans, where not all steps can be run on the same machine or same sort of machine.
Nix can schedule builds such that it automatically builds on other platforms by [forwarding build requests](https://nix.dev/manual/nix/latest/advanced-topics/distributed-builds.html) to other Nix instances.

[`system` configuration option]: https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-system
[`extra-platforms` configuration option]: https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-extra-platforms

[content-addressing derivation]: https://nix.dev/manual/nix/latest/glossary.html#gloss-content-addressing-derivation
[realise]: https://nix.dev/manual/nix/latest/glossary.html#gloss-realise
[store object]: https://nix.dev/manual/nix/latest/store/store-object.html
[store path]: https://nix.dev/manual/nix/latest/store/store-path.html

## Related cairns

- [[nix-reference]]
