+++
name = "nix-builtin-fetchmercurial"
description = "builtins.fetchMercurial -- Fetch a Mercurial repository."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-fetchmercurial"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.fetchMercurial

`builtins.fetchMercurial args` -- function

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes, undocumented (in `builtins`, not in the doc dump) |
| nix 2.36.0 | yes, undocumented (in `builtins`, not in the doc dump) |
| determinate 3.24.5-main.59ec5e4 | yes, undocumented (in `builtins`, not in the doc dump) |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | yes, undocumented (in `builtins`, not in the doc dump) |
| nixdram 2.36.0-4 | yes, undocumented (in `builtins`, not in the doc dump) |
| nixsuper 2.35.0pre-b327961 | yes, undocumented (in `builtins`, not in the doc dump) |

## doc (lix 2.95.4, lix 2.96.0)

Fetch a Mercurial repository. *args* can be a URL, in which case the default
branch of the repo at that URL is fetched. Otherwise, it can be an
attribute with the following attributes (all except `url` optional):

- `url`

  The URL of the repo.

- `name` (default: `"source"`)

  The name of the directory the repo should be exported to in the store.

- `rev`

  The revision to fetch.
  This is typically a commit hash.

  > **Note**
  >
  > Currently, `rev` can either contain a revision or a branch/tag name.

The return value is an attrset containing the following keys:

- `outPath` (`string`)

  Resulting store path of the fetch process.

- `branch` (`string`)

  The branch of the fetch repository.

- `rev` (`string`)

  The revision that was fetched.

- `revCount` (`int`)

  The number of revsets for this branch.

- `shortRev` (`string`)

  The first *12* characters of `rev`.

## noogle

https://noogle.dev/f/builtins/fetchMercurial/
