+++
name = "nix-fetcher-file"
description = "fetchTree / flake ref type file"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-fetcher", "fetcher-file"]
related = ["nix-reference", "nix-builtin-fetchtree"]
status = "active"
verified = "2026-12-08"
+++

# fetcher type: file

`builtins.fetchTree { type = "file"; ... }` and the `file:` flake ref scheme.

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | not dumped |
| lix 2.96.0 | not dumped |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## attributes (nix 2.35.6+jobserver (live))

- `lastModified` (String, required): 
- `name` (String, required): 
- `narHash` (String, required): 
- `rev` (String, required): 
- `revCount` (String, required): 
- `unpack` (String, required): 
- `url` (String, required): Supported protocols:

- `https`

  > **Example**
  >
  > ```nix
  > fetchTree {
  >   type = "file";
  >   url = "https://example.com/index.html";
  > }
  > ```

- `http`

  Insecure HTTP transfer for legacy sources.

  > **Warning**
  >
  > HTTP performs no encryption or authentication.
  > Use a `narHash` known in advance to ensure the output has expected contents.

- `file`

  A file on the local file system.

  > **Example**
  >
  > ```nix
  > fetchTree {
  >   type = "file";
  >   url = "file:///home/eelco/nix/README.md";
  > }
  > ```

## attributes (nix 2.36.0)

- `lastModified` (String, required): 
- `name` (String, required): 
- `narHash` (String, required): 
- `rev` (String, required): 
- `revCount` (String, required): 
- `unpack` (String, required): 
- `url` (String, required): Supported protocols:

- `https`

  > **Example**
  >
  > ```nix
  > fetchTree {
  >   type = "file";
  >   url = "https://example.com/index.html";
  > }
  > ```

- `http`

  Insecure HTTP transfer for legacy sources.

  > **Warning**
  >
  > HTTP performs no encryption or authentication.
  > Use a `narHash` known in advance to ensure the output has expected contents.

- `file`

  A file on the local file system.

  > **Example**
  >
  > ```nix
  > fetchTree {
  >   type = "file";
  >   url = "file:///home/eelco/nix/README.md";
  > }
  > ```

## attributes (determinate 3.24.5-main.59ec5e4)

- `lastModified` (String, required): 
- `name` (String, required): 
- `narHash` (String, required): 
- `rev` (String, required): 
- `revCount` (String, required): 
- `unpack` (String, required): 
- `url` (String, required): Supported protocols:

- `https`

  > **Example**
  >
  > ```nix
  > fetchTree {
  >   type = "file";
  >   url = "https://example.com/index.html";
  > }
  > ```

- `http`

  Insecure HTTP transfer for legacy sources.

  > **Warning**
  >
  > HTTP performs no encryption or authentication.
  > Use a `narHash` known in advance to ensure the output has expected contents.

- `file`

  A file on the local file system.

  > **Example**
  >
  > ```nix
  > fetchTree {
  >   type = "file";
  >   url = "file:///home/eelco/nix/README.md";
  > }
  > ```

## attributes (manix 2.37.0pre-5cc4538)

- `lastModified` (String, required): 
- `name` (String, required): 
- `narHash` (String, required): 
- `rev` (String, required): 
- `revCount` (String, required): 
- `unpack` (String, required): 
- `url` (String, required): Supported protocols:

- `https`

  > **Example**
  >
  > ```nix
  > fetchTree {
  >   type = "file";
  >   url = "https://example.com/index.html";
  > }
  > ```

- `http`

  Insecure HTTP transfer for legacy sources.

  > **Warning**
  >
  > HTTP performs no encryption or authentication.
  > Use a `narHash` known in advance to ensure the output has expected contents.

- `file`

  A file on the local file system.

  > **Example**
  >
  > ```nix
  > fetchTree {
  >   type = "file";
  >   url = "file:///home/eelco/nix/README.md";
  > }
  > ```

## attributes (nixdram 2.36.0-4)

- `lastModified` (String, required): 
- `name` (String, required): 
- `narHash` (String, required): 
- `rev` (String, required): 
- `revCount` (String, required): 
- `unpack` (String, required): 
- `url` (String, required): Supported protocols:

- `https`

  > **Example**
  >
  > ```nix
  > fetchTree {
  >   type = "file";
  >   url = "https://example.com/index.html";
  > }
  > ```

- `http`

  Insecure HTTP transfer for legacy sources.

  > **Warning**
  >
  > HTTP performs no encryption or authentication.
  > Use a `narHash` known in advance to ensure the output has expected contents.

- `file`

  A file on the local file system.

  > **Example**
  >
  > ```nix
  > fetchTree {
  >   type = "file";
  >   url = "file:///home/eelco/nix/README.md";
  > }
  > ```

## attributes (nixsuper 2.35.0pre-b327961)

- `lastModified` (String, required): 
- `name` (String, required): 
- `narHash` (String, required): 
- `rev` (String, required): 
- `revCount` (String, required): 
- `unpack` (String, required): 
- `url` (String, required): Supported protocols:

- `https`

  > **Example**
  >
  > ```nix
  > fetchTree {
  >   type = "file";
  >   url = "https://example.com/index.html";
  > }
  > ```

- `http`

  Insecure HTTP transfer for legacy sources.

  > **Warning**
  >
  > HTTP performs no encryption or authentication.
  > Use a `narHash` known in advance to ensure the output has expected contents.

- `file`

  A file on the local file system.

  > **Example**
  >
  > ```nix
  > fetchTree {
  >   type = "file";
  >   url = "file:///home/eelco/nix/README.md";
  > }
  > ```
