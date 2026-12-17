+++
name = "nix-setting-access-tokens"
description = "nix.conf setting access-tokens -- Access tokens used to access protected GitHub, GitLab, or other locations requiring token-based authentication."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-access-tokens"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: access-tokens

`access-tokens = ...` in nix.conf, `--access-tokens` / `--option access-tokens ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `{}` |  |
| nix 2.36.0 | yes | `{}` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `{}` |  |
| lix 2.95.4 | yes | `{}` |  |
| lix 2.96.0 | yes | `{}` |  |
| manix 2.37.0pre-5cc4538 | yes | `{}` |  |
| nixdram 2.36.0-4 | yes | `{}` |  |
| nixsuper 2.35.0pre-b327961 | yes | `{}` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Access tokens used to access protected GitHub, GitLab, or
other locations requiring token-based authentication.

Access tokens are specified as a string made up of
space-separated `host=token` values.  The specific token
used is selected by matching the `host` portion against the
"host" specification of the input. The `host` portion may
contain a path element which matches against the prefix
URL for the input. (eg: `github.com/org=token`). The actual use
of the `token` value is determined by the type of resource
being accessed:

* Github: the token value is the OAUTH-TOKEN string obtained
  as the Personal Access Token from the Github server (see
  https://docs.github.com/en/developers/apps/building-oauth-apps/authorizing-oauth-apps).

* Gitlab: the token value is either the OAuth2 token or the
  Personal Access Token (these are different types tokens
  for gitlab, see
  https://docs.gitlab.com/12.10/ee/api/README.html#authentication).
  The `token` value should be `type:tokenstring` where
  `type` is either `OAuth2` or `PAT` to indicate which type
  of token is being specified.

Example `~/.config/nix/nix.conf`:

```
access-tokens = github.com=23ac...b289 gitlab.mycompany.com=PAT:A123Bp_Cd..EfG gitlab.com=OAuth2:1jklw3jk
```

Example `~/code/flake.nix`:

```nix
input.foo = {
  type = "gitlab";
  host = "gitlab.mycompany.com";
  owner = "mycompany";
  repo = "pro";
};
```

This example specifies three tokens, one each for accessing
github.com, gitlab.mycompany.com, and gitlab.com.

The `input.foo` uses the "gitlab" fetcher, which might
requires specifying the token type along with the token
value.

## doc (lix 2.95.4, lix 2.96.0)

Access tokens used to access protected GitHub, GitLab, or
other locations requiring token-based authentication.

Access tokens are specified as a string made up of
space-separated `host=token` values.  The specific token
used is selected by matching the `host` portion against the
"host" specification of the input. The actual use of the
`token` value is determined by the type of resource being
accessed:

* Github: the token value is the OAUTH-TOKEN string obtained
  as the Personal Access Token from the Github server (see
  https://docs.github.com/en/developers/apps/building-oauth-apps/authorizing-oauth-apps).

* Gitlab: the token value is either the OAuth2 token or the
  Personal Access Token (these are different types tokens
  for gitlab, see
  https://docs.gitlab.com/12.10/ee/api/README.html#authentication).
  The `token` value should be `type:tokenstring` where
  `type` is either `OAuth2` or `PAT` to indicate which type
  of token is being specified.

Example `~/.config/nix/nix.conf`:

```
access-tokens = github.com=23ac...b289 gitlab.mycompany.com=PAT:A123Bp_Cd..EfG gitlab.com=OAuth2:1jklw3jk
```

Example `~/code/flake.nix`:

```nix
input.foo = {
  type = "gitlab";
  host = "gitlab.mycompany.com";
  owner = "mycompany";
  repo = "pro";
};
```

This example specifies three tokens, one each for accessing
github.com, gitlab.mycompany.com, and gitlab.com.

The `input.foo` uses the "gitlab" fetcher, which might
requires specifying the token type along with the token
value.
