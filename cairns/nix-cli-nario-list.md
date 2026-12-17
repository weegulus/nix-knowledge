+++
name = "nix-cli-nario-list"
description = "nix nario list -- list the contents of a nario file"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-nario-list"]
related = ["nix-reference", "nix-cli-nario"]
status = "active"
verified = "2026-12-08"
+++

# nix nario list

`nix nario list `

list the contents of a nario file

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | no |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | no |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | no |

## flags

- `--json` : Produce output in JSON format, suitable for consumption by another program.
- `--long` / `-l` : Show detailed file information.
- `--no-pretty` : Print compact JSON output on a single line, even when the output is a terminal. Some commands may print multiple JSON objects on separate lines. See `--pretty`.
- `--pretty` : Print multi-line, indented JSON output for readability. Default: indent if output is to a terminal. This option is only effective when `--json` is also specified.
- `--recursive` / `-R` : List the contents of NARs inside the nario.

## doc (determinate 3.24.5-main.59ec5e4)

# Examples

* List the contents of a nario file:

  ```console
  # nix nario list < dump.nario
  /nix/store/f671jqvjcz37fsprzqn5jjsmyjj69p9b-xgcc-14.2.1.20250322-libgcc: 201856 bytes
  /nix/store/n7iwblclbrz20xinvy4cxrvippdhvqll-libunistring-1.3: 2070240 bytes
  …
  ```

* Use `--json` to get detailed information in JSON format:

  ```console
  # nix nario list --json < dump.nario
  {
    "paths": {
      "/nix/store/m1r53pnn…-hello-2.12.1": {
        "ca": null,
        "deriver": "/nix/store/qa8is0vm…-hello-2.12.1.drv",
        "narHash": "sha256-KSCYs4J7tFa+oX7W5M4D7ZYNvrWtdcWTdTL5fQk+za8=",
        "narSize": 234672,
        "references": [
          "/nix/store/g8zyryr9…-glibc-2.40-66",
          "/nix/store/m1r53pnn…-hello-2.12.1"
        ],
        "registrationTime": 1756900709,
        "signatures": [ "cache.nixos.org-1:QbG7A…" ],
        "ultimate": false
      },
      …
    },
    "version": 1
  }
  ```

# Description

This command lists the contents of a nario file read from standard input.
