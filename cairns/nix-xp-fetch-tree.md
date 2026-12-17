+++
name = "nix-xp-fetch-tree"
description = "experimental feature fetch-tree -- Enable the use of the `fetchTree` built-in function in the Nix language."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-fetch-tree"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: fetch-tree

enable with `experimental-features = fetch-tree` (or `extra-experimental-features`) in nix.conf.

## availability

| implementation | known feature |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Enable the use of the [`fetchTree`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-fetchTree) built-in function in the Nix language.

`fetchTree` exposes a generic interface for fetching remote file system trees from different types of remote sources.
The [`flakes`](#xp-feature-flakes) feature flag always enables `fetch-tree`.
This built-in was previously guarded by the `flakes` experimental feature because of that overlap.

Enabling just this feature serves as a "release candidate", allowing users to try it out in isolation.


Refer to [fetch-tree tracking issue](https://github.com/NixOS/nix/milestone/31) for feature tracking.

## doc (determinate 3.24.5-main.59ec5e4)

*Enabled for Determinate Nix Installer users since 2.24*

Enable the use of the [`fetchTree`](@docroot@/language/builtins.md#builtins-fetchTree) built-in function in the Nix language.

`fetchTree` exposes a generic interface for fetching remote file system trees from different types of remote sources.
This built-in was previously guarded by the `flakes` experimental feature because of that overlap.

Enabling just this feature serves as a "release candidate", allowing users to try it out in isolation.


Refer to [fetch-tree tracking issue](https://github.com/NixOS/nix/milestone/31) for feature tracking.

## what it gates

### nix 2.35.6+jobserver (live)

- builtin `builtins.fetchTree`

### nix 2.36.0

- builtin `builtins.fetchTree`

### manix 2.37.0pre-5cc4538

- builtin `builtins.fetchTree`

### nixdram 2.36.0-4

- builtin `builtins.fetchTree`

### nixsuper 2.35.0pre-b327961

- builtin `builtins.fetchTree`
