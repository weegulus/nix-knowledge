+++
name = "nix-builtin-converthash"
description = "builtins.convertHash -- Return the specified representation of a hash string, based on the attributes presented in *args*: - `hash` The hash to be converted."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-converthash", "lib-converthash"]
related = ["nix-reference", "nix-lib-converthash"]
status = "active"
verified = "2026-12-08"
+++

# builtins.convertHash

`builtins.convertHash args` -- function

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Return the specified representation of a hash string, based on the attributes presented in *args*:

- `hash`

  The hash to be converted.
  The hash format is detected automatically.

- `hashAlgo`

  The algorithm used to create the hash. Must be one of
  - `"md5"`
  - `"sha1"`
  - `"sha256"`
  - `"sha512"`

  The attribute may be omitted when `hash` is an [SRI hash](https://www.w3.org/TR/SRI/#the-integrity-attribute) or when the hash is prefixed with the hash algorithm name followed by a colon.
  That `<hashAlgo>:<hashBody>` syntax is supported for backwards compatibility with existing tooling.

- `toHashFormat`

  The format of the resulting hash. Must be one of
  - `"base16"`
  - `"nix32"`
  - `"base32"` (deprecated alias for `"nix32"`)
  - `"base64"`
  - `"sri"`

The result hash is the *toHashFormat* representation of the hash *hash*.

> **Example**
>
>   Convert a SHA256 hash in Base16 to SRI:
>
> ```nix
> builtins.convertHash {
>   hash = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855";
>   toHashFormat = "sri";
>   hashAlgo = "sha256";
> }
> ```
>
>     "sha256-47DEQpj8HBSa+/TImW+5JCeuQeRkm5NMpJWZG3hSuFU="

> **Example**
>
>   Convert a SHA256 hash in SRI to Base16:
>
> ```nix
> builtins.convertHash {
>   hash = "sha256-47DEQpj8HBSa+/TImW+5JCeuQeRkm5NMpJWZG3hSuFU=";
>   toHashFormat = "base16";
> }
> ```
>
>     "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"

> **Example**
>
>   Convert a hash in the form `<hashAlgo>:<hashBody>` in Base16 to SRI:
>
> ```nix
> builtins.convertHash {
>   hash = "sha256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855";
>   toHashFormat = "sri";
> }
> ```
>
>     "sha256-47DEQpj8HBSa+/TImW+5JCeuQeRkm5NMpJWZG3hSuFU="

## noogle

https://noogle.dev/f/builtins/convertHash/

aliases: `lib.convertHash`
