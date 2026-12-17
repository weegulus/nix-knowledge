+++
name = "nix-man-command-ref-nix-store-restore-description"
description = "nix 2.35.6+jobserver (live) manual, command-ref/nix-store/restore.md: Description -- The operation `--restore` unpacks a [Nix Archive (NAR)][Nix Archive] to *path*, which must not already exist."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/restore.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/restore.html

## Description

The operation `--restore` unpacks a [Nix Archive (NAR)][Nix Archive] to *path*, which must
not already exist. The archive is read from standard input.

[Nix Archive]: https://nix.dev/manual/nix/latest/store/file-system-object/content-address.html#serial-nix-archive

{{#include ./opt-common.md}}

{{#include ../opt-common.md}}

{{#include ../env-common.md}}
