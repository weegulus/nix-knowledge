---
source: cairns/manix-man-store-building-concurrent-processing-via-ipc.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-store-building-concurrent-processing-via-ipc

> manix 2.37.0pre-5cc4538 manual, store/building.md: Concurrent processing via IPC -- With this method, the builder communicates with Nix during the build using inter-process communication (IPC).

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/store/building.md`

### Concurrent processing via IPC

With this method, the builder communicates with Nix during the build using inter-process communication (IPC).

> **Implementation detail**
>
> The current implementation, `builder-rpc-v0`, exposes its interface over a limited form of the Nix daemon socket.
> Builders may use it either with their own implementation of the Nix protocol, or with the `nix store add` and `nix store submit-output` commands.
>
> Derivations with `builder-rpc-v0` in their set of [`requiredSystemFeatures`](https://nix.dev/manual/nix/latest/language/advanced-attributes.html#adv-attr-requiredSystemFeatures)
> will not receive output paths in their environment, and are expected to submit all outputs with the aforementioned commands or protocol.

Instead of leaving files behind for Nix to process after exit, the builder explicitly requests the daemon create store objects one at a time, then sends commands assigning output names to the just-created store objects.

Scanning for references proceeds as usual for each store object creation request, but the set of potential references to be scanned is greater: it includes both all inputs (as before) and also all previously-added store objects.
This means, if output `bar` is supposed to reference output `foo`, `foo` should be created first, and `bar` second.

All store objects being created are content-addressed (there is no support for input-addressed outputs with the IPC approach).
When a store object is created, its content address store path will be calculated by Nix and then returned in the IPC response message.
The builder then knows what store path to use in subsequent store objects in order for reference scanning to pick them up.

This overall approach has several advantages:

- **No Nix-side rewriting**

  For content-addressed outputs, the builder is responsible for adding outputs in reference order, using the store paths from earlier adds in later ones.
  This avoids the fragile rewriting that would otherwise be needed to fix up output-to-output references described above.
  The builder, unlike Nix itself, is free to leverage domain-specific knowledge to do a better job. For example it can

  - uncompress, rewrite, and then recompress man pages, to not miss references hidden by compression.

  - make sure to rewrite data that is to be signed, like Apple binaries, before signing that data, so as not to invalidate any signatures by mistake.

- **Pipelining**

  Downstream builds that only need some outputs (e.g., a "dev" or "headers" output) can start without waiting for all outputs to be ready.
  Nix doesn't yet implement this, but it could and should.

The major *disadvantage* of this approach is that it doesn't yet support self-references.
Unlike acyclic output-to-output references, self-references fundamentally do require rewriting.
The output-to-output case was only a challenge in the traditional case because all the outputs were submitted simultaneously, whereas the self-reference case is fundamentally challenging because of what it means for a hash function to be secure, as described above.
Neither batched (traditional) nor serial (IPC) submission of outputs can avoid this fundamental property of secure hash functions.
We could add support for such rewriting just for self-references, as is done for the traditional post-build processing, but we haven't yet done so as the very point of the IPC approach is to free Nix from any obligation to rewrite black-box data in unsound ways.

[references]: ./store-object.md#references
[store path digest]: ./store-path.md#digest
[store object]: ./store-object.md
[Nix instance]: https://nix.dev/manual/nix/latest/glossary.html#gloss-nix-instance
[content-addressing]: ./derivation/outputs/content-address.md
[input-addressing]: ./derivation/outputs/input-address.md
[fixed content-addressing]: ./derivation/outputs/content-address.md#fixed
[floating content-addressing]: ./derivation/outputs/content-address.md#floating
[build trace]: ./build-trace.md

## Related cairns

- [[nix-reference]]
