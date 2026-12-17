---
source: cairns/nix-man-language-advanced-attributes-impure-builder-configuration.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-advanced-attributes-impure-builder-configuration

> nix 2.35.6+jobserver (live) manual, language/advanced-attributes.md: Impure builder configuration -- - [`impureEnvVars`]\ This attribute allows you to specify a list of environment variables that should be passed from the environment of the calling user to t...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/advanced-attributes.md`
url: https://nix.dev/manual/nix/latest/language/advanced-attributes.html

# Impure builder configuration

  - [`impureEnvVars`]{#adv-attr-impureEnvVars}\
    This attribute allows you to specify a list of environment variables
    that should be passed from the environment of the calling user to
    the builder. Usually, the environment is cleared completely when the
    builder is executed, but with this attribute you can allow specific
    environment variables to be passed unmodified. For example,
    `fetchurl` in Nixpkgs has the line

    ```nix
    impureEnvVars = [ "http_proxy" "https_proxy" ... ];
    ```

    to make it use the proxy server configuration specified by the user
    in the environment variables `http_proxy` and friends.

    This attribute is only allowed in [fixed-output derivations][fixed-output derivation],
    where impurities such as these are okay since (the hash
    of) the output is known in advance. It is ignored for all other
    derivations.

    > **Warning**
    >
    > `impureEnvVars` implementation takes environment variables from
    > the current builder process. When a daemon is building its
    > environmental variables are used. Without the daemon, the
    > environmental variables come from the environment of the
    > `nix-build`.

    If the [`configurable-impure-env` experimental
    feature](https://nix.dev/manual/nix/latest/development/experimental-features.html#xp-feature-configurable-impure-env)
    is enabled, these environment variables can also be controlled
    through the
    [`impure-env`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-impure-env)
    configuration setting.

## Related cairns

- [[nix-reference]]
