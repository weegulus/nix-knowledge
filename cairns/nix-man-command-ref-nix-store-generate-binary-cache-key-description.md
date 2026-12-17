+++
name = "nix-man-command-ref-nix-store-generate-binary-cache-key-description"
description = "nix 2.35.6+jobserver (live) manual, command-ref/nix-store/generate-binary-cache-key.md: Description -- This command generates an Ed25519 key pair that can be used to create a signed binary cache."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/generate-binary-cache-key.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/generate-binary-cache-key.html

## Description

This command generates an [Ed25519 key pair](http://ed25519.cr.yp.to/)
that can be used to create a signed binary cache. It takes three
mandatory parameters:

1.  A key name, such as `cache.example.org-1`, that is used to look up
    keys on the client when it verifies signatures. It can be anything,
    but it’s suggested to use the host name of your cache (e.g.
    `cache.example.org`) with a suffix denoting the number of the key
    (to be incremented every time you need to revoke a key).

2.  The file name where the secret key is to be stored.

3.  The file name where the public key is to be stored.

{{#include ./opt-common.md}}

{{#include ../opt-common.md}}

{{#include ../env-common.md}}
