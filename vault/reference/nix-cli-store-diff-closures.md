---
source: cairns/nix-cli-store-diff-closures.md
tags: [nix-ref-generated, nix-ref-cli, nix-store-diff-closures]
type: reference
status: active
verified: 2026-12-08
---

> nix store diff-closures -- show what packages and versions were added and removed between two closures

# nix store diff-closures

`nix store diff-closures before after`

show what packages and versions were added and removed between two closures

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes, needs `nix-command` |
| nix 2.36.0 | yes, needs `nix-command` |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes, needs `nix-command` |
| lix 2.96.0 | yes, needs `nix-command` |
| manix 2.37.0pre-5cc4538 | yes, needs `nix-command` |
| nixdram 2.36.0-4 | yes, needs `nix-command` |
| nixsuper 2.35.0pre-b327961 | yes, needs `nix-command` |

## aliases

- `nix diff-closures` (Deprecated, nix 2.35.6+jobserver (live))
- `nix diff-closures` (Deprecated, nix 2.36.0)
- `nix diff-closures` (Deprecated, determinate 3.24.5-main.59ec5e4)
- `nix diff-closures` (alias, lix 2.95.4)
- `nix diff-closures` (alias, lix 2.96.0)
- `nix diff-closures` (Deprecated, manix 2.37.0pre-5cc4538)
- `nix diff-closures` (Deprecated, nixsuper 2.35.0pre-b327961)

## flags

- `--default-flake-schemas` *flake-ref*: The URL of the flake providing default flake schema definitions. [only: determinate 3.24.5-main.59ec5e4]
- `--json` : Produce output in JSON format, suitable for consumption by another program. [only: lix 2.95.4, lix 2.96.0]

## shared flag groups

- Common evaluation options (`nix-cli-flags-common-evaluation-options`): `--arg`, `--arg-from-file`, `--arg-from-stdin`, `--argstr`, `--debugger`, `--eval-store`, `--impure`, `--include`, `--override-flake`
- Common flake-related options (`nix-cli-flags-common-flake-related-options`): `--commit-lock-file`, `--inputs-from`, `--no-registries`, `--no-update-lock-file`, `--no-write-lock-file`, `--output-lock-file`, `--override-input`, `--recreate-lock-file`, `--reference-lock-file`, `--update-input`
- Miscellaneous global options (`nix-cli-flags-miscellaneous-global-options`): `--repair`
- Options that change the interpretation of [installables](@docroot@/command-ref/new-cli/nix.md#installables) (`nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2`): `--apply-to-installable`, `--call-package`, `--derivation`, `--expr`, `--file`, `--override`, `--override-attrs`, `--override-from`, `--override-pkg`, `--with`

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* Show what got added and removed between two versions of the NixOS
  system profile:

  ```console
  # nix store diff-closures /nix/var/nix/profiles/system-655-link /nix/var/nix/profiles/system-658-link
  acpi-call: 2020-04-07-5.8.16 → 2020-04-07-5.8.18
  baloo-widgets: 20.08.1 → 20.08.2
  bluez-qt: +12.6 KiB
  dolphin: 20.08.1 → 20.08.2, +13.9 KiB
  kdeconnect: 20.08.2 → ∅, -6597.8 KiB
  kdeconnect-kde: ∅ → 20.08.2, +6599.7 KiB
  …
  ```

# Description

This command shows the differences between the two closures *before*
and *after* with respect to the addition, removal, or version change
of packages, as well as changes in store path sizes.

For each package name in the two closures (where a package name is
defined as the name component of a store path excluding the version),
if there is a change in the set of versions of the package, or a
change in the size of the store paths of more than 8 KiB, it prints a
line like this:

```console
dolphin: 20.08.1 → 20.08.2, +13.9 KiB
```

No size change is shown if it's below the threshold. If the package
does not exist in either the *before* or *after* closures, it is
represented using `∅` (empty set) on the appropriate side of the
arrow. If a package has an empty version string, the version is
rendered as `ε` (epsilon).

There may be multiple versions of a package in each closure. In that
case, only the changed versions are shown. Thus,

```console
libfoo: 1.2, 1.3 → 1.4
```

leaves open the possibility that there are other versions (e.g. `1.1`)
that exist in both closures.

## doc (determinate 3.24.5-main.59ec5e4)

# Examples

* Show what got added and removed between two versions of the NixOS
  system profile:

  ```console
  # nix store diff-closures /nix/var/nix/profiles/system-655-link /nix/var/nix/profiles/system-658-link
  acpi-call: 2020-04-07-5.8.16 → 2020-04-07-5.8.18
  baloo-widgets: 20.08.1 → 20.08.2
  bluez-qt: +12.6 KiB
  dolphin: 20.08.1 → 20.08.2, +13.9 KiB
  kdeconnect: 20.08.2 removed, -6597.8 KiB
  kdeconnect-kde: 20.08.2 added, +6599.7 KiB
  …
  ```

# Description

This command shows the differences between the two closures *before*
and *after* with respect to the addition, removal, or version change
of packages, as well as changes in store path sizes.

For each package name in the two closures (where a package name is
defined as the name component of a store path excluding the version),
if there is a change in the set of versions of the package, or a
change in the size of the store paths of more than 8 KiB, it prints a
line like this:

```console
dolphin: 20.08.1 → 20.08.2, +13.9 KiB
```

No size change is shown if it's below the threshold. If the package
does not exist in either the *before* or *after* closures, it is
represented using `added` or `removed`.
If a package has an empty version string, the version is
rendered as `(no version)`.

There may be multiple versions of a package in each closure. In that
case, only the changed versions are shown. Thus,

```console
libfoo: 1.2, 1.3 → 1.4
```

leaves open the possibility that there are other versions (e.g. `1.1`)
that exist in both closures.

## doc (lix 2.95.4, lix 2.96.0)

**Note:** this command's interface is based heavily around [*installables*](./nix.md#installables), which you may want to read about first (`nix --help`).

# Examples

* Show what got added and removed between two versions of the NixOS
  system profile:

  ```console
  # nix store diff-closures /nix/var/nix/profiles/system-655-link /nix/var/nix/profiles/system-658-link
  acpi-call: 2020-04-07-5.8.16 → 2020-04-07-5.8.18
  baloo-widgets: 20.08.1 → 20.08.2
  bluez-qt: +12.6 KiB
  dolphin: 20.08.1 → 20.08.2, +13.9 KiB
  kdeconnect: 20.08.2 → ∅, -6597.8 KiB
  kdeconnect-kde: ∅ → 20.08.2, +6599.7 KiB
  …
  ```

# Description

This command shows the differences between the two closures *before*
and *after* with respect to the addition, removal, or version change
of packages, as well as changes in store path sizes.

For each package name in the two closures (where a package name is
defined as the name component of a store path excluding the version),
it returns information about the change in the set of versions of the
package, and the change in the size of the store paths.

If the package does not exist in either the *before* or *after*
closures, it is represented using `∅` (empty set) on the appropriate
side of the arrow. If a package has an empty version string, the
version is rendered as `ε` (epsilon).

There may be multiple versions of a package in each closure. In that
case, only the changed versions are shown. Thus,

```console
1.2, 1.3 → 1.4
```

leaves open the possibility that there are other versions (e.g. `1.1`)
that exist in both closures.

## Regular output

The regular output prints lines like this:

```console
dolphin: 20.08.1 → 20.08.2, +13.9 KiB
```

No size change is shown if it's below the 8 KiB threshold.

## JSON output

With `--json`, the output is in a JSON representation suitable for automatic
processing by other tools. The resulting object will contain a `schema` key
specifying the version of the output structure, and a `packages` key listing
the diff information for each package in both closures.

The printed result looks like this:

```json
{
  "packages": {
    "zlib": {
      "sizeDelta": 118856,
      "versionsAfter": [
        "1.3.1"
      ],
      "versionsBefore": [
        "1.3"
      ]
    }
    // ...
  },
  "schema": "lix-closure-diff-v1"
}
```

## Related cairns

- [[nix-reference]]
- [[nix-cli-flags-common-evaluation-options]]
- [[nix-cli-flags-common-flake-related-options]]
- [[nix-cli-flags-miscellaneous-global-options]]
- [[nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2]]
- [[nix-cli-store]]
