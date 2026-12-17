+++
name = "nix-man-command-ref-nix-store-serve-description"
description = "nix 2.35.6+jobserver (live) manual, command-ref/nix-store/serve.md: Description -- The operation `--serve` provides access to the Nix store over stdin and stdout, and is intended to be used as a means of providing Nix store access to a rest..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/serve.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/serve.html

# Description

The operation `--serve` provides access to the Nix store over stdin and
stdout, and is intended to be used as a means of providing Nix store
access to a restricted ssh user.

The following flags are available:

- `--write`

  Allow the connected client to request the realization of
  derivations. In effect, this can be used to make the host act as a
  remote builder.

{{#include ./opt-common.md}}

{{#include ../opt-common.md}}

{{#include ../env-common.md}}
