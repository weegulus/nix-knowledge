+++
name = "nix-cli-store-ls"
description = "nix store ls -- show information about a path in the Nix store"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-store-ls"]
related = ["nix-reference", "nix-cli-store"]
status = "active"
verified = "2026-12-08"
+++

# nix store ls

`nix store ls path`

show information about a path in the Nix store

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

- `nix ls-store` (Deprecated, nix 2.35.6+jobserver (live))
- `nix ls-store` (Deprecated, nix 2.36.0)
- `nix ls-store` (Deprecated, determinate 3.24.5-main.59ec5e4)
- `nix ls-store` (alias, lix 2.95.4)
- `nix ls-store` (alias, lix 2.96.0)
- `nix ls-store` (Deprecated, manix 2.37.0pre-5cc4538)
- `nix ls-store` (Deprecated, nixsuper 2.35.0pre-b327961)

## flags

- `--directory` / `-d` : Show directories rather than their contents.
- `--json` : Produce output in JSON format, suitable for consumption by another program.
- `--long` / `-l` : Show detailed file information.
- `--no-pretty` : Print compact JSON output on a single line, even when the output is a terminal. Some commands may print multiple JSON objects on separate lines. See `--pretty`. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--pretty` : Print multi-line, indented JSON output for readability. Default: indent if output is to a terminal. This option is only effective when `--json` is also specified. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--recursive` / `-R` : List subdirectories recursively.

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* To list the contents of a store path in a binary cache:

  ```console
  # nix store ls --store https://cache.nixos.org/ --long --recursive /nix/store/qbhyj3blxpw2i6pb7c6grc9185nbnpvy-hello-2.10
  dr-xr-xr-x                    0 ./bin
  -r-xr-xr-x                38184 ./bin/hello
  dr-xr-xr-x                    0 ./share
  …
  ```

* To show information about a specific file in a binary cache:

  ```console
  # nix store ls --store https://cache.nixos.org/ --long /nix/store/qbhyj3blxpw2i6pb7c6grc9185nbnpvy-hello-2.10/bin/hello
  -r-xr-xr-x                38184 hello
  ```

# Description

This command shows information about *path* in a Nix store. *path* can
be a top-level store path or any file inside a store path.

## doc (lix 2.95.4, lix 2.96.0)

# Examples

* To list the contents of a store path in a binary cache:

  ```console
  # nix store ls --store https://cache.nixos.org/ --long --recursive /nix/store/0i2jd68mp5g6h2sa5k9c85rb80sn8hi9-hello-2.10
  dr-xr-xr-x                    0 ./bin
  -r-xr-xr-x                38184 ./bin/hello
  dr-xr-xr-x                    0 ./share
  …
  ```

* To show information about a specific file in a binary cache:

  ```console
  # nix store ls --store https://cache.nixos.org/ --long /nix/store/0i2jd68mp5g6h2sa5k9c85rb80sn8hi9-hello-2.10/bin/hello
  -r-xr-xr-x                38184 hello
  ```

# Description

This command shows information about *path* in a Nix store. *path* can
be a top-level store path or any file inside a store path.
