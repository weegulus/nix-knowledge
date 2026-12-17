---
source: cairns/nix-man-command-ref-nix-store-query-queries.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-store-query-queries

> nix 2.35.6+jobserver (live) manual, command-ref/nix-store/query.md: Queries -- - `--outputs` Prints out the [output paths] of the store derivations *paths*.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/query.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/query.html

# Queries

- `--outputs`

  Prints out the [output paths] of the store
  derivations *paths*. These are the paths that will be produced when
  the derivation is built.

  [output paths]: https://nix.dev/manual/nix/latest/glossary.html#gloss-output-path

- `--references`

  Prints the set of [references] of the store paths
  *paths*, that is, their immediate dependencies. (For *all*
  dependencies, use `--requisites`.)

  [references]: https://nix.dev/manual/nix/latest/glossary.html#gloss-reference

- `--requisites` / `-R`

  Prints out the set of [*requisites*][requisite] (better known as the [closure]) of the store path *paths*.

  [requisite]: https://nix.dev/manual/nix/latest/glossary.html#gloss-requisite
  [closure]: https://nix.dev/manual/nix/latest/glossary.html#gloss-closure

  This query has one option:

    - `--include-outputs`
      Also include the existing output paths of [store derivation]s,
      and their closures.

  This query can be used to implement various kinds of deployment. A
  *source deployment* is obtained by distributing the closure of a
  store derivation. A *binary deployment* is obtained by distributing
  the closure of an output path. A *cache deployment* (combined
  source/binary deployment, including binaries of build-time-only
  dependencies) is obtained by distributing the closure of a store
  derivation and specifying the option `--include-outputs`.

- `--referrers`

  Prints the set of [*referrers*][referrer] of the store paths *paths*, that is,
  the store paths currently existing in the Nix store that refer to
  one of *paths*. Note that contrary to the references, the set of
  referrers is not constant; it can change as store paths are added or
  removed.

  [referrer]: https://nix.dev/manual/nix/latest/glossary.html#gloss-referrer

- `--referrers-closure`

  Prints the closure of the set of store paths *paths* under the
  [referrers relation][referrer]; that is, all store paths that directly or
  indirectly refer to one of *paths*. These are all the path currently
  in the Nix store that are dependent on *paths*.

  [referrer]: https://nix.dev/manual/nix/latest/glossary.html#gloss-referrer

- `--deriver` / `-d`

  Prints the [deriver] that was used to build the store paths *paths*. If
  the path has no deriver (e.g., if it is a source file), or if the
  deriver is not known (e.g., in the case of a binary-only
  deployment), the string `unknown-deriver` is printed.
  The returned deriver is not guaranteed to exist in the local store, for
  example when *paths* were substituted from a binary cache.
  Use `--valid-derivers` instead to obtain valid paths only.

  [deriver]: https://nix.dev/manual/nix/latest/glossary.html#gloss-deriver

- `--valid-derivers`

  Prints a set of derivation files (`.drv`) which are supposed produce
  said paths when realized. Might print nothing, for example for source paths
  or paths substituted from a binary cache.

- `--graph`

  Prints the references graph of the store paths *paths* in the format
  of the `dot` tool of AT\&T's [Graphviz
  package](http://www.graphviz.org/). This can be used to visualise
  dependency graphs. To obtain a build-time dependency graph, apply
  this to a store derivation. To obtain a runtime dependency graph,
  apply it to an output path.

- `--tree`

  Prints the references graph of the store paths *paths* as a nested
  ASCII tree. References are ordered by descending closure size; this
  tends to flatten the tree, making it more readable. The query only
  recurses into a store path when it is first encountered; this
  prevents a blowup of the tree representation of the graph.

- `--graphml`

  Prints the references graph of the store paths *paths* in the
  [GraphML](http://graphml.graphdrawing.org/) file format. This can be
  used to visualise dependency graphs. To obtain a build-time
  dependency graph, apply this to a [store derivation]. To obtain a
  runtime dependency graph, apply it to an output path.

- `--binding` *name* / `-b` *name*

  Prints the value of the attribute *name* (i.e., environment
  variable) of the [store derivation]s *paths*. It is an error for a
  derivation to not have the specified attribute.

- `--hash`

  Prints the SHA-256 hash of the contents of the store paths *paths*
  (that is, the hash of the output of `nix-store --dump` on the given
  paths). Since the hash is stored in the Nix database, this is a fast
  operation.

- `--size`

  Prints the size in bytes of the contents of the store paths *paths*
  — to be precise, the size of the output of `nix-store --dump` on
  the given paths. Note that the actual disk space required by the
  store paths may be higher, especially on filesystems with large
  cluster sizes.

- `--roots`

  Prints the garbage collector roots that point, directly or
  indirectly, at the store paths *paths*.

{{#include ./opt-common.md}}

{{#include ../opt-common.md}}

{{#include ../env-common.md}}

## Related cairns

- [[nix-reference]]
