---
source: cairns/nix-man-protocols-binary-cache-index.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-protocols-binary-cache-index

> nix 2.35.6+jobserver (live) manual, protocols/binary-cache/index.md: Binary Cache -- The binary cache format is an interface designed for exposing a store over HTTP.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/protocols/binary-cache/index.md`
url: https://nix.dev/manual/nix/latest/protocols/binary-cache/index.html

# Binary Cache

The binary cache format is an interface designed for exposing a store over HTTP.

A binary cache consists of:

- A [`nix-cache-info`](./nix-cache-info.md) file at the root with remote-side configuration.
- For each [store object](https://nix.dev/manual/nix/latest/store/store-object.html):
  - A [`.narinfo`](./narinfo.md) file containing the object's [metadata](https://nix.dev/manual/nix/latest/store/store-object.html#metadata) and a (usually relative) URL to the corresponding compressed NAR.
  - A possibly-compressed [Nix Archive](https://nix.dev/manual/nix/latest/store/file-system-object/content-address.html#serial-nix-archive) containing the store object's file system data.
- For every entry in the [build trace](https://nix.dev/manual/nix/latest/store/build-trace.html), a JSON file at `build-trace-v2/<drvBaseName>/<outputName>.doi`:
  - the path encodes the [key](https://nix.dev/manual/nix/latest/protocols/json/build-trace-entry.html#key)
  - the contents are the [value](https://nix.dev/manual/nix/latest/protocols/json/build-trace-entry.html#value).

The following [store types](https://nix.dev/manual/nix/latest/store/types/index.html) use the binary cache format:

- [HTTP Binary Cache Store](https://nix.dev/manual/nix/latest/store/types/http-binary-cache-store.html) — served over HTTP(S)
- [Local Binary Cache Store](https://nix.dev/manual/nix/latest/store/types/local-binary-cache-store.html) — stored on the file system
- [S3 Binary Cache Store](https://nix.dev/manual/nix/latest/store/types/s3-binary-cache-store.html) — stored in an AWS S3 bucket

## Related cairns

- [[nix-reference]]
