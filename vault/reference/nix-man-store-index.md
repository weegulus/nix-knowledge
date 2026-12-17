---
source: cairns/nix-man-store-index.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-index

> nix 2.35.6+jobserver (live) manual, store/index.md: Nix Store -- The *Nix store* is an abstraction to store immutable file system data (such as software packages) that can have dependencies on other such data.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/index.md`
url: https://nix.dev/manual/nix/latest/store/index.html

# Nix Store

The *Nix store* is an abstraction to store immutable file system data (such as software packages) that can have dependencies on other such data.

Concretely, albeit using concepts that are only defined in the rest of the chapter, a store consists of:

- A set of [store objects][store object], the immutable file system data.

  This can also be looked at as a map from [store paths][store path] to store objects.

- A set of [derivations][derivation], instructions for building store objects.

  This can also be looked at as a map from [store paths][store path] to derivations.
  Since store paths to derivations always end in `.drv`, and store paths to other store objects never do, the two maps can also be combined into one.
  Derivations can also be encoded as store objects too.

- A [build trace], a record of which derivations have been built and what they produced.

  > **Warning**
  >
  > The concept of a build trace is currently
  > [**experimental**](https://nix.dev/manual/nix/latest/development/experimental-features.html#xp-feature-ca-derivations)
  > and subject to change.

There are [multiple types of Nix stores][store type] with different capabilities, such as the default one on the [local file system][local store] (`/nix/store`) or [binary caches][binary cache].

[store object]: ./store-object.md
[store path]: ./store-path.md
[derivation]: ./derivation/index.md
[build trace]: ./build-trace.md

[store type]: ./types/index.md
[local store]: ./types/local-store.md
[binary cache]: ./types/http-binary-cache-store.md

## Related cairns

- [[nix-reference]]
