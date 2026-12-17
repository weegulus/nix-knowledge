+++
name = "nix-man-store-store-object-store-object-metadata"
description = "nix 2.35.6+jobserver (live) manual, store/store-object.md: Store Object Metadata -- Store implementations currently associate more information than described above with a store object."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/store-object.md`
url: https://nix.dev/manual/nix/latest/store/store-object.html#metadata

### Store Object Metadata {#metadata}

[Store implementations](https://nix.dev/manual/nix/latest/store/types/index.html) currently associate more information than described above with a store object.
Quite arguably some of this information doesn't belong here, because it conflates concerns.
For details see the [store object info](https://nix.dev/manual/nix/latest/protocols/json/store-object-info.html) JSON format or the [narinfo](https://nix.dev/manual/nix/latest/protocols/binary-cache/narinfo.html) format.
