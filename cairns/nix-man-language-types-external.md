+++
name = "nix-man-language-types-external"
description = "nix 2.35.6+jobserver (live) manual, language/types.md: External -- An _external_ value is an opaque value created by a Nix plugin."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/types.md`
url: https://nix.dev/manual/nix/latest/language/types.html#type-external

## External {#type-external}

An _external_ value is an opaque value created by a Nix [plugin](../command-ref/conf-file.md#conf-plugin-files).
Such a value can be substituted in Nix expressions but only created and used by plugin code.
