---
source: cairns/nix-man-language-index.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-index

> nix 2.35.6+jobserver (live) manual, language/index.md: Nix Language -- The Nix language is designed for conveniently creating and composing derivations – precise descriptions of how contents of existing files are used to derive...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/index.md`
url: https://nix.dev/manual/nix/latest/language/index.html

# Nix Language

The Nix language is designed for conveniently creating and composing [derivations](https://nix.dev/manual/nix/latest/glossary.html#gloss-derivation) – precise descriptions of how contents of existing files are used to derive new files.

> **Tip**
>
> These pages are written as a reference.
> If you are learning Nix, nix.dev has a good [introduction to the Nix language](https://nix.dev/tutorials/nix-language).

The language is:

- *domain-specific*

  The Nix language is purpose-built for working with text files.
  Its most characteristic features are:

  - [File system path primitives](https://nix.dev/manual/nix/latest/language/types.html#type-path), for accessing source files
  - [Indented strings](https://nix.dev/manual/nix/latest/language/string-literals.html) and [string interpolation](https://nix.dev/manual/nix/latest/language/string-interpolation.html), for creating file contents
  - [Strings with contexts](https://nix.dev/manual/nix/latest/language/string-context.html), for transparently linking files

  It comes with [built-in functions](https://nix.dev/manual/nix/latest/language/builtins.html) to integrate with the [Nix store](https://nix.dev/manual/nix/latest/store/index.html), which manages files and enables [realising](https://nix.dev/manual/nix/latest/glossary.html#gloss-realise) derivations declared in the Nix language.

- *declarative*

  There is no notion of executing sequential steps.
  Dependencies between operations are established only through data.

- *pure*

  Values cannot change during computation.
  Functions always produce the same output if their input does not change.

- *functional*

  Functions are like any other value.
  Functions can be assigned to names, taken as arguments, or returned by functions.

- *lazy*

  Values are only computed when they are needed.

- *dynamically typed*

  Type errors are only detected when expressions are evaluated.

## Related cairns

- [[nix-reference]]
