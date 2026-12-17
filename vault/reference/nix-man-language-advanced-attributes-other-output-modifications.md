---
source: cairns/nix-man-language-advanced-attributes-other-output-modifications.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-advanced-attributes-other-output-modifications

> nix 2.35.6+jobserver (live) manual, language/advanced-attributes.md: Other output modifications -- - [`unsafeDiscardReferences`]\ When using structured attributes, the attribute `unsafeDiscardReferences` is an attribute set with a boolean value for each ou...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/advanced-attributes.md`
url: https://nix.dev/manual/nix/latest/language/advanced-attributes.html

## Other output modifications

  - [`unsafeDiscardReferences`]{#adv-attr-unsafeDiscardReferences}\
    When using [structured attributes](#adv-attr-structuredAttrs), the
    attribute `unsafeDiscardReferences` is an attribute set with a boolean value for each output name.
    If set to `true`, it disables scanning the output for runtime dependencies.

    Example:

    ```nix
    __structuredAttrs = true;
    unsafeDiscardReferences.out = true;
    ```

    This is useful, for example, when generating self-contained filesystem images with
    their own embedded Nix store: hashes found inside such an image refer
    to the embedded store and not to the host's Nix store.

## Related cairns

- [[nix-reference]]
