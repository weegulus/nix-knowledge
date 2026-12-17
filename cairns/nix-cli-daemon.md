+++
name = "nix-cli-daemon"
description = "nix daemon -- daemon to perform store operations on behalf of non-root clients"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-daemon"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix daemon

`nix daemon `

daemon to perform store operations on behalf of non-root clients

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes, needs `nix-command` |
| nix 2.36.0 | yes, needs `nix-command` |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes, needs `nix-command` |
| lix 2.96.0 | yes, needs `nix-command` |
| manix 2.37.0pre-5cc4538 | yes, needs `nix-command` |
| nixdram 2.36.0-4 | yes, needs `nix-command` |
| nixsuper 2.35.0pre-b327961 | yes, needs `nix-command` |

## flags

- `--default-trust`  (needs `daemon-trust-override`): Use Nix's default trust. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--force-trusted`  (needs `daemon-trust-override`): Force the daemon to trust connecting clients. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--force-untrusted`  (needs `daemon-trust-override`): Force the daemon to not trust connecting clients. The connection is processed by the receiving daemon before forwarding commands. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--process-ops`  (needs `mounted-ssh-store`): Forces the daemon to process received commands itself rather than forwarding the commands straight to the remote store. This is useful for the `mounted-ssh://` store where some actions need to be performed on the remote end but as connected user, and not as the user of the underlying daemon on the remote end. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--socket-path` *path*: Path to the daemon's UNIX socket. Overrides `NIX_DAEMON_SOCKET_PATH` and the default. Incompatible with `--stdio`. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--stdio` : Attach to standard I/O, instead of using UNIX socket(s).

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* Run the daemon:

  ```console
  # nix daemon
  ```

* Run the daemon and listen on standard I/O instead of binding to a UNIX socket:

  ```console
  # nix daemon --stdio
  ```

* Run the daemon and force all connections to be trusted:

  ```console
  # nix daemon --force-trusted
  ```

* Run the daemon and force all connections to be untrusted:

  ```console
  # nix daemon --force-untrusted
  ```

* Run the daemon, listen on standard I/O, and force all connections to use Nix's default trust:

  ```console
  # nix daemon --stdio --default-trust
  ```

# Description

This command runs the Nix daemon, which is a required component in
multi-user Nix installations. It runs build tasks and other
operations on the Nix store on behalf of non-root users. Usually you
don't run the daemon directly; instead it's managed by a service
management framework such as `systemd` on Linux, or `launchctl` on Darwin.

Note that this daemon does not fork into the background.

# Socket path

Unless `--stdio` is used, the daemon listens on a Unix domain socket.
The socket path is determined similarly as for the [Local Daemon Store](https://nix.dev/manual/nix/latest/store/types/local-daemon-store.html):

1. The `--socket-path` flag, if passed.

2. The [`NIX_DAEMON_SOCKET_PATH`] environment variable, if set.

3. Otherwise, `daemon-socket/socket` within the store's state directory.
   The [Local Store], [Local Daemon Store], and [Experimental SSH Store with filesystem mounted] each have their own per-store state directory.
   For other store types, the global [`NIX_STATE_DIR`] is used.

[`NIX_DAEMON_SOCKET_PATH`]: https://nix.dev/manual/nix/latest/command-ref/env-common.html#env-NIX_DAEMON_SOCKET_PATH
[`NIX_STATE_DIR`]: https://nix.dev/manual/nix/latest/command-ref/env-common.html#env-NIX_STATE_DIR
[Local Store]: https://nix.dev/manual/nix/latest/store/types/local-store.html
[Local Daemon Store]: https://nix.dev/manual/nix/latest/store/types/local-daemon-store.html
[Experimental SSH Store with filesystem mounted]: https://nix.dev/manual/nix/latest/store/types/experimental-ssh-store-with-filesystem-mounted.html

# Systemd socket activation

`nix daemon` supports systemd socket-based activation using the
`nix-daemon.socket` unit in the Nix distribution. It supports
listening on multiple addresses; for example, the following stanza in
`nix-daemon.socket` makes the daemon listen on two Unix domain
sockets:

```
[Socket]
ListenStream=/nix/var/nix/daemon-socket/socket
ListenStream=/nix/var/nix/daemon-socket/socket-2
```

## doc (determinate 3.24.5-main.59ec5e4)

# Examples

* Run the daemon:

  ```console
  # nix daemon
  ```

* Run the daemon and listen on standard I/O instead of binding to a UNIX socket:

  ```console
  # nix daemon --stdio
  ```

* Run the daemon and force all connections to be trusted:

  ```console
  # nix daemon --force-trusted
  ```

* Run the daemon and force all connections to be untrusted:

  ```console
  # nix daemon --force-untrusted
  ```

* Run the daemon, listen on standard I/O, and force all connections to use Nix's default trust:

  ```console
  # nix daemon --stdio --default-trust
  ```

# Description

This command runs the Nix daemon, which is a required component in
multi-user Nix installations. It runs build tasks and other
operations on the Nix store on behalf of non-root users. Usually you
don't run the daemon directly; instead it's managed by a service
management framework such as `systemd` on Linux, or `launchctl` on Darwin.

Note that this daemon does not fork into the background.

# Socket path

Unless `--stdio` is used, the daemon listens on a Unix domain socket.
The socket path is determined similarly as for the [Local Daemon Store](@docroot@/store/types/local-daemon-store.md):

1. The `--socket-path` flag, if passed.

2. The [`NIX_DAEMON_SOCKET_PATH`] environment variable, if set.

3. Otherwise, `daemon-socket/socket` within the store's state directory.
   The [Local Store], [Local Daemon Store], and [Experimental SSH Store with filesystem mounted] each have their own per-store state directory.
   For other store types, the global [`NIX_STATE_DIR`] is used.

[`NIX_DAEMON_SOCKET_PATH`]: @docroot@/command-ref/env-common.md#env-NIX_DAEMON_SOCKET_PATH
[`NIX_STATE_DIR`]: @docroot@/command-ref/env-common.md#env-NIX_STATE_DIR
[Local Store]: @docroot@/store/types/local-store.md
[Local Daemon Store]: @docroot@/store/types/local-daemon-store.md
[Experimental SSH Store with filesystem mounted]: @docroot@/store/types/experimental-ssh-store-with-filesystem-mounted.md

# Systemd socket activation

`nix daemon` supports systemd socket-based activation using the
`nix-daemon.socket` unit in the Nix distribution. It supports
listening on multiple addresses; for example, the following stanza in
`nix-daemon.socket` makes the daemon listen on two Unix domain
sockets:

```
[Socket]
ListenStream=/nix/var/nix/daemon-socket/socket
ListenStream=/nix/var/nix/daemon-socket/socket-2
```

## doc (lix 2.95.4)

# Examples

* Run the daemon:

  ```console
  # nix daemon
  ```

* Run the daemon and listen on standard I/O instead of binding to a UNIX socket:

  ```console
  # nix daemon --stdio
  ```

* Run the daemon and force all connections to be trusted:

  ```console
  # nix daemon --force-trusted
  ```

* Run the daemon and force all connections to be untrusted:

  ```console
  # nix daemon --force-untrusted
  ```

* Run the daemon, listen on standard I/O, and force all connections to use Nix's default trust:

  ```console
  # nix daemon --stdio --default-trust
  ```

# Description

This command runs the Nix daemon, which is a required component in
multi-user Nix installations. It runs build tasks and other
operations on the Nix store on behalf of non-root users. Usually you
don't run the daemon directly; instead it's managed by a service
management framework such as `systemd` on Linux, or `launchctl` on Darwin.

Note that this daemon does not fork into the background.

## doc (lix 2.96.0)

# Examples

* Run the daemon:

  ```console
  # nix daemon
  ```

* Run the daemon and listen on standard I/O instead of binding to a UNIX socket:

  ```console
  # nix daemon --stdio
  ```

# Description

This command runs the Nix daemon, which is a required component in
multi-user Nix installations. It runs build tasks and other
operations on the Nix store on behalf of non-root users. Usually you
don't run the daemon directly; instead it's managed by a service
management framework such as `systemd` on Linux, or `launchctl` on Darwin.

Note that this daemon does not fork into the background.

## doc (manix 2.37.0pre-5cc4538)

# Examples

* Run the daemon:

  ```console
  # nix daemon
  ```

* Run the daemon and listen on standard I/O instead of binding to a UNIX socket:

  ```console
  # nix daemon --stdio
  ```

* Run the daemon and force all connections to be trusted:

  ```console
  # nix daemon --force-trusted
  ```

* Run the daemon and force all connections to be untrusted:

  ```console
  # nix daemon --force-untrusted
  ```

* Run the daemon, listen on standard I/O, and force all connections to use Nix's default trust:

  ```console
  # nix daemon --stdio --default-trust
  ```

# Description

This command runs the Nix daemon, which is a required component in
multi-user Nix installations. It runs build tasks and other
operations on the Nix store on behalf of non-root users. Usually you
don't run the daemon directly; instead it's managed by a service
management framework such as `systemd` on Linux, or `launchctl` on Darwin.

Note that this daemon does not fork into the background.

# Socket path

Unless `--stdio` is used, the daemon listens on a Unix domain socket.
The socket path is determined similarly as for the [Local Daemon Store](https://nix.dev/manual/nix/latest/store/types/local-daemon-store.html):

1. The `--socket-path` flag, if passed.

2. The [`NIX_DAEMON_SOCKET_PATH`] environment variable, if set.

3. Otherwise, `daemon-socket/socket` within the store's state directory.
   The [Local Store], [Local Daemon Store], and [Experimental SSH Store with filesystem mounted] each have their own per-store state directory.
   For other store types, the global [`NIX_STATE_DIR`] is used.

[`NIX_DAEMON_SOCKET_PATH`]: https://nix.dev/manual/nix/latest/command-ref/env-common.html#env-NIX_DAEMON_SOCKET_PATH
[`NIX_STATE_DIR`]: https://nix.dev/manual/nix/latest/command-ref/env-common.html#env-NIX_STATE_DIR
[Local Store]: https://nix.dev/manual/nix/latest/store/types/local-store.html
[Local Daemon Store]: https://nix.dev/manual/nix/latest/store/types/local-daemon-store.html
[Experimental SSH Store with filesystem mounted]: https://nix.dev/manual/nix/latest/store/types/experimental-ssh-store-with-filesystem-mounted.html

# Systemd socket activation

`nix daemon` supports systemd socket-based activation using the
`nix-daemon.socket` unit in the Nix distribution. It supports
listening on multiple addresses; for example, the following stanza in
`nix-daemon.socket` makes the daemon listen on two Unix domain
sockets:

```
[Socket]
ListenStream=/nix/var/nix/daemon-socket/socket
ListenStream=/nix/var/nix/daemon-socket/socket-2
```

If the socket unit is named differently, e.g. `nix-daemon-ci.socket`,
you should set `FileDescriptorName=nix-daemon.socket` option to help nix identify the
file descriptors that should be listened on.
