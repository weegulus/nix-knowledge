---
source: cairns/nix-man-store-building-processing-outputs.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-building-processing-outputs

> nix 2.35.6+jobserver (live) manual, store/building.md: Processing outputs -- If the builder exited successfully, the following steps happen in order to turn the output directories left behind by the builder into proper store objects:...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/building.md`
url: https://nix.dev/manual/nix/latest/store/building.html

## Processing outputs

If the builder exited successfully, the following steps happen in order to turn the output directories left behind by the builder into proper store objects:

- **Normalize the file permissions**

  The files must conform to the model described in the [Exposing in OS file systems](./file-system-object/os-file-system.md) section.
  For example, timestamps and permissions are canonicalised.

- **Calculate the references**

  Nix scans each output path for [references] to input store objects by looking for the [digest][store path digest] of each input.
  (The name part and the [store directory path] are ignored when scanning; an input's hash part that is neither followed by a `-` nor proceeded by a `/` still scans as a reference.)
  Since these are potential runtime dependencies, Nix will register them as references of the output store object they occur in.

  Nix also scans for references from one output to another in the same way, because outputs are allowed to refer to each other.

  The outputs' references must form a [directed acyclic graph](https://nix.dev/manual/nix/latest/glossary.html#gloss-directed-acyclic-graph).
  (This is not a special restriction for outputs; it is true for the references of all store objects in general.)

  In the case of derivations with output paths that are fixed in advance (i.e. [input-addressing] derivations, or [fixed content-addressing] derivations), the actual final store path to each output is used during the build if possible.
  For [floating content-addressing] derivations, however, the final store path is not known in advance by definition.
  Scratch store paths must therefore be used instead.
  Scanning will use those scratch paths, but then any output-to-be that contains such a scanned scratch path must be rewritten to instead use the final (content-addressed) path of the output in question.

At this point, the file system data is in the proper form, and the valid acyclic reference data for each output is also calculated, so the outputs are added to the store as proper store objects.
Additionally, those store objects (at least in the case that they are [content-addressed][content-addressing]) can be associated with the derivation in the [build trace] in the record for a successful build.

> **Implementation detail**
>
> Nix will normally clean up and remove the temporary build directory after every build, successful or unsuccessful.
> The builder doesn't know whether Nix does or not, however, as it will have exited before the build directory is cleaned up, and it will not see any old build directory if (after a failed build) it is run again.
> The [`--keep-failed`](https://nix.dev/manual/nix/latest/command-ref/opt-common.html#opt-keep-failed) option can be specified to keep the build directory in the case of a failing build.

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
