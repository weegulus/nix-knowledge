---
source: cairns/nix-man-language-advanced-attributes-setting-the-derivation-type.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-advanced-attributes-setting-the-derivation-type

> nix 2.35.6+jobserver (live) manual, language/advanced-attributes.md: Setting the derivation type -- As discussed in Derivation Outputs and Types of Derivations, there are multiples kinds of derivations / kinds of derivation outputs.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/advanced-attributes.md`
url: https://nix.dev/manual/nix/latest/language/advanced-attributes.html

## Setting the derivation type

As discussed in [Derivation Outputs and Types of Derivations](https://nix.dev/manual/nix/latest/store/derivation/outputs/index.html), there are multiples kinds of derivations / kinds of derivation outputs.
The choice of the following attributes determines which kind of derivation we are making.

- [`__contentAddressed`]

- [`outputHash`]

- [`outputHashAlgo`]

- [`outputHashMode`]

The three types of derivations are chosen based on the following combinations of these attributes.
All other combinations are invalid.

- [Input-addressing derivations](https://nix.dev/manual/nix/latest/store/derivation/outputs/input-address.html)

  This is the default for `builtins.derivation`.
  Nix only currently supports one kind of input-addressing, so no other information is needed.

  `__contentAddressed = false;` may also be included, but is not needed, and will trigger the experimental feature check.

- [Fixed-output derivations][fixed-output derivation]

  All of [`outputHash`], [`outputHashAlgo`], and [`outputHashMode`].

  <!--

  `__contentAddressed` is ignored, because fixed-output derivations always content-address their outputs, by definition.

  **TODO CHECK**

  -->

- [(Floating) content-addressing derivations](https://nix.dev/manual/nix/latest/store/derivation/outputs/content-address.html)

  Both [`outputHashAlgo`] and [`outputHashMode`], `__contentAddressed = true;`, and *not* `outputHash`.

  If an output hash was given, then the derivation output would be "fixed" not "floating".

Here is more information on the `output*` attributes, and what values they may be set to:

  - [`outputHashMode`]{#adv-attr-outputHashMode}

    This specifies how the files of a content-addressing derivation output are digested to produce a content address.

    This works in conjunction with [`outputHashAlgo`](#adv-attr-outputHashAlgo).
    Specifying one without the other is an error (unless [`outputHash` is also specified and includes its own hash algorithm as described below).

    The `outputHashMode` attribute determines how the hash is computed.
    It must be one of the following values:

      - [`"flat"`](https://nix.dev/manual/nix/latest/store/store-object/content-address.html#method-flat)

        This is the default.

      - [`"recursive"` or `"nar"`](https://nix.dev/manual/nix/latest/store/store-object/content-address.html#method-nix-archive)

        > **Compatibility**
        >
        > `"recursive"` is the traditional way of indicating this,
        > and is supported since 2005 (virtually the entire history of Nix).
        > `"nar"` is more clear, and consistent with other parts of Nix (such as the CLI),
        > however support for it is only added in Nix version 2.21.

      - [`"text"`](https://nix.dev/manual/nix/latest/store/store-object/content-address.html#method-text)

        > **Warning**
        >
        > The use of this method for derivation outputs is part of the [`dynamic-derivations`][xp-feature-dynamic-derivations] experimental feature.

      - [`"git"`](https://nix.dev/manual/nix/latest/store/store-object/content-address.html#method-git)

        > **Warning**
        >
        > This method is part of the [`git-hashing`][xp-feature-git-hashing] experimental feature.

    See [content-addressing store objects](https://nix.dev/manual/nix/latest/store/store-object/content-address.html) for more information about the process this flag controls.

  - [`outputHashAlgo`]{#adv-attr-outputHashAlgo}

    This specifies the hash algorithm used to digest the [file system object] data of a content-addressing derivation output.

    This works in conjunction with [`outputHashMode`](#adv-attr-outputHashAlgo).
    Specifying one without the other is an error (unless `outputHash` is also specified and includes its own hash algorithm as described below).

    The `outputHashAlgo` attribute specifies the hash algorithm used to compute the hash.
    It can currently be `"blake3"`, `"sha1"`, `"sha256"`, `"sha512"`, or `null`.

    `outputHashAlgo` can only be `null` when `outputHash` follows the SRI format, because in that case the choice of hash algorithm is determined by `outputHash`.

  - [`outputHash`]{#adv-attr-outputHash}

    This will specify the output hash of the single output of a [fixed-output derivation].

    The `outputHash` attribute must be a string containing the hash in either hexadecimal or "nix32" encoding, or following the format for integrity metadata as defined by [SRI](https://nix.dev/manual/nix/latest/glossary.html#gloss-sri).
    The ["nix32" encoding](https://nix.dev/manual/nix/latest/protocols/nix32.html) is Nix's variant of Base32 encoding.

    > **Note**
    >
    > The [`convertHash`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-convertHash) function shows how to convert between different encodings.
    > The [`nix-hash` command](../command-ref/nix-hash.md) has information about obtaining the hash for some contents, as well as converting to and from encodings.

  - [`__contentAddressed`]{#adv-attr-__contentAddressed}

    > **Warning**
    >
    > This attribute is part of an [experimental feature](https://nix.dev/manual/nix/latest/development/experimental-features.html).
    >
    > To use this attribute, you must enable the
    > [`ca-derivations`][xp-feature-ca-derivations] experimental feature.
    > For example, in [nix.conf](../command-ref/conf-file.md) you could add:
    >
    > ```
    > extra-experimental-features = ca-derivations
    > ```

    This is a boolean with a default of `false`.
    It determines whether the derivation is floating content-addressing.

[`__contentAddressed`]: #adv-attr-__contentAddressed
[`outputHash`]: #adv-attr-outputHash
[`outputHashAlgo`]: #adv-attr-outputHashAlgo
[`outputHashMode`]: #adv-attr-outputHashMode

[fixed-output derivation]: https://nix.dev/manual/nix/latest/glossary.html#gloss-fixed-output-derivation
[file system object]: https://nix.dev/manual/nix/latest/store/file-system-object.html
[store object]: https://nix.dev/manual/nix/latest/store/store-object.html
[xp-feature-dynamic-derivations]: https://nix.dev/manual/nix/latest/development/experimental-features.html#xp-feature-dynamic-derivations
[xp-feature-git-hashing]: https://nix.dev/manual/nix/latest/development/experimental-features.html#xp-feature-git-hashing

## Related cairns

- [[nix-reference]]
