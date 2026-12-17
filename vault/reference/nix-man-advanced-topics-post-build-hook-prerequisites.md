---
source: cairns/nix-man-advanced-topics-post-build-hook-prerequisites.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-advanced-topics-post-build-hook-prerequisites

> nix 2.35.6+jobserver (live) manual, advanced-topics/post-build-hook.md: Prerequisites -- This tutorial assumes you have configured an S3-compatible binary cache as a substituter, and that the `root` user's default AWS profile can upload to the bu...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/advanced-topics/post-build-hook.md`
url: https://nix.dev/manual/nix/latest/advanced-topics/post-build-hook.html

# Prerequisites

This tutorial assumes you have configured an [S3-compatible binary cache](https://nix.dev/manual/nix/latest/command-ref/new-cli/nix3-help-stores.html#s3-binary-cache-store) as a [substituter](../command-ref/conf-file.md#conf-substituters),
and that the `root` user's default AWS profile can upload to the bucket.

## Related cairns

- [[nix-reference]]
