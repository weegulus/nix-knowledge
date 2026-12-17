+++
name = "nix-cli-store-roots-daemon"
description = "nix store roots-daemon -- run a daemon that returns garbage collector roots on request"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-store-roots-daemon"]
related = ["nix-reference", "nix-cli-store"]
status = "active"
verified = "2026-12-08"
+++

# nix store roots-daemon

`nix store roots-daemon `

run a daemon that returns garbage collector roots on request

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes, needs `local-overlay-store` |
| nix 2.36.0 | yes, needs `local-overlay-store` |
| determinate 3.24.5-main.59ec5e4 | yes, needs `local-overlay-store` |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | yes, needs `local-overlay-store` |
| nixdram 2.36.0-4 | yes, needs `local-overlay-store` |
| nixsuper 2.35.0pre-b327961 | yes, needs `local-overlay-store` |

## doc (nix 2.35.6+jobserver (live), determinate 3.24.5-main.59ec5e4)

# Examples

* Run the daemon:

  ```console
  # nix store roots-daemon
  ```

# Description

This command runs a daemon that serves garbage collector roots from a Unix domain socket.
It is not required in all Nix installations, but is useful when the main Nix daemon
is not running as root and therefore cannot find runtime roots by scanning `/proc`.

When the garbage collector runs with [`use-roots-daemon`](https://nix.dev/manual/nix/latest/store/types/local-store.html#store-local-store-use-roots-daemon)
enabled, it connects to this daemon to discover additional roots that should not be collected.

The daemon listens on [`<state-dir>`](https://nix.dev/manual/nix/latest/store/types/local-store.html#store-local-store-state)`/gc-roots-socket/socket` (typically `/nix/var/nix/gc-roots-socket/socket`).

# Protocol

The protocol is simple.
For each client-initiated Unix socket connection, the server:

1. Sends zero or more [store paths](https://nix.dev/manual/nix/latest/store/store-path.html) as NUL-terminated (`\0`) strings.
2. Closes the connection.

Example (with `\0` shown as newlines for clarity):
```
/nix/store/s66mzxpvicwk07gjbjfw9izjfa797vsw-hello-2.12.1
/nix/store/fvpr7x8l3illdnziggvkhdpf6vikg65w-git-2.44.0
```

# Security

No information is provided as to which processes are opening which store paths.
While only the main Nix daemon needs to use this daemon, any user able to talk to the main Nix daemon can already obtain the same information with [`nix-store --gc --print-roots`](https://nix.dev/manual/nix/latest/command-ref/nix-store/gc.html).

Therefore, restricting this daemon to only accept the Nix daemon as a client is, while recommended for defense-in-depth reasons, strictly speaking not reducing what information can be extracted versus merely restricting this daemon to accept connections from any [allowed user](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-allowed-users).

# Systemd socket activation

`nix store roots-daemon` supports systemd socket-based activation, [just like `nix daemon`](https://nix.dev/manual/nix/latest/command-ref/new-cli/nix3-daemon.html#systemd-socket-activation).

## doc (nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4)

# Examples

* Run the daemon:

  ```console
  # nix store roots-daemon
  ```

# Description

This command runs a daemon that serves garbage collector roots from a Unix domain socket.
It is not required in all Nix installations, but is useful when the main Nix daemon
is not running as root and therefore cannot find runtime roots by scanning `/proc`.

When the garbage collector runs with [`use-roots-daemon`](https://nix.dev/manual/nix/latest/store/types/local-store.html#store-local-store-use-roots-daemon)
enabled, it connects to this daemon to discover additional roots that should not be collected.

The daemon listens on [`<state-dir>`](https://nix.dev/manual/nix/latest/store/types/local-store.html#store-local-store-state)`/gc-roots-socket/socket` (typically `/nix/var/nix/gc-roots-socket/socket`).

# Protocol

The protocol is simple.
For each client-initiated Unix socket connection, the server:

1. Sends zero or more [store paths](https://nix.dev/manual/nix/latest/store/store-path.html) as NUL-terminated (`\0`) strings.
2. Closes the connection.

Example (with `\0` shown as newlines for clarity):
```
/nix/store/687659ychf9w7hg2k66wy3rzb64qch01-hello-2.12.1
/nix/store/fvpr7x8l3illdnziggvkhdpf6vikg65w-git-2.44.0
```

# Security

No information is provided as to which processes are opening which store paths.
While only the main Nix daemon needs to use this daemon, any user able to talk to the main Nix daemon can already obtain the same information with [`nix-store --gc --print-roots`](https://nix.dev/manual/nix/latest/command-ref/nix-store/gc.html).

Therefore, restricting this daemon to only accept the Nix daemon as a client is, while recommended for defense-in-depth reasons, strictly speaking not reducing what information can be extracted versus merely restricting this daemon to accept connections from any [allowed user](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-allowed-users).

# Systemd socket activation

`nix store roots-daemon` supports systemd socket-based activation, [just like `nix daemon`](https://nix.dev/manual/nix/latest/command-ref/new-cli/nix3-daemon.html#systemd-socket-activation).

## doc (nixsuper 2.35.0pre-b327961)

# Examples

* Run the daemon:

  ```console
  # nix store roots-daemon
  ```

# Description

This command runs a daemon that serves garbage collector roots from a Unix domain socket.
It is not required in all Nix installations, but is useful when the main Nix daemon
is not running as root and therefore cannot find runtime roots by scanning `/proc`.

When the garbage collector runs with [`use-roots-daemon`](https://nix.dev/manual/nix/latest/store/types/local-store.html#store-experimental-option-use-roots-daemon)
enabled, it connects to this daemon to discover additional roots that should not be collected.

The daemon listens on [`<state-dir>`](https://nix.dev/manual/nix/latest/store/types/local-store.html#store-option-state)`/gc-roots-socket/socket` (typically `/nix/var/nix/gc-roots-socket/socket`).

# Protocol

The protocol is simple.
For each client-initiated Unix socket connection, the server:

1. Sends zero or more [store paths](https://nix.dev/manual/nix/latest/store/store-path.html) as NUL-terminated (`\0`) strings.
2. Closes the connection.

Example (with `\0` shown as newlines for clarity):
```
/nix/store/s66mzxpvicwk07gjbjfw9izjfa797vsw-hello-2.12.1
/nix/store/fvpr7x8l3illdnziggvkhdpf6vikg65w-git-2.44.0
```

# Security

No information is provided as to which processes are opening which store paths.
While only the main Nix daemon needs to use this daemon, any user able to talk to the main Nix daemon can already obtain the same information with [`nix-store --gc --print-roots`](https://nix.dev/manual/nix/latest/command-ref/nix-store/gc.html).

Therefore, restricting this daemon to only accept the Nix daemon as a client is, while recommended for defense-in-depth reasons, strictly speaking not reducing what information can be extracted versus merely restricting this daemon to accept connections from any [allowed user](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-allowed-users).

# Systemd socket activation

`nix store roots-daemon` supports systemd socket-based activation, [just like `nix-daemon`](https://nix.dev/manual/nix/latest/command-ref/nix-daemon.html#systemd-socket-activation).
