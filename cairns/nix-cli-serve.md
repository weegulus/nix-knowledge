+++
name = "nix-cli-serve"
description = "nix serve -- serve a Nix store as a HTTP binary cache"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-serve"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix serve

`nix serve `

serve a Nix store as a HTTP binary cache

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | no |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | no |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | no |

## flags

- `--listen-address` *address*: IP address to listen on (default: `127.0.0.1`). Use `0.0.0.0` or `::` to listen on all interfaces.
- `--port` / `-p` *port*: Port to listen on (default: 8080). Use 0 to dynamically allocate a free port.
- `--port-file` *path*: Write the bound port number to this file.
- `--priority` *priority*: Priority of this cache (overrides the store's default).

## doc (determinate 3.24.5-main.59ec5e4)

# Examples

* Serve the local Nix store on the default port (8080), listening on localhost only:

  ```console
  # nix serve
  Listening on http://127.0.0.1:8080/
  ```

* Serve the local store on all interfaces, on port 9000:

  ```console
  # nix serve --listen-address 0.0.0.0 --port 9000
  ```

  On another machine, you can then use this server as a substituter:

  ```console
  # nix copy --from http://other-host:8080 /nix/store/...-hello-2.12.1
  ```

* Serve a chroot store as a binary cache:

  ```console
  # nix serve --store /tmp/my-store
  ```

# Description

`nix serve` runs an HTTP server that exposes a Nix store as a [binary
cache](@docroot@/glossary.md#gloss-binary-cache). Clients can fetch
store paths from this server by adding its URL to their list of
[substituters](@docroot@/command-ref/conf-file.md#conf-substituters).

NARs are served uncompressed.

> **Note**
>
> `nix serve` only handles `GET` and `HEAD` requests; it cannot be
> used to upload paths to the store. It also does not implement
> authentication or TLS — if you want to expose it to the public
> internet, run it behind a reverse proxy such as nginx.

To shut down the server, send it a `SIGINT` signal.
