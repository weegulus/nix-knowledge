+++
name = "nix-builtin-fetchurl"
description = "builtins.fetchurl -- Download the specified URL and return the path of the downloaded file."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-fetchurl"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.fetchurl

`builtins.fetchurl arg` -- function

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

Download the specified URL and return the path of the downloaded file.
`arg` can be either a string denoting the URL, or an attribute set with the following attributes:

- `url`

  The URL of the file to download.

- `name` (default: the last path component of the URL)

  A name for the file in the store. This can be useful if the URL has any
  characters that are invalid for the store.

Not available in [restricted evaluation mode](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-restrict-eval).

## doc (lix 2.95.4, lix 2.96.0)

Download the specified URL and return the path of the downloaded file.

Not available in [restricted evaluation mode](https://docs.lix.systems/manual/lix/stable/command-ref/conf-file.html#conf-restrict-eval).

## noogle

https://noogle.dev/f/builtins/fetchurl/
