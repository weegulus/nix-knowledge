+++
name = "nix-man-env-nix-path"
description = "nix 2.35.6+jobserver (live) environment variable NIX_PATH -- A colon-separated list of search path entries used to resolve lookup paths."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "env-nix-path"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# env: NIX_PATH

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/env-common.md`

- <span id="env-NIX_PATH">[`NIX_PATH`](#env-NIX_PATH)</span>

  A colon-separated list of search path entries used to resolve [lookup paths](https://nix.dev/manual/nix/latest/language/constructs/lookup-path.html).

  This environment variable overrides the value of the [`nix-path` configuration setting](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-nix-path).

  It can be extended using the [`-I` option](https://nix.dev/manual/nix/latest/command-ref/opt-common.html#opt-I).

  > **Example**
  >
  > ```bash
  > $ export NIX_PATH=/home/eelco/Dev:nixos-config=/etc/nixos
  > ```

  If `NIX_PATH` is set to an empty string, resolving search paths will always fail.

  > **Example**
  >
  > ```bash
  > $ NIX_PATH= nix-instantiate --eval '<nixpkgs>'
  > error: file 'nixpkgs' was not found in the Nix search path (add it using $NIX_PATH or -I)
  > ```
