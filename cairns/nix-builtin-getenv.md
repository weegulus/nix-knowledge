+++
name = "nix-builtin-getenv"
description = "builtins.getEnv -- `getEnv` returns the value of the environment variable *s*, or an empty string if the variable doesn’t exist."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-getenv"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.getEnv

`builtins.getEnv s` -- function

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

`getEnv` returns the value of the environment variable *s*, or an
empty string if the variable doesn’t exist. This function should be
used with care, as it can introduce all sorts of nasty environment
dependencies in your Nix expression.

`getEnv` is used in Nix Packages to locate the file
`~/.nixpkgs/config.nix`, which contains user-local settings for Nix
Packages. (That is, it does a `getEnv "HOME"` to locate the user’s
home directory.)

## doc (lix 2.95.4, lix 2.96.0)

`getEnv` returns the value of the environment variable *s*, or an
empty string if the variable doesn't exist. This function should be
used with care, as it can introduce all sorts of nasty environment
dependencies in your Nix expression.

`getEnv` is used in nixpkgs for evil impurities such as locating the file
`~/.config/nixpkgs/config.nix` which contains user-local settings for nixpkgs.
(That is, it does a `getEnv "HOME"` to locate the user's home directory.)

When in [pure evaluation mode](https://docs.lix.systems/manual/lix/stable/command-ref/conf-file.html#conf-pure-eval), this function always returns an empty string.

## noogle

https://noogle.dev/f/builtins/getEnv/
