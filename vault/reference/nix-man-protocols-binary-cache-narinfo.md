---
source: cairns/nix-man-protocols-binary-cache-narinfo.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-protocols-binary-cache-narinfo

> nix 2.35.6+jobserver (live) manual, protocols/binary-cache/narinfo.md: `.narinfo` Format -- A `.narinfo` file contains the metadata of a store object in the binary cache format.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/protocols/binary-cache/narinfo.md`
url: https://nix.dev/manual/nix/latest/protocols/binary-cache/narinfo.html

# `.narinfo` Format

A `.narinfo` file contains the [metadata of a store object](https://nix.dev/manual/nix/latest/store/store-object.html#metadata) in the [binary cache](https://nix.dev/manual/nix/latest/protocols/binary-cache/index.html) format.
It is a simple line-oriented format where each line is a `Key: Value` pair.
Some keys (e.g. `Sig`) may appear multiple times.

The file is named `<hash>.narinfo`, where `<hash>` is the [hash part](https://nix.dev/manual/nix/latest/store/store-path.html#digest) of the store object's [store path](https://nix.dev/manual/nix/latest/store/store-path.html).

The fields correspond to those documented in the [store object info](https://nix.dev/manual/nix/latest/protocols/json/store-object-info.html) JSON format:

| `.narinfo` field | JSON field | Differences |
|---|---|---|
| `StorePath` | [`path`](https://nix.dev/manual/nix/latest/protocols/json/store-object-info.html#oneOf_i2_path) | Full [store path](https://nix.dev/manual/nix/latest/store/store-path.html) rather than [store path base name](https://nix.dev/manual/nix/latest/store/store-path.html#base-name) |
| `URL` | [`url`](https://nix.dev/manual/nix/latest/protocols/json/store-object-info.html#oneOf_i2_url) | |
| `Compression` | [`compression`](https://nix.dev/manual/nix/latest/protocols/json/store-object-info.html#oneOf_i2_compression) | Defaults to `bzip2` if omitted |
| `FileHash` | [`downloadHash`](https://nix.dev/manual/nix/latest/protocols/json/store-object-info.html#oneOf_i2_downloadHash) | String-encoded hash rather than structured |
| `FileSize` | [`downloadSize`](https://nix.dev/manual/nix/latest/protocols/json/store-object-info.html#oneOf_i2_downloadSize) | |
| `NarHash` | [`narHash`](https://nix.dev/manual/nix/latest/protocols/json/store-object-info.html#oneOf_i2_narHash) | String-encoded hash rather than structured |
| `NarSize` | [`narSize`](https://nix.dev/manual/nix/latest/protocols/json/store-object-info.html#oneOf_i2_narSize) | |
| `References` | [`references`](https://nix.dev/manual/nix/latest/protocols/json/store-object-info.html#oneOf_i2_references) | Space-separated [store path base names](https://nix.dev/manual/nix/latest/store/store-path.html#base-name) rather than a JSON array |
| `Deriver` | [`deriver`](https://nix.dev/manual/nix/latest/protocols/json/store-object-info.html#oneOf_i2_deriver) | [Store path base name](https://nix.dev/manual/nix/latest/store/store-path.html#base-name); `unknown-deriver` instead of `null` |
| `Sig` | [`signatures`](https://nix.dev/manual/nix/latest/protocols/json/store-object-info.html#oneOf_i2_signatures) | May appear multiple times rather than using an array |
| `CA` | [`ca`](https://nix.dev/manual/nix/latest/protocols/json/store-object-info.html#oneOf_i2_ca) | String-encoded [content address](https://nix.dev/manual/nix/latest/store/store-object/content-address.html) rather than structured |

## Related cairns

- [[nix-reference]]
