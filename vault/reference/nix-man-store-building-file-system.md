---
source: cairns/nix-man-store-building-file-system.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-building-file-system

> nix 2.35.6+jobserver (live) manual, store/building.md: File system -- The builder should have access to a limited file system where only certain objects are available.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/building.md`
url: https://nix.dev/manual/nix/latest/store/building.html

### File system

The builder should have access to a limited file system where only certain objects are available.
The most important exposed files are the inputs (other store objects) of the (resolved) derivation.
Additionally, some other files are exposed.

#### Store inputs

The builder will be run against a file system in which the [store directory][store directory path] contains the [closure] of the inputs.
In particular, consider a store that just contains this closure.
That store is exposed to the file system according to the rules specified in the [Exposing Store Objects in OS File Systems](./store-path.md#exposing) documentation.
This precisely defines the file system layout of the store that should be visible to the builder process.

> **Note**
>
> Historically, Nix exposed *at least* the following store contents to the builder, but also arbitrarily other store objects, due to limitations around operating systems' file system virtualization capabilities, and wanting to avoid copying or moving files.
> It still can do this in so-called *unsandboxed* builds.
>
> Such builds should be considered discouraged, but one that works less badly against non-mischievous derivations than might be expected.
> This is because store paths are relatively unpredictable, so a well-behaved program is unlikely to stumble upon a store object it wasn't supposed to know about.
>
> As operating systems developed better file system primitives, the need for disabling sandboxing has lessened greatly over the years, and this trend should continue into the future.

The outputs are expected to be created in that store directory as if they were valid store objects.
(They are just files during builder execution, but during [processing outputs](#processing-outputs) they will be turned into proper store objects.)
The [environment variables](#env-vars) for each output indicate where the builder should write them;
Nix ensures that those paths do not yet exist when the builder is run.

> **Note**
>
> In sandboxed builds, ensuring that the outputs do not exist in the store directory is trivial.
> In unsandboxed builds, it is harder in general.
> In the worst case, the derivation is in fact rewritten so different output paths are used instead, and then the outputs are rewritten back to the intended output paths after.
> In the content-addressing case rewriting would be needed either way, but in the input-addressing case, this is a significant degradation, as the point of input addressing is to avoid rewrites by knowing output paths in advance.

[realised]: https://nix.dev/manual/nix/latest/glossary.html#gloss-realise
[closure]: https://nix.dev/manual/nix/latest/glossary.html#gloss-closure
[store directory path]: ./store-path.md#store-directory-path

## Related cairns

- [[nix-reference]]
