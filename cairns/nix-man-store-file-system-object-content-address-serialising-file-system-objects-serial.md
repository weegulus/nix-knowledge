+++
name = "nix-man-store-file-system-object-content-address-serialising-file-system-objects-serial"
description = "nix 2.35.6+jobserver (live) manual, store/file-system-object/content-address.md: Serialising File System Objects { #serial } -- The simplest method is to serialise the entire file system object tree into a single binary string, and then hash that binary string, yielding the content ad..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/file-system-object/content-address.md`
url: https://nix.dev/manual/nix/latest/store/file-system-object/content-address.html

## Serialising File System Objects { #serial }

The simplest method is to serialise the entire file system object tree into a single binary string, and then hash that binary string, yielding the content address.
In this section we describe the currently-supported methods of serialising file system objects.
