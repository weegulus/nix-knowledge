+++
name = "nix-cli-version"
description = "nix version -- show the Nix version"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-version"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix version

`nix version `

show the Nix version

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | yes, needs `nix-command` |
| determinate 3.24.5-main.59ec5e4 | no |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | yes, needs `nix-command` |
| nixdram 2.36.0-4 | yes, needs `nix-command` |
| nixsuper 2.35.0pre-b327961 | no |

## flags

- `--json` : Produce output in JSON format, suitable for consumption by another program.
- `--no-pretty` : Print compact JSON output on a single line, even when the output is a terminal. Some commands may print multiple JSON objects on separate lines. See `--pretty`.
- `--pretty` : Print multi-line, indented JSON output for readability. Default: indent if output is to a terminal. This option is only effective when `--json` is also specified.

## doc (nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4)

# Examples

* Show the Nix version:

  ```console
  # nix version
  nix (Nix) X.Y.Z
  ```

* Show the version together with the versions of the libraries Nix
  links against, as machine-readable JSON:

  ```console
  # nix version --json
  {
    "version": "X.Y.Z",
    "libraries": {
      "libcurl": "P.Q.R",
      "libgit2": "A.B.C"
    }
  }
  ```

# Description

Print the version of Nix.

Without any flags, this is like the [`nix --version`](https://nix.dev/manual/nix/latest/command-ref/opt-common.html#opt-version)
option.

This subcommand additionally reports the versions of the libraries Nix links against (see `--json` below).

With `--json`, the output is a JSON object with the following fields:

* `version`: The version of Nix, as also printed by
  [`nix --version`](https://nix.dev/manual/nix/latest/command-ref/opt-common.html#opt-version).

* `libraries`: An object mapping the names of Nix's direct third-party
  dependencies to their versions. Which entries appear here depends on
  how Nix was built, so consumers should not assume any particular key
  is present.

  For a library that exposes its version at runtime, this is the version
  of the loaded library, which *on some platforms* may differ from the
  version Nix was compiled against. For dependencies without such a
  query, it is the version Nix was compiled with.

  This list covers direct dependencies only; transitive dependencies are
  not included.
