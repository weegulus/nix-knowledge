+++
name = "nix-cli-nar-ls"
description = "nix nar ls -- show information about a path inside a NAR file"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-nar-ls"]
related = ["nix-reference", "nix-cli-nar"]
status = "active"
verified = "2026-12-08"
+++

# nix nar ls

`nix nar ls nar path`

show information about a path inside a NAR file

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

- `nix ls-nar` (Deprecated, nix 2.35.6+jobserver (live))
- `nix ls-nar` (Deprecated, nix 2.36.0)
- `nix ls-nar` (Deprecated, determinate 3.24.5-main.59ec5e4)
- `nix ls-nar` (alias, lix 2.95.4)
- `nix ls-nar` (alias, lix 2.96.0)
- `nix ls-nar` (Deprecated, manix 2.37.0pre-5cc4538)
- `nix ls-nar` (Deprecated, nixsuper 2.35.0pre-b327961)

## flags

- `--directory` / `-d` : Show directories rather than their contents.
- `--json` : Produce output in JSON format, suitable for consumption by another program.
- `--long` / `-l` : Show detailed file information.
- `--no-pretty` : Print compact JSON output on a single line, even when the output is a terminal. Some commands may print multiple JSON objects on separate lines. See `--pretty`. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--pretty` : Print multi-line, indented JSON output for readability. Default: indent if output is to a terminal. This option is only effective when `--json` is also specified. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--recursive` / `-R` : List subdirectories recursively.

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* To list a specific file in a [NAR][Nix Archive]:

  ```console
  # nix nar ls --long ./hello.nar /bin/hello
  -r-xr-xr-x                38184 hello
  ```

* To recursively list the contents of a directory inside a NAR, in JSON
  format:

  ```console
  # nix nar ls --json --recursive ./hello.nar /bin
  {"type":"directory","entries":{"hello":{"type":"regular","size":38184,"executable":true,"narOffset":400}}}
  ```

# Description

This command shows information about a *path* inside [Nix Archive (NAR)][Nix Archive] file *nar*.

[Nix Archive]: https://nix.dev/manual/nix/latest/store/file-system-object/content-address.html#serial-nix-archive

## doc (determinate 3.24.5-main.59ec5e4)

# Examples

* To list a specific file in a [NAR][Nix Archive]:

  ```console
  # nix nar ls --long ./hello.nar /bin/hello
  -r-xr-xr-x                38184 hello
  ```

* To recursively list the contents of a directory inside a NAR, in JSON
  format:

  ```console
  # nix nar ls --json --recursive ./hello.nar /bin
  {"type":"directory","entries":{"hello":{"type":"regular","size":38184,"executable":true,"narOffset":400}}}
  ```

# Description

This command shows information about a *path* inside [Nix Archive (NAR)][Nix Archive] file *nar*.

[Nix Archive]: @docroot@/store/file-system-object/content-address.md#serial-nix-archive

## doc (lix 2.95.4, lix 2.96.0)

# Examples

* To list a specific file in a NAR:

  ```console
  # nix nar ls --long ./hello.nar /bin/hello
  -r-xr-xr-x                38184 hello
  ```

* To recursively list the contents of a directory inside a NAR, in JSON
  format:

  ```console
  # nix nar ls --json --recursive ./hello.nar /bin
  {"type":"directory","entries":{"hello":{"type":"regular","size":38184,"executable":true,"narOffset":400}}}
  ```

# Description

This command shows information about a *path* inside NAR file *nar*.
