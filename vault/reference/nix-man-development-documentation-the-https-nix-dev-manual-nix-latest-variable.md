---
source: cairns/nix-man-development-documentation-the-https-nix-dev-manual-nix-latest-variable.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-documentation-the-https-nix-dev-manual-nix-latest-variable

> nix 2.35.6+jobserver (live) manual, development/documentation.md: The `https://nix.dev/manual/nix/latest` variable -- `https://nix.dev/manual/nix/latest` provides a base path for links that occur in reusable snippets or other documentation that doesn't have a base path of it...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/documentation.md`
url: https://nix.dev/manual/nix/latest/development/documentation.html

### The `https://nix.dev/manual/nix/latest` variable

`https://nix.dev/manual/nix/latest` provides a base path for links that occur in reusable snippets or other documentation that doesn't have a base path of its own.

If a broken link occurs in a snippet that was inserted into multiple generated files in different directories, use `https://nix.dev/manual/nix/latest` to reference the `doc/manual/source` directory.

If the `https://nix.dev/manual/nix/latest` literal appears in an error message from the [`mdbook-linkcheck`] tool, the `https://nix.dev/manual/nix/latest` replacement needs to be applied to the generated source file that mentions it.
See existing `https://nix.dev/manual/nix/latest` logic in the [Makefile for the manual].
Regular markdown files used for the manual have a base path of their own and they can use relative paths instead of `https://nix.dev/manual/nix/latest`.

## Related cairns

- [[nix-reference]]
