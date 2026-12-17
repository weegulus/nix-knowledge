+++
name = "nix-fetcher-git"
description = "fetchTree / flake ref type git"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-fetcher", "fetcher-git"]
related = ["nix-reference", "nix-builtin-fetchtree"]
status = "active"
verified = "2026-12-08"
+++

# fetcher type: git

`builtins.fetchTree { type = "git"; ... }` and the `git:` flake ref scheme.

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

- `allRefs` (Bool, optional): By default, this has no effect. This becomes relevant only once `shallow` cloning is disabled.

Whether to fetch all references (eg. branches and tags) of the repository.
With this argument being true, it's possible to load a `rev` from *any* `ref`.
(Without setting this option, only `rev`s from the specified `ref` are supported).

Default: `false`
- `dirtyRev` (String, required): 
- `dirtyShortRev` (String, required): 
- `exportIgnore` (String, required): 
- `keytype` (String, required): 
- `lastModified` (Integer, optional): Unix timestamp of the fetched commit.

If set, pass through the value to the output attribute set.
Otherwise, generated from the fetched Git tree.
- `lfs` (Bool, optional): Fetch any [Git LFS](https://git-lfs.com/) files.

Default: `false`
- `name` (String, required): 
- `narHash` (String, required): 
- `publicKey` (String, required): 
- `publicKeys` (String, required): 
- `ref` (String, optional): By default, this has no effect. This becomes relevant only once `shallow` cloning is disabled.

A [Git reference](https://git-scm.com/book/en/v2/Git-Internals-Git-References), such as a branch or tag name.

Default: `"HEAD"`
- `rev` (String, optional): A Git revision; a commit hash.

Default: the tip of `ref`
- `revCount` (Integer, optional): Number of revisions in the history of the Git repository before the fetched commit.

If set, pass through the value to the output attribute set.
Otherwise, generated from the fetched Git tree.
- `shallow` (Bool, optional): Make a shallow clone when fetching the Git tree.
When this is enabled, the options `ref` and `allRefs` have no effect anymore.

Default: `true`
- `submodules` (Bool, optional): Also fetch submodules if available.

Default: `false`
- `url` (String, required): The URL formats supported are the same as for Git itself.

> **Example**
>
> ```nix
> fetchTree {
>   type = "git";
>   url = "git@github.com:NixOS/nixpkgs.git";
> }
> ```

> **Note**
>
> If the URL points to a local directory, and no `ref` or `rev` is given, Nix only considers files added to the Git index, as listed by `git ls-files` but uses the *current file contents* of the Git working directory.
- `verifyCommit` (String, required): 

## attributes (nix 2.36.0)

- `allRefs` (Bool, optional): By default, this has no effect. This becomes relevant only once `shallow` cloning is disabled.

Whether to fetch all references (eg. branches and tags) of the repository.
With this argument being true, it's possible to load a `rev` from *any* `ref`.
(Without setting this option, only `rev`s from the specified `ref` are supported).

Default: `false`
- `dirtyRev` (String, required): 
- `dirtyShortRev` (String, required): 
- `exportIgnore` (String, required): 
- `keytype` (String, required): 
- `lastModified` (Integer, optional): Unix timestamp of the fetched commit.

If set, pass through the value to the output attribute set.
Otherwise, generated from the fetched Git tree.
- `lfs` (Bool, optional): Fetch any [Git LFS](https://git-lfs.com/) files.

Default: `false`
- `name` (String, required): 
- `narHash` (String, required): 
- `publicKey` (String, required): 
- `publicKeys` (String, required): 
- `ref` (String, optional): By default, this has no effect. This becomes relevant only once `shallow` cloning is disabled.

A [Git reference](https://git-scm.com/book/en/v2/Git-Internals-Git-References), such as a branch or tag name.

Default: `"HEAD"`
- `rev` (String, optional): A Git revision; a commit hash.

Default: the tip of `ref`
- `revCount` (Integer, optional): Number of revisions in the history of the Git repository before the fetched commit.

If set, pass through the value to the output attribute set.
Otherwise, generated from the fetched Git tree.
- `shallow` (Bool, optional): Make a shallow clone when fetching the Git tree.
When this is enabled, the options `ref` and `allRefs` have no effect anymore.

Default: `true`
- `submodules` (Bool, optional): Also fetch submodules if available.

Default: `false`
- `url` (String, required): The URL formats supported are the same as for Git itself.

> **Example**
>
> ```nix
> fetchTree {
>   type = "git";
>   url = "git@github.com:NixOS/nixpkgs.git";
> }
> ```

> **Note**
>
> If the URL points to a local directory, and no `ref` or `rev` is given, Nix only considers files added to the Git index, as listed by `git ls-files` but uses the *current file contents* of the Git working directory.
- `verifyCommit` (String, required): 

## attributes (determinate 3.24.5-main.59ec5e4)

- `allRefs` (Bool, optional): Whether to fetch all references (eg. branches and tags) of the repository.
With this argument being true, it's possible to load a `rev` from *any* `ref`.
(Without setting this option, only `rev`s from the specified `ref` are supported).

Default: `false`
- `dirtyRev` (String, required): 
- `dirtyShortRev` (String, required): 
- `exportIgnore` (String, required): 
- `keytype` (String, required): 
- `lastModified` (Integer, optional): Unix timestamp of the fetched commit.

If set, pass through the value to the output attribute set.
Otherwise, generated from the fetched Git tree.
- `lfs` (Bool, optional): Fetch any [Git LFS](https://git-lfs.com/) files.

Default: `false`
- `name` (String, required): 
- `narHash` (String, required): 
- `publicKey` (String, required): 
- `publicKeys` (String, required): 
- `ref` (String, optional): A [Git reference](https://git-scm.com/book/en/v2/Git-Internals-Git-References), such as a branch or tag name.

Default: `"HEAD"`
- `rev` (String, optional): A Git revision; a commit hash.

Default: the tip of `ref`
- `revCount` (Integer, optional): Number of revisions in the history of the Git repository before the fetched commit.

If set, pass through the value to the output attribute set.
Otherwise, generated from the fetched Git tree.
- `shallow` (Bool, optional): Make a shallow clone when fetching the Git tree.
This is faster, but `revCount` isn't computed.
Even if this is disabled, Nix makes a shallow clone if `revCount` is already known (e.g. when fetching a locked input).

Default: `false`
- `submodules` (Bool, optional): Also fetch submodules if available.

Default: `false`
- `url` (String, required): The URL formats supported are the same as for Git itself.

> **Example**
>
> ```nix
> fetchTree {
>   type = "git";
>   url = "git@github.com:NixOS/nixpkgs.git";
> }
> ```

> **Note**
>
> If the URL points to a local directory, and no `ref` or `rev` is given, Nix only considers files added to the Git index, as listed by `git ls-files` but uses the *current file contents* of the Git working directory.
- `verifyCommit` (String, required): 

## attributes (manix 2.37.0pre-5cc4538)

- `allRefs` (Bool, optional): By default, this has no effect. This becomes relevant only once `shallow` cloning is disabled.

Whether to fetch all references (eg. branches and tags) of the repository.
With this argument being true, it's possible to load a `rev` from *any* `ref`.
(Without setting this option, only `rev`s from the specified `ref` are supported).

Default: `false`
- `dirtyRev` (String, required): 
- `dirtyShortRev` (String, required): 
- `exportIgnore` (String, required): 
- `keytype` (String, required): 
- `lastModified` (Integer, optional): Unix timestamp of the fetched commit.

If set, pass through the value to the output attribute set.
Otherwise, generated from the fetched Git tree.
- `lfs` (Bool, optional): Fetch any [Git LFS](https://git-lfs.com/) files.

Default: `false`
- `name` (String, required): 
- `narHash` (String, required): 
- `publicKey` (String, required): 
- `publicKeys` (String, required): 
- `ref` (String, optional): By default, this has no effect. This becomes relevant only once `shallow` cloning is disabled.

A [Git reference](https://git-scm.com/book/en/v2/Git-Internals-Git-References), such as a branch or tag name.

Default: `"HEAD"`
- `rev` (String, optional): A Git revision; a commit hash.

Default: the tip of `ref`
- `revCount` (Integer, optional): Number of revisions in the history of the Git repository before the fetched commit.

If set, pass through the value to the output attribute set.
Otherwise, generated from the fetched Git tree.
- `shallow` (Bool, optional): Make a shallow clone when fetching the Git tree.
When this is enabled, the options `ref` and `allRefs` have no effect anymore.

Default: `true`
- `submodules` (Bool, optional): Also fetch submodules if available.

Default: `false`
- `url` (String, required): The URL formats supported are the same as for Git itself.

> **Example**
>
> ```nix
> fetchTree {
>   type = "git";
>   url = "git@github.com:NixOS/nixpkgs.git";
> }
> ```

> **Note**
>
> If the URL points to a local directory, and no `ref` or `rev` is given, Nix only considers files added to the Git index, as listed by `git ls-files` but uses the *current file contents* of the Git working directory.
- `verifyCommit` (String, required): 

## attributes (nixdram 2.36.0-4)

- `allRefs` (Bool, optional): By default, this has no effect. This becomes relevant only once `shallow` cloning is disabled.

Whether to fetch all references (eg. branches and tags) of the repository.
With this argument being true, it's possible to load a `rev` from *any* `ref`.
(Without setting this option, only `rev`s from the specified `ref` are supported).

Default: `false`
- `dirtyRev` (String, required): 
- `dirtyShortRev` (String, required): 
- `exportIgnore` (String, required): 
- `keytype` (String, required): 
- `lastModified` (Integer, optional): Unix timestamp of the fetched commit.

If set, pass through the value to the output attribute set.
Otherwise, generated from the fetched Git tree.
- `lfs` (Bool, optional): Fetch any [Git LFS](https://git-lfs.com/) files.

Default: `false`
- `name` (String, required): 
- `narHash` (String, required): 
- `publicKey` (String, required): 
- `publicKeys` (String, required): 
- `ref` (String, optional): By default, this has no effect. This becomes relevant only once `shallow` cloning is disabled.

A [Git reference](https://git-scm.com/book/en/v2/Git-Internals-Git-References), such as a branch or tag name.

Default: `"HEAD"`
- `rev` (String, optional): A Git revision; a commit hash.

Default: the tip of `ref`
- `revCount` (Integer, optional): Number of revisions in the history of the Git repository before the fetched commit.

If set, pass through the value to the output attribute set.
Otherwise, generated from the fetched Git tree.
- `shallow` (Bool, optional): Make a shallow clone when fetching the Git tree.
When this is enabled, the options `ref` and `allRefs` have no effect anymore.

Default: `true`
- `submodules` (Bool, optional): Also fetch submodules if available.

Default: `false`
- `url` (String, required): The URL formats supported are the same as for Git itself.

> **Example**
>
> ```nix
> fetchTree {
>   type = "git";
>   url = "git@github.com:NixOS/nixpkgs.git";
> }
> ```

> **Note**
>
> If the URL points to a local directory, and no `ref` or `rev` is given, Nix only considers files added to the Git index, as listed by `git ls-files` but uses the *current file contents* of the Git working directory.
- `verifyCommit` (String, required): 

## attributes (nixsuper 2.35.0pre-b327961)

- `allRefs` (Bool, optional): By default, this has no effect. This becomes relevant only once `shallow` cloning is disabled.

Whether to fetch all references (eg. branches and tags) of the repository.
With this argument being true, it's possible to load a `rev` from *any* `ref`.
(Without setting this option, only `rev`s from the specified `ref` are supported).

Default: `false`
- `dirtyRev` (String, required): 
- `dirtyShortRev` (String, required): 
- `exportIgnore` (String, required): 
- `keytype` (String, required): 
- `lastModified` (Integer, optional): Unix timestamp of the fetched commit.

If set, pass through the value to the output attribute set.
Otherwise, generated from the fetched Git tree.
- `lfs` (Bool, optional): Fetch any [Git LFS](https://git-lfs.com/) files.

Default: `false`
- `name` (String, required): 
- `narHash` (String, required): 
- `publicKey` (String, required): 
- `publicKeys` (String, required): 
- `ref` (String, optional): By default, this has no effect. This becomes relevant only once `shallow` cloning is disabled.

A [Git reference](https://git-scm.com/book/en/v2/Git-Internals-Git-References), such as a branch or tag name.

Default: `"HEAD"`
- `rev` (String, optional): A Git revision; a commit hash.

Default: the tip of `ref`
- `revCount` (Integer, optional): Number of revisions in the history of the Git repository before the fetched commit.

If set, pass through the value to the output attribute set.
Otherwise, generated from the fetched Git tree.
- `shallow` (Bool, optional): Make a shallow clone when fetching the Git tree.
When this is enabled, the options `ref` and `allRefs` have no effect anymore.

Default: `true`
- `submodules` (Bool, optional): Also fetch submodules if available.

Default: `false`
- `url` (String, required): The URL formats supported are the same as for Git itself.

> **Example**
>
> ```nix
> fetchTree {
>   type = "git";
>   url = "git@github.com:NixOS/nixpkgs.git";
> }
> ```

> **Note**
>
> If the URL points to a local directory, and no `ref` or `rev` is given, Nix only considers files added to the Git index, as listed by `git ls-files` but uses the *current file contents* of the Git working directory.
- `verifyCommit` (String, required):
