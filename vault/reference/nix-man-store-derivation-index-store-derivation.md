---
source: cairns/nix-man-store-derivation-index-store-derivation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-derivation-index-store-derivation

> nix 2.35.6+jobserver (live) manual, store/derivation/index.md: Store Derivation -- A derivation is a specification for running an executable on precisely defined input to produce one or more [store objects][store object].

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/derivation/index.md`
url: https://nix.dev/manual/nix/latest/store/derivation/index.html#store-derivation

## Store Derivation {#store-derivation}

A derivation is a specification for running an executable on precisely defined input to produce one or more [store objects][store object].
These store objects are known as the derivation's *outputs*.

Derivations are *built*, in which case the process is spawned according to the spec, and when it exits, required to leave behind files which will (after post-processing) become the outputs of the derivation.
This process is described in detail in [Building](https://nix.dev/manual/nix/latest/store/building.html).

<!--
Some of these things are described directly below, but we envision with more material the exposition will probably want to migrate to separate pages benough this.
See outputs spec for an example of this one that migrated to its own page.
-->

A derivation consists of:

 - A name

 - An [inputs specification][inputs], a set of [deriving paths][deriving path]

 - An [outputs specification][outputs], specifying which outputs should be produced, and various metadata about them.

 - The ["system" type][system] (e.g. `x86_64-linux`) where the executable is to run.

 - The [process creation fields]: to spawn the arbitrary process which will perform the build step.

[store derivation]: #store-derivation
[inputs]: #inputs
[input]: #inputs
[outputs]: ./outputs/index.md
[output]: ./outputs/index.md
[process creation fields]: #process-creation-fields
[builder]: #builder
[args]: #args
[env]: #env
[system]: #system
[content-addressed store]: https://nix.dev/manual/nix/latest/glossary.html#gloss-content-addressed-store
[build system]: https://nix.dev/manual/nix/latest/glossary.html#gloss-build-system

## Related cairns

- [[nix-reference]]
