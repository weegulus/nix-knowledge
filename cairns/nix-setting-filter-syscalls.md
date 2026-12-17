+++
name = "nix-setting-filter-syscalls"
description = "nix.conf setting filter-syscalls -- Whether to prevent certain dangerous system calls, such as creation of setuid/setgid files or adding ACLs or extended attributes."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-filter-syscalls"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: filter-syscalls

`filter-syscalls = ...` in nix.conf, `--filter-syscalls` / `--option filter-syscalls ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `true` |  |
| nix 2.36.0 | yes | `true` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `true` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `true` |  |
| nixdram 2.36.0-4 | yes | `true` |  |
| nixsuper 2.35.0pre-b327961 | yes | `true` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Whether to prevent certain dangerous system calls, such as
creation of setuid/setgid files or adding ACLs or extended
attributes. Only disable this if you're aware of the
security implications.
