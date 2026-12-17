---
source: cairns/nix-man-language-derivations-required.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-derivations-required

> nix 2.35.6+jobserver (live) manual, language/derivations.md: Required -- - [`name`] (String) A symbolic name for the derivation.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/derivations.md`
url: https://nix.dev/manual/nix/latest/language/derivations.html

### Required

- [`name`]{#attr-name} ([String](https://nix.dev/manual/nix/latest/language/types.html#type-string))

  A symbolic name for the derivation.
  See [derivation outputs](https://nix.dev/manual/nix/latest/store/derivation/outputs/index.html#outputs) for what this is affects.

  [store path]: https://nix.dev/manual/nix/latest/store/store-path.html

  > **Example**
  >
  > ```nix
  > derivation {
  >   name = "hello";
  >   # ...
  > }
  > ```
  >
  > The derivation's path will be `/nix/store/<hash>-hello.drv`.
  > The [output](#attr-outputs) paths will be of the form `/nix/store/<hash>-hello[-<output>]`

- [`system`]{#attr-system} ([String](https://nix.dev/manual/nix/latest/language/types.html#type-string))

  See [system](https://nix.dev/manual/nix/latest/store/derivation/index.html#system).

  > **Example**
  >
  > Declare a derivation to be built on a specific system type:
  >
  > ```nix
  > derivation {
  >   # ...
  >   system = "x86_64-linux";
  >   # ...
  > }
  > ```

  > **Example**
  >
  > Declare a derivation to be built on the system type that evaluates the expression:
  >
  > ```nix
  > derivation {
  >   # ...
  >   system = builtins.currentSystem;
  >   # ...
  > }
  > ```
  >
  > [`builtins.currentSystem`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-currentSystem) has the value of the [`system` configuration option], and defaults to the system type of the current Nix installation.

- [`builder`]{#attr-builder} ([Path](https://nix.dev/manual/nix/latest/language/types.html#type-path) | [String](https://nix.dev/manual/nix/latest/language/types.html#type-string))

  See [builder](https://nix.dev/manual/nix/latest/store/derivation/index.html#builder).

  > **Example**
  >
  > Use the file located at `/bin/bash` as the builder executable:
  >
  > ```nix
  > derivation {
  >   # ...
  >   builder = "/bin/bash";
  >   # ...
  > };
  > ```

  <!-- -->

  > **Example**
  >
  > Copy a local file to the Nix store for use as the builder executable:
  >
  > ```nix
  > derivation {
  >   # ...
  >   builder = ./builder.sh;
  >   # ...
  > };
  > ```

  <!-- -->

  > **Example**
  >
  > Use a file from another derivation as the builder executable:
  >
  > ```nix
  > let pkgs = import <nixpkgs> {}; in
  > derivation {
  >   # ...
  >   builder = "${pkgs.python}/bin/python";
  >   # ...
  > };
  > ```

## Related cairns

- [[nix-reference]]
