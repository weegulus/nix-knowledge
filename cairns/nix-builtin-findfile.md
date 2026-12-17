+++
name = "nix-builtin-findfile"
description = "builtins.findFile -- Find *lookup-path* in *search-path*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-findfile"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.findFile

`builtins.findFile search-path lookup-path` -- function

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

Find *lookup-path* in *search-path*.

[Lookup path](https://nix.dev/manual/nix/latest/language/constructs/lookup-path.html) expressions are [desugared](https://en.wikipedia.org/wiki/Syntactic_sugar) using this and [`builtins.nixPath`](#builtins-nixPath):

```nix
<nixpkgs>
```

is equivalent to:

```nix
builtins.findFile builtins.nixPath "nixpkgs"
```

A search path is represented as a list of [attribute sets](./types.md#type-attrs) with two attributes:
- `prefix` is a relative path.
- `path` denotes a file system location

Examples of search path attribute sets:

- ```
  {
    prefix = "";
    path = "/nix/var/nix/profiles/per-user/root/channels";
  }
  ```
- ```
  {
    prefix = "nixos-config";
    path = "/etc/nixos/configuration.nix";
  }
  ```
- ```
  {
    prefix = "nixpkgs";
    path = "https://github.com/NixOS/nixpkgs/tarballs/master";
  }
  ```
- ```
  {
    prefix = "nixpkgs";
    path = "channel:nixpkgs-unstable";
  }
  ```
- ```
  {
    prefix = "flake-compat";
    path = "flake:github:edolstra/flake-compat";
  }
  ```

The lookup algorithm checks each entry until a match is found, returning a [path value](https://nix.dev/manual/nix/latest/language/types.html#type-path) of the match:

- If a prefix of `lookup-path` matches `prefix`, then the remainder of *lookup-path* (the "suffix") is searched for within the directory denoted by `path`.
  The contents of `path` may need to be downloaded at this point to look inside.

- If the suffix is found inside that directory, then the entry is a match.
  The combined absolute path of the directory (now downloaded if need be) and the suffix is returned.

> **Example**
>
> A *search-path* value
>
> ```
> [
>   {
>     prefix = "";
>     path = "/home/eelco/Dev";
>   }
>   {
>     prefix = "nixos-config";
>     path = "/etc/nixos";
>   }
> ]
> ```
>
> and a *lookup-path* value `"nixos-config"` causes Nix to try `/home/eelco/Dev/nixos-config` and `/etc/nixos` in that order and return the first path that exists.

If `path` starts with `http://` or `https://`, it is interpreted as the URL of a tarball to be downloaded and unpacked to a temporary location.
The tarball must consist of a single top-level directory.

The URLs of the tarballs from the official `nixos.org` channels can be abbreviated as `channel:<channel-name>`.
See [documentation on `nix-channel`](https://nix.dev/manual/nix/latest/command-ref/nix-channel.html) for details about channels.

> **Example**
>
> These two search path entries are equivalent:
>
> - ```
>   {
>     prefix = "nixpkgs";
>     path = "channel:nixpkgs-unstable";
>   }
>   ```
> - ```
>   {
>     prefix = "nixpkgs";
>     path = "https://channels.nixos.org/nixos-unstable/nixexprs.tar.xz";
>   }
>   ```

Search paths can also point to source trees using [flake URLs](https://nix.dev/manual/nix/latest/command-ref/new-cli/nix3-flake.html#url-like-syntax).


> **Example**
>
> The search path entry
>
> ```
> {
>   prefix = "nixpkgs";
>   path = "flake:nixpkgs";
> }
> ```
> specifies that the prefix `nixpkgs` shall refer to the source tree downloaded from the `nixpkgs` entry in the flake registry.
>
> Similarly
>
> ```
> {
>   prefix = "nixpkgs";
>   path = "flake:github:nixos/nixpkgs/nixos-22.05";
> }
> ```
>
> makes `<nixpkgs>` refer to a particular branch of the `NixOS/nixpkgs` repository on GitHub.

## doc (lix 2.95.4, lix 2.96.0)

Look up the given path with the given search path.

A search path is represented list of [attribute sets](./values.md#attribute-set) with two attributes, `prefix`, and `path`.
`prefix` is a relative path.
`path` denotes a file system location; the exact syntax depends on the command line interface.

Examples of search path attribute sets:

- ```
  {
    prefix = "nixos-config";
    path = "/etc/nixos/configuration.nix";
  }
  ```

- ```
  {
    prefix = "";
    path = "/nix/var/nix/profiles/per-user/root/channels";
  }
  ```

The lookup algorithm checks each entry until a match is found, returning a [path value](https://docs.lix.systems/manual/lix/stable/language/values.html#type-path) of the match.

This is the process for each entry:
If the lookup path matches `prefix`, then the remainder of the lookup path (the "suffix") is searched for within the directory denoted by `patch`.
Note that the `path` may need to be downloaded at this point to look inside.
If the suffix is found inside that directory, then the entry is a match;
the combined absolute path of the directory (now downloaded if need be) and the suffix is returned.

The syntax

```nix
<nixpkgs>
```

is equivalent to:

```nix
builtins.findFile builtins.nixPath "nixpkgs"
```

## noogle

https://noogle.dev/f/builtins/findFile/
