---
source: cairns/manix-man-store-building-traditional-post-build-processing.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-store-building-traditional-post-build-processing

> manix 2.37.0pre-5cc4538 manual, store/building.md: Traditional (post-build) processing -- With the traditional method, the builder process on exit should have left behind files for each output the derivation is supposed to produce.

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/store/building.md`

### Traditional (post-build) processing

With the traditional method, the builder process on exit should have left behind files for each output the derivation is supposed to produce.
The files must be processed to turn them into bona fide store objects.
If the processing succeeds, those store objects are associated with the derivation as (the results of) a successful build.

Nix also scans for references from one output to another in the same way, because outputs are allowed to refer to each other.
The outputs' references must form a [directed acyclic graph](https://nix.dev/manual/nix/latest/glossary.html#gloss-directed-acyclic-graph).
(This is not a special restriction for outputs; it is true for the references of all store objects in general.)

In the case of derivations with output paths that are fixed in advance (i.e. [input-addressing] derivations, or [fixed content-addressing] derivations), the actual final store path to each output is used during the build if possible.
For [floating content-addressing] derivations, however, the final store path is not known in advance by definition.
Scratch store paths must therefore be used instead.
Scanning will use those scratch paths, but then any output-to-be that contains such a scanned scratch path must be rewritten to instead use the final (content-addressed) path of the output in question.

In addition to output-to-output references, rewriting is also needed to support self-references in the content-addressing case.
An output may contain its own store path digest, which is a self-reference.
Hash functions which are secure cannot allow the easy calculation of the quasi-fixed points needed to support self-references "natively", so instead we replace all would-be self-references with a sentinel value, and then rewrite the sentinel value to be the final store path digest.
Superficially, this post-hashing rewriting breaks the content address, but as the self-references are easily identified, the rewriting can be inverted to yield the original hashed data, allowing verifying the content address after all.

At this point, the file system data is in the proper form, and the valid acyclic reference data for each output is also calculated, so the outputs are added to the store as proper store objects.
Additionally, those store objects (at least in the case that they are [content-addressed][content-addressing]) can be associated with the derivation in the [build trace] in the record for a successful build.

> **Implementation detail**
>
> Nix will normally clean up and remove the temporary build directory after every build, successful or unsuccessful.
> The builder doesn't know whether Nix does or not, however, as it will have exited before the build directory is cleaned up, and it will not see any old build directory if (after a failed build) it is run again.
> The [`--keep-failed`](https://nix.dev/manual/nix/latest/command-ref/opt-common.html#opt-keep-failed) option can be specified to keep the build directory in the case of a failing build.

## Related cairns

- [[nix-reference]]
