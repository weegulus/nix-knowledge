---
source: cairns/lix-man-package-management-s3-substituter-authenticated-reads-to-your-s3-binary-cache.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-package-management-s3-substituter-authenticated-reads-to-your-s3-binary-cache

> lix 2.96.0 manual, package-management/s3-substituter.md: Authenticated Reads to your S3 binary cache -- For AWS S3 the binary cache URL for example bucket will be exactly <s3://example-nix-cache>.

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/package-management/s3-substituter.md`

## Authenticated Reads to your S3 binary cache

For AWS S3 the binary cache URL for example bucket will be exactly
<s3://example-nix-cache>.

Lix will use the [default credential provider
chain](https://docs.aws.amazon.com/sdk-for-cpp/v1/developer-guide/credentials.html)
for authenticating requests to Amazon S3.

Lix supports authenticated reads from Amazon S3 and S3 compatible binary
caches.

Your bucket will need a bucket policy allowing the desired users to
perform the `s3:GetObject` and `s3:GetBucketLocation` action on all
objects in the bucket. The [anonymous policy given
above](#anonymous-reads-to-your-s3-compatible-binary-cache) can be
updated to have a restricted `Principal` to support this.

## Related cairns

- [[nix-reference]]
