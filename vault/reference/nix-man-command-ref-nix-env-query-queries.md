---
source: cairns/nix-man-command-ref-nix-env-query-queries.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-env-query-queries

> nix 2.35.6+jobserver (live) manual, command-ref/nix-env/query.md: Queries -- The following flags specify what information to display about the selected derivations.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-env/query.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-env/query.html

# Queries

The following flags specify what information to display about the
selected derivations. Multiple flags may be specified, in which case the
information is shown in the order given here. Note that the name of the
derivation is shown unless `--no-name` is specified.

  - `--xml`

    Print the result in an XML representation suitable for automatic
    processing by other tools. The root element is called `items`, which
    contains a `item` element for each available or installed
    derivation. The fields discussed below are all stored in attributes
    of the `item` elements.

  - `--json`

    Print the result in a JSON representation suitable for automatic
    processing by other tools.

  - `--prebuilt-only` / `-b`

    Show only derivations for which a substitute is registered, i.e.,
    there is a pre-built binary available that can be downloaded in lieu
    of building the derivation. Thus, this shows all packages that
    probably can be installed quickly.

  - `--status` / `-s`

    Print the *status* of the derivation. The status consists of three
    characters. The first is `I` or `-`, indicating whether the
    derivation is currently installed in the current generation of the
    active profile. This is by definition the case for `--installed`,
    but not for `--available`. The second is `P` or `-`, indicating
    whether the derivation is present on the system. This indicates
    whether installation of an available derivation will require the
    derivation to be built. The third is `S` or `-`, indicating whether
    a substitute is available for the derivation.

  - `--attr-path` / `-P`

    Print the *attribute path* of the derivation, which can be used to
    unambiguously select it using the `--attr` option available in
    commands that install derivations like `nix-env --install`. This
    option only works together with `--available`

  - `--no-name`

    Suppress printing of the `name` attribute of each derivation.

  - `--compare-versions` / `-c`

    Compare installed versions to available versions, or vice versa (if
    `--available` is given). This is useful for quickly seeing whether
    upgrades for installed packages are available in a Nix expression. A
    column is added with the following meaning:

      - `<` *version*

        A newer version of the package is available or installed.

      - `=` *version*

        At most the same version of the package is available or
        installed.

      - `>` *version*

        Only older versions of the package are available or installed.

      - `- ?`

        No version of the package is available or installed.

  - `--system`

    Print the `system` attribute of the derivation.

  - `--drv-path`

    Print the [store path] to the [store derivation].

    [store path]: https://nix.dev/manual/nix/latest/glossary.html#gloss-store-path
    [store derivation]: https://nix.dev/manual/nix/latest/glossary.html#gloss-derivation

  - `--out-path`

    Print the output path of the derivation.

  - `--description`

    Print a short (one-line) description of the derivation, if
    available. The description is taken from the `meta.description`
    attribute of the derivation.

  - `--meta`

    Print all of the meta-attributes of the derivation. This option is
    only available with `--xml` or `--json`.

{{#include ./opt-common.md}}

{{#include ../opt-common.md}}

{{#include ./env-common.md}}

{{#include ../env-common.md}}

## Related cairns

- [[nix-reference]]
