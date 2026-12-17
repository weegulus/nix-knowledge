+++
name = "nix-man-env-nix-daemon-socket-path"
description = "nix 2.35.6+jobserver (live) environment variable NIX_DAEMON_SOCKET_PATH -- Overrides the path to the Unix domain socket used to communicate with the Nix daemon."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "env-nix-daemon-socket-path"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# env: NIX_DAEMON_SOCKET_PATH

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/env-common.md`

- <span id="env-NIX_DAEMON_SOCKET_PATH">[`NIX_DAEMON_SOCKET_PATH`](#env-NIX_DAEMON_SOCKET_PATH)</span>

  Overrides the path to the Unix domain socket used to communicate with the Nix daemon.
  Defaults to `daemon-socket/socket` within the state directory (see [`NIX_STATE_DIR`](#env-NIX_STATE_DIR)).

  See the [Local Daemon Store] documentation for details on how the socket path is resolved.
