---
source: cairns/nix-man-development-documentation-building-the-manual.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-documentation-building-the-manual

> nix 2.35.6+jobserver (live) manual, development/documentation.md: Building the manual -- Build the manual from scratch:

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/documentation.md`
url: https://nix.dev/manual/nix/latest/development/documentation.html

## Building the manual

Build the manual from scratch:

```console
nix-build -E '(import ./.).packages.${builtins.currentSystem}.nix.doc'
```

or

```console
nix build .#nix-manual
```

and open `./result/share/doc/nix/manual/index.html`.


To build the manual incrementally, [enter the development shell](./building.md) and configure with `doc-gen` enabled:

**If using interactive `nix develop`:**

```console
$ nix develop
$ mesonFlags="$mesonFlags -Ddoc-gen=true" mesonConfigurePhase
```

**If using direnv:**

```console
$ direnv allow
$ bash -c 'source $stdenv/setup && mesonFlags="$mesonFlags -Ddoc-gen=true" mesonConfigurePhase'
```

Then build the manual:

```console
$ cd build
$ meson compile manual
```

The HTML manual will be generated at `build/src/nix-manual/manual/index.html`.

## Related cairns

- [[nix-reference]]
