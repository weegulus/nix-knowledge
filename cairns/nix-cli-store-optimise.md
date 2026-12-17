+++
name = "nix-cli-store-optimise"
description = "nix store optimise -- replace identical files in the store by hard links"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-store-optimise"]
related = ["nix-reference", "nix-cli-store"]
status = "active"
verified = "2026-12-08"
+++

# nix store optimise

`nix store optimise `

replace identical files in the store by hard links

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

- `nix optimise-store` (Deprecated, nix 2.35.6+jobserver (live))
- `nix optimise-store` (Deprecated, nix 2.36.0)
- `nix store optimize` (LinguisticVariation, nix 2.36.0)
- `nix optimise-store` (Deprecated, determinate 3.24.5-main.59ec5e4)
- `nix optimise-store` (alias, lix 2.95.4)
- `nix optimise-store` (alias, lix 2.96.0)
- `nix optimise-store` (Deprecated, manix 2.37.0pre-5cc4538)
- `nix store optimize` (LinguisticVariation, manix 2.37.0pre-5cc4538)
- `nix optimise-store` (Deprecated, nixsuper 2.35.0pre-b327961)

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* Optimise the Nix store:

  ```console
  nix store optimise
  ```

# Description

This command deduplicates the Nix store: it scans the store for
regular files with identical contents, and replaces them with hard
links to a single instance.

Note that you can also set `auto-optimise-store` to `true` in
`nix.conf` to perform this optimisation incrementally whenever a new
path is added to the Nix store. To make this efficient, Nix maintains
a content-addressed index of all the files in the Nix store in the
directory `/nix/store/.links/`.

## doc (lix 2.95.4, lix 2.96.0)

# Examples

* Optimise the Nix store:

  ```console
  nix store optimise
  ```

# Description

This command deduplicates the Nix store: it scans the store for
regular files with identical contents, and replaces them with hard
links to a single instance.

Note that you can also set `auto-optimise-store` to `true` in
`nix.conf` to perform this optimisation incrementally whenever a new
path is added to the Nix store. To make this efficient, Lix maintains
a content-addressed index of all the files in the Nix store in the
directory `/nix/store/.links/`.
