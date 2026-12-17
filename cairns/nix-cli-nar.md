+++
name = "nix-cli-nar"
description = "nix nar -- create or inspect NAR files"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-nar"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix nar

`nix nar [subcommand]`

create or inspect NAR files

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Description

`nix nar` provides several subcommands for creating and inspecting
[*Nix Archives* (NARs)][Nix Archive].

# File format

For the definition of the Nix Archive file format, see
[within the protocols chapter](https://nix.dev/manual/nix/latest/protocols/nix-archive/index.html)
of the manual.

[Nix Archive]: https://nix.dev/manual/nix/latest/store/file-system-object/content-address.html#serial-nix-archive

## doc (determinate 3.24.5-main.59ec5e4)

# Description

`nix nar` provides several subcommands for creating and inspecting
[*Nix Archives* (NARs)][Nix Archive].

# File format

For the definition of the Nix Archive file format, see
[within the protocols chapter](@docroot@/protocols/nix-archive/index.md)
of the manual.

[Nix Archive]: @docroot@/store/file-system-object/content-address.md#serial-nix-archive

## doc (lix 2.95.4, lix 2.96.0)

# Description

`nix nar` provides several subcommands for creating and inspecting
*Nix Archives* (NARs).

# File format

For the definition of the NAR file format, see Figure 5.2 in
https://edolstra.github.io/pubs/phd-thesis.pdf.
