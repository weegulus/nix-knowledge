+++
name = "nix-store-type-s3-binary-cache-store"
description = "store type S3 Binary Cache Store (s3://) -- Store URL format: `s3://`*bucket-name* This store allows reading and writing a binary cache stored in an AWS S3 (or S3-compatible service) bucket."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-store"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# store type: S3 Binary Cache Store

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## doc (nix 2.35.6+jobserver (live), determinate 3.24.5-main.59ec5e4)

**Store URL format**: `s3://`*bucket-name*

This store allows reading and writing a [binary cache](https://nix.dev/manual/nix/latest/protocols/binary-cache/index.html) stored in an AWS S3 (or S3-compatible service) bucket.
This store shares many idioms with the [HTTP Binary Cache Store](https://nix.dev/manual/nix/latest/store/types/http-binary-cache-store.html).

For AWS S3, the binary cache URL for a bucket named `example-nix-cache` will be exactly <s3://example-nix-cache>.
For S3 compatible binary caches, consult that cache's documentation.

### Anonymous reads to your S3-compatible binary cache

> If your binary cache is publicly accessible and does not require authentication,
> it is simplest to use the [HTTP Binary Cache Store] rather than S3 Binary Cache Store with
> <https://example-nix-cache.s3.amazonaws.com> instead of <s3://example-nix-cache>.

Your bucket will need a
[bucket policy](https://docs.aws.amazon.com/AmazonS3/v1/userguide/bucket-policies.html)
like the following to be accessible:

```json
{
    "Id": "DirectReads",
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "AllowDirectReads",
            "Action": [
                "s3:GetObject",
                "s3:GetBucketLocation",
                "s3:ListBucket"
            ],
            "Effect": "Allow",
            "Resource": [
                "arn:aws:s3:::example-nix-cache",
                "arn:aws:s3:::example-nix-cache/*"
            ],
            "Principal": "*"
        }
    ]
}
```

### Authentication

Nix will use the
[default credential provider chain](https://docs.aws.amazon.com/sdk-for-cpp/v1/developer-guide/credentials.html)
for authenticating requests to Amazon S3.

Note that this means Nix will read environment variables and files with different idioms than with Nix's own settings, as implemented by the AWS SDK.
Consult the documentation linked above for further details.

### Authenticated reads to your S3 binary cache

Your bucket will need a bucket policy allowing the desired users to perform the `s3:GetObject`, `s3:GetBucketLocation`, and `s3:ListBucket` actions on all objects in the bucket.
The [anonymous policy given above](#anonymous-reads-to-your-s3-compatible-binary-cache) can be updated to have a restricted `Principal` to support this.

### Authenticated writes to your S3-compatible binary cache

Your account will need an IAM policy to support uploading to the bucket:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "UploadToCache",
      "Effect": "Allow",
      "Action": [
        "s3:AbortMultipartUpload",
        "s3:GetBucketLocation",
        "s3:GetObject",
        "s3:ListBucket",
        "s3:ListBucketMultipartUploads",
        "s3:ListMultipartUploadParts",
        "s3:PutObject"
      ],
      "Resource": [
        "arn:aws:s3:::example-nix-cache",
        "arn:aws:s3:::example-nix-cache/*"
      ]
    }
  ]
}
```

### Examples

With bucket policies and authentication set up as described above, uploading works via [`nix copy`](https://nix.dev/manual/nix/latest/command-ref/new-cli/nix3-copy.html) (experimental).

- To upload with a specific credential profile for Amazon S3:

  ```console
  $ nix copy nixpkgs.hello \
    --to 's3://example-nix-cache?profile=cache-upload&region=eu-west-2'
  ```

- To upload to an S3-compatible binary cache:

  ```console
  $ nix copy nixpkgs.hello --to \
    's3://example-nix-cache?profile=cache-upload&scheme=https&endpoint=minio.example.com'
  ```

## doc (nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4)

**Store URL format**: `s3://`*bucket-name*

This store allows reading and writing a [binary cache](https://nix.dev/manual/nix/latest/protocols/binary-cache/index.html) stored in an AWS S3 (or S3-compatible service) bucket.
This store shares many idioms with the [HTTP Binary Cache Store](https://nix.dev/manual/nix/latest/store/types/http-binary-cache-store.html).

For AWS S3, the binary cache URL for a bucket named `example-nix-cache` will be exactly <s3://example-nix-cache>.
For S3 compatible binary caches, consult that cache's documentation.

### Anonymous reads to your S3-compatible binary cache

> If your binary cache is publicly accessible and does not require authentication,
> it is simplest to use the [HTTP Binary Cache Store] rather than S3 Binary Cache Store with
> <https://example-nix-cache.s3.amazonaws.com> instead of <s3://example-nix-cache>.

Your bucket will need a
[bucket policy](https://docs.aws.amazon.com/AmazonS3/v1/userguide/bucket-policies.html)
like the following to be accessible:

```json
{
    "Id": "DirectReads",
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "AllowDirectReads",
            "Action": [
                "s3:GetObject",
                "s3:GetBucketLocation",
                "s3:ListBucket"
            ],
            "Effect": "Allow",
            "Resource": [
                "arn:aws:s3:::example-nix-cache",
                "arn:aws:s3:::example-nix-cache/*"
            ],
            "Principal": "*"
        }
    ]
}
```

### Authentication

Nix will use the
[default credential provider chain](https://docs.aws.amazon.com/sdk-for-cpp/v1/developer-guide/credentials.html)
for authenticating requests to Amazon S3.

Note that this means Nix will read environment variables and files with different idioms than with Nix's own settings, as implemented by the AWS SDK.
Consult the documentation linked above for further details.

### Authenticated reads to your S3 binary cache

Your bucket will need a bucket policy allowing the desired users to perform the `s3:GetObject`, `s3:GetBucketLocation`, and `s3:ListBucket` actions on all objects in the bucket.
The [anonymous policy given above](#anonymous-reads-to-your-s3-compatible-binary-cache) can be updated to have a restricted `Principal` to support this.

### Authenticated writes to your S3-compatible binary cache

Your account will need an IAM policy to support uploading to the bucket:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "UploadToCache",
      "Effect": "Allow",
      "Action": [
        "s3:AbortMultipartUpload",
        "s3:GetBucketLocation",
        "s3:GetObject",
        "s3:ListBucket",
        "s3:ListBucketMultipartUploads",
        "s3:ListMultipartUploadParts",
        "s3:PutObject"
      ],
      "Resource": [
        "arn:aws:s3:::example-nix-cache",
        "arn:aws:s3:::example-nix-cache/*"
      ]
    }
  ]
}
```

### Examples

With bucket policies and authentication set up as described above, uploading works via [`nix copy`](https://nix.dev/manual/nix/latest/command-ref/new-cli/nix3-copy.html) (experimental).

- To upload with a specific credential profile for Amazon S3:

  ```console
  $ nix copy nixpkgs.hello \
    --to 's3://example-nix-cache?profile=cache-upload&region=eu-west-2'
  ```

- To upload to an S3-compatible binary cache:

  ```console
  $ nix copy nixpkgs.hello --to \
    's3://example-nix-cache?profile=cache-upload&endpoint=https://minio.example.com'
  ```

## doc (lix 2.95.4, lix 2.96.0)

**Store URL format**: `s3://`*bucket-name*

This store allows reading and writing a binary cache stored in an AWS
S3 bucket.

## doc (nixsuper 2.35.0pre-b327961)

**Store URL format**: `s3://`*bucket-name*

This store allows reading and writing a binary cache stored in an AWS S3 (or S3-compatible service) bucket.
This store shares many idioms with the [HTTP Binary Cache Store](https://nix.dev/manual/nix/latest/store/types/http-binary-cache-store.html).

For AWS S3, the binary cache URL for a bucket named `example-nix-cache` will be exactly <s3://example-nix-cache>.
For S3 compatible binary caches, consult that cache's documentation.

### Anonymous reads to your S3-compatible binary cache

> If your binary cache is publicly accessible and does not require authentication,
> it is simplest to use the [HTTP Binary Cache Store] rather than S3 Binary Cache Store with
> <https://example-nix-cache.s3.amazonaws.com> instead of <s3://example-nix-cache>.

Your bucket will need a
[bucket policy](https://docs.aws.amazon.com/AmazonS3/v1/userguide/bucket-policies.html)
like the following to be accessible:

```json
{
    "Id": "DirectReads",
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "AllowDirectReads",
            "Action": [
                "s3:GetObject",
                "s3:GetBucketLocation",
                "s3:ListBucket"
            ],
            "Effect": "Allow",
            "Resource": [
                "arn:aws:s3:::example-nix-cache",
                "arn:aws:s3:::example-nix-cache/*"
            ],
            "Principal": "*"
        }
    ]
}
```

### Authentication

Nix will use the
[default credential provider chain](https://docs.aws.amazon.com/sdk-for-cpp/v1/developer-guide/credentials.html)
for authenticating requests to Amazon S3.

Note that this means Nix will read environment variables and files with different idioms than with Nix's own settings, as implemented by the AWS SDK.
Consult the documentation linked above for further details.

### Authenticated reads to your S3 binary cache

Your bucket will need a bucket policy allowing the desired users to perform the `s3:GetObject`, `s3:GetBucketLocation`, and `s3:ListBucket` actions on all objects in the bucket.
The [anonymous policy given above](#anonymous-reads-to-your-s3-compatible-binary-cache) can be updated to have a restricted `Principal` to support this.

### Authenticated writes to your S3-compatible binary cache

Your account will need an IAM policy to support uploading to the bucket:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "UploadToCache",
      "Effect": "Allow",
      "Action": [
        "s3:AbortMultipartUpload",
        "s3:GetBucketLocation",
        "s3:GetObject",
        "s3:ListBucket",
        "s3:ListBucketMultipartUploads",
        "s3:ListMultipartUploadParts",
        "s3:PutObject"
      ],
      "Resource": [
        "arn:aws:s3:::example-nix-cache",
        "arn:aws:s3:::example-nix-cache/*"
      ]
    }
  ]
}
```

### Examples

With bucket policies and authentication set up as described above, uploading works via [`nix copy`](https://nix.dev/manual/nix/latest/command-ref/new-cli/nix3-copy.html) (experimental).

- To upload with a specific credential profile for Amazon S3:

  ```console
  $ nix copy nixpkgs.hello \
    --to 's3://example-nix-cache?profile=cache-upload&region=eu-west-2'
  ```

- To upload to an S3-compatible binary cache:

  ```console
  $ nix copy nixpkgs.hello --to \
    's3://example-nix-cache?profile=cache-upload&scheme=https&endpoint=minio.example.com'
  ```

## store settings

- `addressing-style` (nix 2.35.6+jobserver (live): `"auto"`, nix 2.36.0: `"auto"`, determinate 3.24.5-main.59ec5e4: `"auto"`, manix 2.37.0pre-5cc4538: `"auto"`, nixdram 2.36.0-4: `"auto"`, nixsuper 2.35.0pre-b327961: `"auto"`): The S3 addressing style to use. `auto` (default) uses virtual-hosted-style for standard AWS endpoints and path-style for custom endpoints; bucket names containing dots automatically fall back to path-style to avoid TLS certificate errors. `path` forces path-style addressing (deprecated by AWS). `virtual` forces virtual-hosted-style addressing (bucket names must not contain dots).
- `buffer-size` (lix 2.95.4: `5242880`, lix 2.96.0: `5242880`): Size (in bytes) of each part in multi-part uploads.
- `compression` (nix 2.35.6+jobserver (live): `"xz"`, nix 2.36.0: `"xz"`, determinate 3.24.5-main.59ec5e4: `11`, lix 2.95.4: `"zstd"`, lix 2.96.0: `"zstd"`, manix 2.37.0pre-5cc4538: `11`, nixdram 2.36.0-4: `"xz"`, nixsuper 2.35.0pre-b327961: `11`): NAR compression method. One of: `xz`, `bzip2`, `gzip`, `zstd`, `none`, `br`, `compress`, `grzip`, `lrzip`, `lz4`, `lzip`, `lzma` or `lzop`. To use a particular compression method Nix has to be built with a version of libarchive that natively supports that compression algorithm.
- `compression-level` (nix 2.35.6+jobserver (live): `-1`, nix 2.36.0: `-1`, determinate 3.24.5-main.59ec5e4: `-1`, lix 2.95.4: `-1`, lix 2.96.0: `-1`, manix 2.37.0pre-5cc4538: `-1`, nixdram 2.36.0-4: `-1`, nixsuper 2.35.0pre-b327961: `-1`): The *preset level* to be used when compressing NARs. The meaning and accepted values depend on the compression method selected. `-1` specifies that the default compression level should be used.
- `endpoint` (nix 2.35.6+jobserver (live): `""`, nix 2.36.0: `""`, determinate 3.24.5-main.59ec5e4: `""`, lix 2.95.4: `""`, lix 2.96.0: `""`, manix 2.37.0pre-5cc4538: `""`, nixdram 2.36.0-4: `""`, nixsuper 2.35.0pre-b327961: `""`): The S3 endpoint to use. When empty (default), uses AWS S3 with region-specific endpoints. For S3-compatible services such as MinIO, set this to your service's endpoint.
- `index-debug-info` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, lix 2.95.4: `false`, lix 2.96.0: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Whether to index DWARF debug info files by build ID. This allows `dwarffs` to fetch debug info on demand
- `local-nar-cache` (nix 2.35.6+jobserver (live): `null`, nix 2.36.0: `null`, determinate 3.24.5-main.59ec5e4: `null`, lix 2.95.4: `""`, lix 2.96.0: `""`, manix 2.37.0pre-5cc4538: `null`, nixdram 2.36.0-4: `null`, nixsuper 2.35.0pre-b327961: `null`): Path to a local cache of NARs fetched from this binary cache, used by commands such as `nix store cat`.
- `log-compression` (nix 2.35.6+jobserver (live): `null`, nix 2.36.0: `null`, determinate 3.24.5-main.59ec5e4: `null`, lix 2.95.4: `""`, lix 2.96.0: `""`, manix 2.37.0pre-5cc4538: `null`, nixdram 2.36.0-4: `null`, nixsuper 2.35.0pre-b327961: `null`): Compression method for `log/*` files. It is recommended to use a compression method supported by most web browsers (e.g. `brotli`).
- `ls-compression` (nix 2.35.6+jobserver (live): `null`, nix 2.36.0: `null`, determinate 3.24.5-main.59ec5e4: `null`, lix 2.95.4: `""`, lix 2.96.0: `""`, manix 2.37.0pre-5cc4538: `null`, nixdram 2.36.0-4: `null`, nixsuper 2.35.0pre-b327961: `null`): Compression method for `.ls` files.
- `multipart-chunk-size` (nix 2.35.6+jobserver (live): `5242880`, nix 2.36.0: `5242880`, determinate 3.24.5-main.59ec5e4: `5242880`, manix 2.37.0pre-5cc4538: `5242880`, nixdram 2.36.0-4: `5242880`, nixsuper 2.35.0pre-b327961: `5242880`): The size (in bytes) of each part in multipart uploads. Must be at least 5 MiB (AWS S3 requirement). Larger chunk sizes reduce the number of requests but use more memory. Default is 5 MiB.
- `multipart-threshold` (nix 2.35.6+jobserver (live): `104857600`, nix 2.36.0: `104857600`, determinate 3.24.5-main.59ec5e4: `104857600`, manix 2.37.0pre-5cc4538: `104857600`, nixdram 2.36.0-4: `104857600`, nixsuper 2.35.0pre-b327961: `104857600`): The minimum file size (in bytes) for using multipart uploads. Files smaller than this threshold will use regular PUT requests. Default is 100 MiB. Only takes effect when multipart-upload is enabled.
- `multipart-upload` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, lix 2.95.4: `false`, lix 2.96.0: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Whether to use multipart uploads for large files. When enabled, files exceeding the multipart threshold will be uploaded in multiple parts, which is required for files larger than 5 GiB and can improve performance and reliability for large uploads.
- `narinfo-compression` (nix 2.35.6+jobserver (live): `null`, nix 2.36.0: `null`, determinate 3.24.5-main.59ec5e4: `null`, lix 2.95.4: `""`, lix 2.96.0: `""`, manix 2.37.0pre-5cc4538: `null`, nixdram 2.36.0-4: `null`, nixsuper 2.35.0pre-b327961: `null`): Compression method for `.narinfo` files.
- `parallel-compression` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, lix 2.95.4: `false`, lix 2.96.0: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Enable multi-threaded compression of NARs. This is currently only available for `xz` and `zstd`. If not set explicitly, defaults to `true` when `compression` is `zstd` and `false` otherwise.
- `path-info-cache-size` (nix 2.35.6+jobserver (live): `65536`, nix 2.36.0: `65536`, determinate 3.24.5-main.59ec5e4: `65536`, lix 2.95.4: `65536`, lix 2.96.0: `65536`, manix 2.37.0pre-5cc4538: `65536`, nixdram 2.36.0-4: `65536`, nixsuper 2.35.0pre-b327961: `65536`): Size of the in-memory store path metadata cache.
- `priority` (nix 2.35.6+jobserver (live): `0`, nix 2.36.0: `0`, determinate 3.24.5-main.59ec5e4: `0`, lix 2.95.4: `0`, lix 2.96.0: `0`, manix 2.37.0pre-5cc4538: `0`, nixdram 2.36.0-4: `0`, nixsuper 2.35.0pre-b327961: `0`): Priority of this store when used as a substituter. A lower value means a higher priority.
- `profile` (nix 2.35.6+jobserver (live): `"default"`, nix 2.36.0: `"default"`, determinate 3.24.5-main.59ec5e4: `"default"`, lix 2.95.4: `""`, lix 2.96.0: `""`, manix 2.37.0pre-5cc4538: `"default"`, nixdram 2.36.0-4: `"default"`, nixsuper 2.35.0pre-b327961: `"default"`): The name of the AWS configuration profile to use. By default Nix uses the `default` profile.
- `region` (nix 2.35.6+jobserver (live): `"us-east-1"`, nix 2.36.0: `"us-east-1"`, determinate 3.24.5-main.59ec5e4: `"us-east-1"`, lix 2.95.4: `"us-east-1"`, lix 2.96.0: `"us-east-1"`, manix 2.37.0pre-5cc4538: `"us-east-1"`, nixdram 2.36.0-4: `"us-east-1"`, nixsuper 2.35.0pre-b327961: `"us-east-1"`): The region of the S3 bucket. If your bucket is not in `us-east-1`, you should always explicitly specify the region parameter.
- `retry-attempts` (nix 2.35.6+jobserver (live): `0`, nix 2.36.0: `0`, determinate 3.24.5-main.59ec5e4: `0`, manix 2.37.0pre-5cc4538: `0`, nixdram 2.36.0-4: `0`, nixsuper 2.35.0pre-b327961: `0`): Override `filetransfer-retry-attempts` for requests to this store.
- `retry-delay` (nix 2.35.6+jobserver (live): `0`, nix 2.36.0: `0`, determinate 3.24.5-main.59ec5e4: `0`, manix 2.37.0pre-5cc4538: `0`, nixdram 2.36.0-4: `0`, nixsuper 2.35.0pre-b327961: `0`): Override `filetransfer-retry-delay` for requests to this store (milliseconds).
- `retry-delay-rate-limited` (nix 2.35.6+jobserver (live): `0`, nix 2.36.0: `0`, determinate 3.24.5-main.59ec5e4: `0`, manix 2.37.0pre-5cc4538: `0`, nixdram 2.36.0-4: `0`, nixsuper 2.35.0pre-b327961: `0`): Override `filetransfer-retry-delay-rate-limited` for requests to this store (milliseconds).
- `retry-max-delay` (nix 2.35.6+jobserver (live): `0`, nix 2.36.0: `0`, determinate 3.24.5-main.59ec5e4: `0`, manix 2.37.0pre-5cc4538: `0`, nixdram 2.36.0-4: `0`, nixsuper 2.35.0pre-b327961: `0`): Override `filetransfer-retry-max-delay` for requests to this store (milliseconds).
- `retryable-exception-names` (lix 2.96.0: `[]`): List of exception names that can be retried even though the AWS SDK does not mark them as such. Useful for non-AWS implementations or misbehaving implementations.
- `scheme` (nix 2.35.6+jobserver (live): `"https"`, nix 2.36.0: `"https"`, determinate 3.24.5-main.59ec5e4: `"https"`, lix 2.95.4: `""`, lix 2.96.0: `""`, manix 2.37.0pre-5cc4538: `"https"`, nixdram 2.36.0-4: `"https"`, nixsuper 2.35.0pre-b327961: `"https"`): The scheme used for S3 requests, `https` (default) or `http`. This option allows you to disable HTTPS for binary caches which don't support it. Note HTTPS should be used if the cache might contain sensitive information.
- `secret-key` (nix 2.35.6+jobserver (live): `null`, nix 2.36.0: `null`, determinate 3.24.5-main.59ec5e4: `null`, lix 2.95.4: `""`, lix 2.96.0: `""`, manix 2.37.0pre-5cc4538: `null`, nixdram 2.36.0-4: `null`, nixsuper 2.35.0pre-b327961: `null`): Path to the secret key used to sign the binary cache.
- `secret-keys` (nix 2.35.6+jobserver (live): `""`, nix 2.36.0: `""`, determinate 3.24.5-main.59ec5e4: `""`, manix 2.37.0pre-5cc4538: `""`, nixdram 2.36.0-4: `""`, nixsuper 2.35.0pre-b327961: `""`): List of comma-separated paths to the secret keys used to sign the binary cache.
- `storage-class` (nix 2.35.6+jobserver (live): `null`, nix 2.36.0: `null`, determinate 3.24.5-main.59ec5e4: `null`, manix 2.37.0pre-5cc4538: `null`, nixdram 2.36.0-4: `null`, nixsuper 2.35.0pre-b327961: `null`): The S3 storage class to use for uploaded objects. When not set (default), uses the bucket's default storage class. Valid values include: - STANDARD (default, frequently accessed data) - REDUCED_REDUNDANCY (less frequently accessed data) - STANDARD_IA (infrequent access) - ONEZONE_IA (infrequent access, single AZ) - INTELLIGENT_TIERING (automatic cost optimization) - GLACIER (archival with retrieval times in minutes to hours) - DEEP_ARCHIVE (long-term archival with 12-hour retrieval) - GLACIER_IR (instant retrieval archival) See AWS S3 documentation for detailed storage class descriptions and pricing: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html
- `store` (nix 2.35.6+jobserver (live): `"/nix/store"`, nix 2.36.0: `"/nix/store"`, determinate 3.24.5-main.59ec5e4: `"/nix/store"`, lix 2.95.4: `"/nix/store"`, lix 2.96.0: `"/nix/store"`, manix 2.37.0pre-5cc4538: `"/nix/store"`, nixdram 2.36.0-4: `"/nix/store"`, nixsuper 2.35.0pre-b327961: `"/nix/store"`): Logical location of the Nix store, usually `/nix/store`. Defaults to `NIX_STORE_DIR` if unset. Note that you can only copy store paths between stores if they have the same `store` setting.
- `system-features` (nix 2.35.6+jobserver (live): `["benchmark", "big-parallel", "kvm", "nixos-test"]`, nix 2.36.0: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, determinate 3.24.5-main.59ec5e4: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, lix 2.95.4: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, lix 2.96.0: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, manix 2.37.0pre-5cc4538: `["benchmark", "big-parallel", "builder-rpc-v0", "ca-derivations", "kvm", "nixos-test"]`, nixdram 2.36.0-4: `["benchmark", "big-parallel", "kvm", "nixos-test"]`, nixsuper 2.35.0pre-b327961: `["benchmark", "big-parallel", "kvm", "nixos-test"]`): Optional system features available on the system this store uses to build derivations. Example: `"kvm"`
- `tls-certificate` (nix 2.35.6+jobserver (live): `null`, nix 2.36.0: `null`, determinate 3.24.5-main.59ec5e4: `null`, manix 2.37.0pre-5cc4538: `null`, nixdram 2.36.0-4: `null`, nixsuper 2.35.0pre-b327961: `null`): Path to an optional TLS client certificate in PEM format.
- `tls-private-key` (nix 2.35.6+jobserver (live): `null`, nix 2.36.0: `null`, determinate 3.24.5-main.59ec5e4: `null`, manix 2.37.0pre-5cc4538: `null`, nixdram 2.36.0-4: `null`, nixsuper 2.35.0pre-b327961: `null`): Path to an optional TLS client certificate private key in PEM format.
- `trusted` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, lix 2.95.4: `false`, lix 2.96.0: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Whether paths from this store can be used as substitutes even if they are not signed by a key listed in the `trusted-public-keys` setting.
- `want-mass-query` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, lix 2.95.4: `false`, lix 2.96.0: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Whether this store can be queried efficiently for path validity when used as a substituter.
- `write-nar-listing` (nix 2.35.6+jobserver (live): `false`, nix 2.36.0: `false`, determinate 3.24.5-main.59ec5e4: `false`, lix 2.95.4: `false`, lix 2.96.0: `false`, manix 2.37.0pre-5cc4538: `false`, nixdram 2.36.0-4: `false`, nixsuper 2.35.0pre-b327961: `false`): Whether to write a JSON file that lists the files in each NAR.
