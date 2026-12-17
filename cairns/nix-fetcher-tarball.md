+++
name = "nix-fetcher-tarball"
description = "fetchTree / flake ref type tarball"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-fetcher", "fetcher-tarball"]
related = ["nix-reference", "nix-builtin-fetchtree"]
status = "active"
verified = "2026-12-08"
+++

# fetcher type: tarball

`builtins.fetchTree { type = "tarball"; ... }` and the `tarball:` flake ref scheme.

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
- `url` (String, required): > **Example**
>
> ```nix
> fetchTree {
>   type = "tarball";
>   url = "https://github.com/NixOS/nixpkgs/tarball/nixpkgs-23.11";
> }
> ```

## attributes (nix 2.36.0)

- `lastModified` (String, required): 
- `name` (String, required): 
- `narHash` (String, required): 
- `rev` (String, required): 
- `revCount` (String, required): 
- `unpack` (String, required): 
- `url` (String, required): > **Example**
>
> ```nix
> fetchTree {
>   type = "tarball";
>   url = "https://github.com/NixOS/nixpkgs/tarball/nixpkgs-23.11";
> }
> ```

## attributes (determinate 3.24.5-main.59ec5e4)

- `lastModified` (String, required): 
- `name` (String, required): 
- `narHash` (String, required): 
- `rev` (String, required): 
- `revCount` (String, required): 
- `unpack` (String, required): 
- `url` (String, required): > **Example**
>
> ```nix
> fetchTree {
>   type = "tarball";
>   url = "https://github.com/NixOS/nixpkgs/tarball/nixpkgs-23.11";
> }
> ```

## attributes (manix 2.37.0pre-5cc4538)

- `lastModified` (String, required): 
- `name` (String, required): 
- `narHash` (String, required): 
- `rev` (String, required): 
- `revCount` (String, required): 
- `unpack` (String, required): 
- `url` (String, required): > **Example**
>
> ```nix
> fetchTree {
>   type = "tarball";
>   url = "https://github.com/NixOS/nixpkgs/tarball/nixpkgs-23.11";
> }
> ```

## attributes (nixdram 2.36.0-4)

- `lastModified` (String, required): 
- `name` (String, required): 
- `narHash` (String, required): 
- `rev` (String, required): 
- `revCount` (String, required): 
- `unpack` (String, required): 
- `url` (String, required): > **Example**
>
> ```nix
> fetchTree {
>   type = "tarball";
>   url = "https://github.com/NixOS/nixpkgs/tarball/nixpkgs-23.11";
> }
> ```

## attributes (nixsuper 2.35.0pre-b327961)

- `lastModified` (String, required): 
- `name` (String, required): 
- `narHash` (String, required): 
- `rev` (String, required): 
- `revCount` (String, required): 
- `unpack` (String, required): 
- `url` (String, required): > **Example**
>
> ```nix
> fetchTree {
>   type = "tarball";
>   url = "https://github.com/NixOS/nixpkgs/tarball/nixpkgs-23.11";
> }
> ```
