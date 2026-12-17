+++
name = "nix-cli-store-cat"
description = "nix store cat -- print the contents of a file in the Nix store on stdout"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-store-cat"]
related = ["nix-reference", "nix-cli-store"]
status = "active"
verified = "2026-12-08"
+++

# nix store cat

`nix store cat path`

print the contents of a file in the Nix store on stdout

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

- `nix cat-store` (Deprecated, nix 2.35.6+jobserver (live))
- `nix cat-store` (Deprecated, nix 2.36.0)
- `nix cat-store` (Deprecated, determinate 3.24.5-main.59ec5e4)
- `nix cat-store` (alias, lix 2.95.4)
- `nix cat-store` (alias, lix 2.96.0)
- `nix cat-store` (Deprecated, manix 2.37.0pre-5cc4538)
- `nix cat-store` (Deprecated, nixsuper 2.35.0pre-b327961)

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* Show the contents of a file in a binary cache:

  ```console
  # nix store cat --store https://cache.nixos.org/ \
      /nix/store/qbhyj3blxpw2i6pb7c6grc9185nbnpvy-hello-2.10/bin/hello | hexdump -C | head -n1
  00000000  7f 45 4c 46 02 01 01 00  00 00 00 00 00 00 00 00  |.ELF............|
  ```

# Description

This command prints on standard output the contents of the regular
file *path* in a Nix store. *path* can be a top-level store path or
any file inside a store path.

## doc (lix 2.95.4, lix 2.96.0)

# Examples

* Show the contents of a file in a binary cache:

  ```console
  # nix store cat --store https://cache.nixos.org/ \
      /nix/store/0i2jd68mp5g6h2sa5k9c85rb80sn8hi9-hello-2.10/bin/hello | hexdump -C | head -n1
  00000000  7f 45 4c 46 02 01 01 00  00 00 00 00 00 00 00 00  |.ELF............|
  ```

# Description

This command prints on standard output the contents of the regular
file *path* in a Nix store. *path* can be a top-level store path or
any file inside a store path.
