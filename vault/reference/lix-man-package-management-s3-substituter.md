---
source: cairns/lix-man-package-management-s3-substituter.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-package-management-s3-substituter

> lix 2.96.0 manual, package-management/s3-substituter.md: Serving a Nix store via S3 -- Lix has built-in support for storing and fetching store paths from Amazon S3 and S3-compatible services.

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/package-management/s3-substituter.md`

# Serving a Nix store via S3

Lix has [built-in support](https://docs.lix.systems/manual/lix/stable/command-ref/new-cli/nix3-help-stores.html#s3-binary-cache-store)
for storing and fetching store paths from Amazon S3 and S3-compatible services.

<div class="warning">

FIXME(Lix): document the correct setup to fetch from a s3 cache via HTTP rather than just through `s3://` (which works, but forces you to remain s3-like on the client side)

</div>

<!--
FIXME(Lix): no it doesn't! cache.nixos.org is just http!

This uses the same *binary*
cache mechanism that Lix usually uses to fetch prebuilt binaries from
[cache.nixos.org](https://cache.nixos.org/).
-->

In this example we will use the bucket named `example-nix-cache`.

## Related cairns

- [[nix-reference]]
