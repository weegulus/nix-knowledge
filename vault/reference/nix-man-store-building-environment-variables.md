---
source: cairns/nix-man-store-building-environment-variables.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-building-environment-variables

> nix 2.35.6+jobserver (live) manual, store/building.md: Environment variables -- The environment is cleared and set to the derivation attributes, as specified above.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/building.md`
url: https://nix.dev/manual/nix/latest/store/building.html#env-vars

### Environment variables {#env-vars}

The environment is cleared and set to the derivation attributes, as
specified above.

For most derivations types this must contain at least:

- For each output declared in `outputs`, the corresponding environment variable is set to point to the intended path in the Nix store for that output.
  Each output path is a concatenation of the cryptographic hash of all build inputs, the `name` attribute and the output name.
  (The output name is omitted if it's `out`.)

In addition, the following variables are set:

- `NIX_BUILD_TOP` contains the path of the temporary directory for this build.

- Also, `TMPDIR`, `TEMPDIR`, `TMP`, `TEMP` are set to point to the temporary directory.
  This is to prevent the builder from accidentally writing temporary files anywhere else.
  Doing so might cause interference by other processes.

- `PATH` is set to `/path-not-set` to prevent shells from initialising it to their built-in default value.

- `HOME` is set to `/homeless-shelter`.
   (Without sandboxing, this discourages programs from using `/etc/passwd` or the like to find the user's home directory, which could cause impurity.)
   Usually, when `HOME` is set, it is used as the location of the home directory, even if it points to a non-existent path.

- `NIX_STORE` is set to the path of the top-level Nix [store directory path] (typically, `/nix/store`).

- `NIX_ATTRS_JSON_FILE` & `NIX_ATTRS_SH_FILE` if `__structuredAttrs` is set to `true` for the derivation.
  A detailed explanation of this behavior can be found in the [section about structured attrs](https://nix.dev/manual/nix/latest/language/advanced-attributes.html#adv-attr-structuredAttrs).

## Related cairns

- [[nix-reference]]
