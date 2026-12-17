+++
name = "nix-builtin-fetchtree"
description = "builtins.fetchTree -- Fetch a file system tree or a plain file using one of the supported backends and return an attribute set with: - the resulting fixed-output store path - the corresponding NAR hash - backend-specifi..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-fetchtree"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.fetchTree

`builtins.fetchTree input` -- function

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | experimental, needs `fetch-tree` |
| nix 2.36.0 | experimental, needs `fetch-tree` |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | experimental, needs `flakes` |
| lix 2.96.0 | experimental, needs `flakes` |
| manix 2.37.0pre-5cc4538 | experimental, needs `fetch-tree` |
| nixdram 2.36.0-4 | experimental, needs `fetch-tree` |
| nixsuper 2.35.0pre-b327961 | experimental, needs `fetch-tree` |

## doc (nix 2.35.6+jobserver (live), nixsuper 2.35.0pre-b327961)

Fetch a file system tree or a plain file using one of the supported backends and return an attribute set with:

- the resulting fixed-output [store path](https://nix.dev/manual/nix/latest/store/store-path.html)
- the corresponding [NAR](https://nix.dev/manual/nix/latest/store/file-system-object/content-address.html#serial-nix-archive) hash
- backend-specific metadata (currently not documented). <!-- TODO: document output attributes -->

*input* must be an attribute set with the following attributes:

- `type` (String, required)

  One of the [supported source types](#source-types).
  This determines other required and allowed input attributes.

- `narHash` (String, optional)

  The `narHash` parameter can be used to substitute the source of the tree.
  It also allows for verification of tree contents that may not be provided by the underlying transfer mechanism.
  If `narHash` is set, the source is first looked up is the Nix store and [substituters](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-substituters), and only fetched if not available.

A subset of the output attributes of `fetchTree` can be re-used for subsequent calls to `fetchTree` to produce the same result again.
That is, `fetchTree` is idempotent.

Downloads are cached in `$XDG_CACHE_HOME/nix`.
The remote source is fetched from the network if both are true:
- A NAR hash is supplied and the corresponding store path is not [valid](https://nix.dev/manual/nix/latest/glossary.html#gloss-validity), that is, not available in the store

  > **Note**
  >
  > [Substituters](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-substituters) are not used in fetching.

- There is no cache entry or the cache entry is older than [`tarball-ttl`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-tarball-ttl)

## Source types

The following source types and associated input attributes are supported.

<!-- TODO: It would be soooo much more predictable to work with (and
document) if `fetchTree` was a curried call with the first parameter for
`type` or an attribute like `builtins.fetchTree.git`! -->


- `"file"`

  
  Place a plain file into the Nix store.
  This is similar to [`builtins.fetchurl`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-fetchurl)
  

  - `lastModified` (String, required)


  - `name` (String, required)


  - `narHash` (String, required)


  - `rev` (String, required)


  - `revCount` (String, required)


  - `unpack` (String, required)


  - `url` (String, required)

    
    Supported protocols:
    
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
    

- `"git"`

  
  Fetch a Git tree and copy it to the Nix store.
  This is similar to [`builtins.fetchGit`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-fetchGit).
  

  - `allRefs` (Bool, optional)

    
    By default, this has no effect. This becomes relevant only once `shallow` cloning is disabled.
    
    Whether to fetch all references (eg. branches and tags) of the repository.
    With this argument being true, it's possible to load a `rev` from *any* `ref`.
    (Without setting this option, only `rev`s from the specified `ref` are supported).
    
    Default: `false`
    

  - `dirtyRev` (String, required)


  - `dirtyShortRev` (String, required)


  - `exportIgnore` (String, required)


  - `keytype` (String, required)


  - `lastModified` (Integer, optional)

    
    Unix timestamp of the fetched commit.
    
    If set, pass through the value to the output attribute set.
    Otherwise, generated from the fetched Git tree.
    

  - `lfs` (Bool, optional)

    
    Fetch any [Git LFS](https://git-lfs.com/) files.
    
    Default: `false`
    

  - `name` (String, required)


  - `narHash` (String, required)


  - `publicKey` (String, required)


  - `publicKeys` (String, required)


  - `ref` (String, optional)

    
    By default, this has no effect. This becomes relevant only once `shallow` cloning is disabled.
    
    A [Git reference](https://git-scm.com/book/en/v2/Git-Internals-Git-References), such as a branch or tag name.
    
    Default: `"HEAD"`
    

  - `rev` (String, optional)

    
    A Git revision; a commit hash.
    
    Default: the tip of `ref`
    

  - `revCount` (Integer, optional)

    
    Number of revisions in the history of the Git repository before the fetched commit.
    
    If set, pass through the value to the output attribute set.
    Otherwise, generated from the fetched Git tree.
    

  - `shallow` (Bool, optional)

    
    Make a shallow clone when fetching the Git tree.
    When this is enabled, the options `ref` and `allRefs` have no effect anymore.
    
    Default: `true`
    

  - `submodules` (Bool, optional)

    
    Also fetch submodules if available.
    
    Default: `false`
    

  - `url` (String, required)

    
    The URL formats supported are the same as for Git itself.
    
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
    

  - `verifyCommit` (String, required)


- `"github"`


  - `host` (String, required)


  - `lastModified` (String, required)


  - `narHash` (String, required)


  - `owner` (String, required)


  - `ref` (String, required)


  - `repo` (String, required)


  - `rev` (String, required)


  - `treeHash` (String, required)


- `"gitlab"`


  - `host` (String, required)


  - `lastModified` (String, required)


  - `narHash` (String, required)


  - `owner` (String, required)


  - `ref` (String, required)


  - `repo` (String, required)


  - `rev` (String, required)


  - `treeHash` (String, required)


- `"hg"`


  - `name` (String, required)


  - `narHash` (String, required)


  - `ref` (String, required)


  - `rev` (String, required)


  - `revCount` (String, required)


  - `url` (String, required)


- `"indirect"`


  - `id` (String, required)


  - `narHash` (String, required)


  - `ref` (String, required)


  - `rev` (String, required)


- `"path"`


  - `lastModified` (String, required)


  - `narHash` (String, required)


  - `path` (String, required)


  - `rev` (String, required)


  - `revCount` (String, required)


- `"sourcehut"`


  - `host` (String, required)


  - `lastModified` (String, required)


  - `narHash` (String, required)


  - `owner` (String, required)


  - `ref` (String, required)


  - `repo` (String, required)


  - `rev` (String, required)


  - `treeHash` (String, required)


- `"tarball"`

  
  Download a tar archive and extract it into the Nix store.
  This has the same underlying implementation as [`builtins.fetchTarball`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-fetchTarball)
  

  - `lastModified` (String, required)


  - `name` (String, required)


  - `narHash` (String, required)


  - `rev` (String, required)


  - `revCount` (String, required)


  - `unpack` (String, required)


  - `url` (String, required)

    
    > **Example**
    >
    > ```nix
    > fetchTree {
    >   type = "tarball";
    >   url = "https://github.com/NixOS/nixpkgs/tarball/nixpkgs-23.11";
    > }
    > ```
    


 The following input types are still subject to change:

 - `"path"`
 - `"github"`
 - `"gitlab"`
 - `"sourcehut"`
 - `"mercurial"`

*input* can also be a [URL-like reference](https://nix.dev/manual/nix/latest/command-ref/new-cli/nix3-flake.html#flake-references).
The additional input types and the URL-like syntax requires the [`flakes` experimental feature](https://nix.dev/manual/nix/latest/development/experimental-features.html#xp-feature-flakes) to be enabled.

 > **Example**
 >
 > Fetch a GitHub repository using the attribute set representation:
 >
 > ```nix
 > builtins.fetchTree {
 >   type = "github";
 >   owner = "NixOS";
 >   repo = "nixpkgs";
 >   rev = "ae2e6b3958682513d28f7d633734571fb18285dd";
 > }
 > ```
 >
 > This evaluates to the following attribute set:
 >
 > ```nix
 > {
 >   lastModified = 1686503798;
 >   lastModifiedDate = "20230611171638";
 >   narHash = "sha256-rA9RqKP9OlBrgGCPvfd5HVAXDOy8k2SmPtB/ijShNXc=";
 >   outPath = "/nix/store/l5m6qlvfs9sdw14ja3qbzpglcjlb6j1x-source";
 >   rev = "ae2e6b3958682513d28f7d633734571fb18285dd";
 >   shortRev = "ae2e6b3";
 > }
 > ```

 > **Example**
 >
 > Fetch the same GitHub repository using the URL-like syntax:
 >
 >   ```nix
 >   builtins.fetchTree "github:NixOS/nixpkgs/ae2e6b3958682513d28f7d633734571fb18285dd"
 >   ```

## doc (nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4)

Fetch a file system tree or a plain file using one of the supported backends and return an attribute set with:

- the resulting fixed-output [store path](https://nix.dev/manual/nix/latest/store/store-path.html)
- the corresponding [NAR](https://nix.dev/manual/nix/latest/store/file-system-object/content-address.html#serial-nix-archive) hash
- backend-specific metadata (currently not documented). <!-- TODO: document output attributes -->

*input* must be an attribute set with the following attributes:

- `type` (String, required)

  One of the [supported source types](#source-types).
  This determines other required and allowed input attributes.

- `narHash` (String, optional)

  The `narHash` parameter can be used to substitute the source of the tree.
  It also allows for verification of tree contents that may not be provided by the underlying transfer mechanism.
  If `narHash` is set, the source is first looked up is the Nix store and [substituters](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-substituters), and only fetched if not available.

A subset of the output attributes of `fetchTree` can be re-used for subsequent calls to `fetchTree` to produce the same result again.
That is, `fetchTree` is idempotent.

Downloads are cached in `$XDG_CACHE_HOME/nix`.
The remote source is fetched from the network if both are true:
- A NAR hash is supplied and the corresponding store path is not [valid](https://nix.dev/manual/nix/latest/glossary.html#gloss-validity), that is, not available in the store

  > **Note**
  >
  > [Substituters](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-substituters) are not used in fetching.

- There is no cache entry or the cache entry is older than [`tarball-ttl`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-tarball-ttl)

## Source types

The following source types and associated input attributes are supported.

<!-- TODO: It would be soooo much more predictable to work with (and
document) if `fetchTree` was a curried call with the first parameter for
`type` or an attribute like `builtins.fetchTree.git`! -->


- `"file"`

  
  Place a plain file into the Nix store.
  This is similar to [`builtins.fetchurl`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-fetchurl)
  

  - `lastModified` (String, required)


  - `name` (String, required)


  - `narHash` (String, required)


  - `rev` (String, required)


  - `revCount` (String, required)


  - `unpack` (String, required)


  - `url` (String, required)

    
    Supported protocols:
    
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
    

- `"git"`

  
  Fetch a Git tree and copy it to the Nix store.
  This is similar to [`builtins.fetchGit`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-fetchGit).
  

  - `allRefs` (Bool, optional)

    
    By default, this has no effect. This becomes relevant only once `shallow` cloning is disabled.
    
    Whether to fetch all references (eg. branches and tags) of the repository.
    With this argument being true, it's possible to load a `rev` from *any* `ref`.
    (Without setting this option, only `rev`s from the specified `ref` are supported).
    
    Default: `false`
    

  - `dirtyRev` (String, required)


  - `dirtyShortRev` (String, required)


  - `exportIgnore` (String, required)


  - `keytype` (String, required)


  - `lastModified` (Integer, optional)

    
    Unix timestamp of the fetched commit.
    
    If set, pass through the value to the output attribute set.
    Otherwise, generated from the fetched Git tree.
    

  - `lfs` (Bool, optional)

    
    Fetch any [Git LFS](https://git-lfs.com/) files.
    
    Default: `false`
    

  - `name` (String, required)


  - `narHash` (String, required)


  - `publicKey` (String, required)


  - `publicKeys` (String, required)


  - `ref` (String, optional)

    
    By default, this has no effect. This becomes relevant only once `shallow` cloning is disabled.
    
    A [Git reference](https://git-scm.com/book/en/v2/Git-Internals-Git-References), such as a branch or tag name.
    
    Default: `"HEAD"`
    

  - `rev` (String, optional)

    
    A Git revision; a commit hash.
    
    Default: the tip of `ref`
    

  - `revCount` (Integer, optional)

    
    Number of revisions in the history of the Git repository before the fetched commit.
    
    If set, pass through the value to the output attribute set.
    Otherwise, generated from the fetched Git tree.
    

  - `shallow` (Bool, optional)

    
    Make a shallow clone when fetching the Git tree.
    When this is enabled, the options `ref` and `allRefs` have no effect anymore.
    
    Default: `true`
    

  - `submodules` (Bool, optional)

    
    Also fetch submodules if available.
    
    Default: `false`
    

  - `url` (String, required)

    
    The URL formats supported are the same as for Git itself.
    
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
    

  - `verifyCommit` (String, required)


- `"github"`


  - `host` (String, required)


  - `lastModified` (String, required)


  - `narHash` (String, required)


  - `owner` (String, required)


  - `ref` (String, required)


  - `repo` (String, required)


  - `rev` (String, required)


  - `treeHash` (String, required)


- `"gitlab"`


  - `host` (String, required)


  - `lastModified` (String, required)


  - `narHash` (String, required)


  - `owner` (String, required)


  - `ref` (String, required)


  - `repo` (String, required)


  - `rev` (String, required)


  - `treeHash` (String, required)


- `"hg"`

  
  Fetch a Mercurial tree and copy it to the Nix store.
  

  - `name` (String, required)


  - `narHash` (String, required)


  - `ref` (String, required)


  - `rev` (String, required)


  - `revCount` (String, required)


  - `url` (String, required)


- `"indirect"`


  - `id` (String, required)


  - `narHash` (String, required)


  - `ref` (String, required)


  - `rev` (String, required)


- `"path"`


  - `lastModified` (String, required)


  - `narHash` (String, required)


  - `path` (String, required)


  - `rev` (String, required)


  - `revCount` (String, required)


- `"sourcehut"`


  - `host` (String, required)


  - `lastModified` (String, required)


  - `narHash` (String, required)


  - `owner` (String, required)


  - `ref` (String, required)


  - `repo` (String, required)


  - `rev` (String, required)


  - `treeHash` (String, required)


- `"tarball"`

  
  Download a tar archive and extract it into the Nix store.
  This has the same underlying implementation as [`builtins.fetchTarball`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-fetchTarball)
  

  - `lastModified` (String, required)


  - `name` (String, required)


  - `narHash` (String, required)


  - `rev` (String, required)


  - `revCount` (String, required)


  - `unpack` (String, required)


  - `url` (String, required)

    
    > **Example**
    >
    > ```nix
    > fetchTree {
    >   type = "tarball";
    >   url = "https://github.com/NixOS/nixpkgs/tarball/nixpkgs-23.11";
    > }
    > ```
    


 The following input types are still subject to change:

 - `"path"`
 - `"github"`
 - `"gitlab"`
 - `"sourcehut"`
 - `"mercurial"`

*input* can also be a [URL-like reference](https://nix.dev/manual/nix/latest/command-ref/new-cli/nix3-flake.html#flake-references).
The additional input types and the URL-like syntax requires the [`flakes` experimental feature](https://nix.dev/manual/nix/latest/development/experimental-features.html#xp-feature-flakes) to be enabled.

 > **Example**
 >
 > Fetch a GitHub repository using the attribute set representation:
 >
 > ```nix
 > builtins.fetchTree {
 >   type = "github";
 >   owner = "NixOS";
 >   repo = "nixpkgs";
 >   rev = "ae2e6b3958682513d28f7d633734571fb18285dd";
 > }
 > ```
 >
 > This evaluates to the following attribute set:
 >
 > ```nix
 > {
 >   lastModified = 1686503798;
 >   lastModifiedDate = "20230611171638";
 >   narHash = "sha256-rA9RqKP9OlBrgGCPvfd5HVAXDOy8k2SmPtB/ijShNXc=";
 >   outPath = "/nix/store/l5m6qlvfs9sdw14ja3qbzpglcjlb6j1x-source";
 >   rev = "ae2e6b3958682513d28f7d633734571fb18285dd";
 >   shortRev = "ae2e6b3";
 > }
 > ```

 > **Example**
 >
 > Fetch the same GitHub repository using the URL-like syntax:
 >
 >   ```nix
 >   builtins.fetchTree "github:NixOS/nixpkgs/ae2e6b3958682513d28f7d633734571fb18285dd"
 >   ```

## doc (determinate 3.24.5-main.59ec5e4)

Fetch a file system tree or a plain file using one of the supported backends and return an attribute set with:

- the resulting fixed-output [store path](@docroot@/store/store-path.md)
- the corresponding [NAR](@docroot@/store/file-system-object/content-address.md#serial-nix-archive) hash
- backend-specific metadata (currently not documented). <!-- TODO: document output attributes -->

*input* must be an attribute set with the following attributes:

- `type` (String, required)

  One of the [supported source types](#source-types).
  This determines other required and allowed input attributes.

- `narHash` (String, optional)

  The `narHash` parameter can be used to substitute the source of the tree.
  It also allows for verification of tree contents that may not be provided by the underlying transfer mechanism.
  If `narHash` is set, the source is first looked up is the Nix store and [substituters](@docroot@/command-ref/conf-file.md#conf-substituters), and only fetched if not available.

A subset of the output attributes of `fetchTree` can be re-used for subsequent calls to `fetchTree` to produce the same result again.
That is, `fetchTree` is idempotent.

Downloads are cached in `$XDG_CACHE_HOME/nix`.
The remote source is fetched from the network if both are true:
- A NAR hash is supplied and the corresponding store path is not [valid](@docroot@/glossary.md#gloss-validity), that is, not available in the store

  > **Note**
  >
  > [Substituters](@docroot@/command-ref/conf-file.md#conf-substituters) are not used in fetching.

- There is no cache entry or the cache entry is older than [`tarball-ttl`](@docroot@/command-ref/conf-file.md#conf-tarball-ttl)

## Source types

The following source types and associated input attributes are supported.

<!-- TODO: It would be soooo much more predictable to work with (and
document) if `fetchTree` was a curried call with the first parameter for
`type` or an attribute like `builtins.fetchTree.git`! -->


- `"file"`

  
  Place a plain file into the Nix store.
  This is similar to [`builtins.fetchurl`](@docroot@/language/builtins.md#builtins-fetchurl)
  

  - `lastModified` (String, required)


  - `name` (String, required)


  - `narHash` (String, required)


  - `rev` (String, required)


  - `revCount` (String, required)


  - `unpack` (String, required)


  - `url` (String, required)

    
    Supported protocols:
    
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
    

- `"git"`

  
  Fetch a Git tree and copy it to the Nix store.
  This is similar to [`builtins.fetchGit`](@docroot@/language/builtins.md#builtins-fetchGit).
  

  - `allRefs` (Bool, optional)

    
    Whether to fetch all references (eg. branches and tags) of the repository.
    With this argument being true, it's possible to load a `rev` from *any* `ref`.
    (Without setting this option, only `rev`s from the specified `ref` are supported).
    
    Default: `false`
    

  - `dirtyRev` (String, required)


  - `dirtyShortRev` (String, required)


  - `exportIgnore` (String, required)


  - `keytype` (String, required)


  - `lastModified` (Integer, optional)

    
    Unix timestamp of the fetched commit.
    
    If set, pass through the value to the output attribute set.
    Otherwise, generated from the fetched Git tree.
    

  - `lfs` (Bool, optional)

    
    Fetch any [Git LFS](https://git-lfs.com/) files.
    
    Default: `false`
    

  - `name` (String, required)


  - `narHash` (String, required)


  - `publicKey` (String, required)


  - `publicKeys` (String, required)


  - `ref` (String, optional)

    
    A [Git reference](https://git-scm.com/book/en/v2/Git-Internals-Git-References), such as a branch or tag name.
    
    Default: `"HEAD"`
    

  - `rev` (String, optional)

    
    A Git revision; a commit hash.
    
    Default: the tip of `ref`
    

  - `revCount` (Integer, optional)

    
    Number of revisions in the history of the Git repository before the fetched commit.
    
    If set, pass through the value to the output attribute set.
    Otherwise, generated from the fetched Git tree.
    

  - `shallow` (Bool, optional)

    
    Make a shallow clone when fetching the Git tree.
    This is faster, but `revCount` isn't computed.
    Even if this is disabled, Nix makes a shallow clone if `revCount` is already known (e.g. when fetching a locked input).
    
    Default: `false`
    

  - `submodules` (Bool, optional)

    
    Also fetch submodules if available.
    
    Default: `false`
    

  - `url` (String, required)

    
    The URL formats supported are the same as for Git itself.
    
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
    

  - `verifyCommit` (String, required)


- `"github"`


  - `host` (String, required)


  - `lastModified` (String, required)


  - `narHash` (String, required)


  - `owner` (String, required)


  - `ref` (String, required)


  - `repo` (String, required)


  - `rev` (String, required)


  - `treeHash` (String, required)


- `"gitlab"`


  - `host` (String, required)


  - `lastModified` (String, required)


  - `narHash` (String, required)


  - `owner` (String, required)


  - `ref` (String, required)


  - `repo` (String, required)


  - `rev` (String, required)


  - `treeHash` (String, required)


- `"hg"`


  - `name` (String, required)


  - `narHash` (String, required)


  - `ref` (String, required)


  - `rev` (String, required)


  - `revCount` (String, required)


  - `url` (String, required)


- `"indirect"`


  - `id` (String, required)


  - `narHash` (String, required)


  - `ref` (String, required)


  - `rev` (String, required)


- `"path"`


  - `lastModified` (String, required)


  - `narHash` (String, required)


  - `path` (String, required)


  - `rev` (String, required)


  - `revCount` (String, required)


- `"sourcehut"`


  - `host` (String, required)


  - `lastModified` (String, required)


  - `narHash` (String, required)


  - `owner` (String, required)


  - `ref` (String, required)


  - `repo` (String, required)


  - `rev` (String, required)


  - `treeHash` (String, required)


- `"tarball"`

  
  Download a tar archive and extract it into the Nix store.
  This has the same underlying implementation as [`builtins.fetchTarball`](@docroot@/language/builtins.md#builtins-fetchTarball)
  

  - `lastModified` (String, required)


  - `name` (String, required)


  - `narHash` (String, required)


  - `rev` (String, required)


  - `revCount` (String, required)


  - `unpack` (String, required)


  - `url` (String, required)

    
    > **Example**
    >
    > ```nix
    > fetchTree {
    >   type = "tarball";
    >   url = "https://github.com/NixOS/nixpkgs/tarball/nixpkgs-23.11";
    > }
    > ```
    


 The following input types are still subject to change:

 - `"path"`
 - `"github"`
 - `"gitlab"`
 - `"sourcehut"`
 - `"mercurial"`

*input* can also be a [URL-like reference](@docroot@/command-ref/new-cli/nix3-flake.md#flake-references).

 > **Example**
 >
 > Fetch a GitHub repository using the attribute set representation:
 >
 > ```nix
 > builtins.fetchTree {
 >   type = "github";
 >   owner = "NixOS";
 >   repo = "nixpkgs";
 >   rev = "ae2e6b3958682513d28f7d633734571fb18285dd";
 > }
 > ```
 >
 > This evaluates to the following attribute set:
 >
 > ```nix
 > {
 >   lastModified = 1686503798;
 >   lastModifiedDate = "20230611171638";
 >   narHash = "sha256-rA9RqKP9OlBrgGCPvfd5HVAXDOy8k2SmPtB/ijShNXc=";
 >   outPath = "/nix/store/l5m6qlvfs9sdw14ja3qbzpglcjlb6j1x-source";
 >   rev = "ae2e6b3958682513d28f7d633734571fb18285dd";
 >   shortRev = "ae2e6b3";
 > }
 > ```

 > **Example**
 >
 > Fetch the same GitHub repository using the URL-like syntax:
 >
 >   ```nix
 >   builtins.fetchTree "github:NixOS/nixpkgs/ae2e6b3958682513d28f7d633734571fb18285dd"
 >   ```

## doc (lix 2.95.4, lix 2.96.0)

Fetches the tree specified by the attribute set or URL `spec`.

The spec is in the form of [a flake reference](../command-ref/new-cli/nix3-flake.md#flake-references); flake references are a thin wrapper around `fetchTree`.

There are [some efforts](https://github.com/nix-community/fetchTree-spec) to document the behaviour of `fetchTree` independently of flakes, but they have not yet borne fruit as of 2025-03.

`spec` also accepts the following special attribute not documented there:
  - name\
    The name of the resulting store path to fetch to.
    Optional; defaults to the basename of the URL.

    Due to some vagaries of flake behaviour, naming the fetched input `source` may avoid some extra copying when using the resulting store path as a path input for a flake.
    See <https://git.lix.systems/lix-project/lix/issues/630>.

## noogle

https://noogle.dev/f/builtins/fetchTree/
