+++
name = "nix-setting-pure-eval"
description = "nix.conf setting pure-eval -- Pure evaluation mode ensures that the result of Nix expressions is fully determined by explicitly declared inputs, and not influenced by external state: - Restrict file system and network access to..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-pure-eval"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: pure-eval

`pure-eval = ...` in nix.conf, `--pure-eval` / `--option pure-eval ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `false` |  |
| nix 2.36.0 | yes | `false` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | yes | `false` |  |
| lix 2.96.0 | yes | `false` |  |
| manix 2.37.0pre-5cc4538 | yes | `false` |  |
| nixdram 2.36.0-4 | yes | `false` |  |
| nixsuper 2.35.0pre-b327961 | yes | `false` |  |

## doc (nix 2.35.6+jobserver (live), determinate 3.24.5-main.59ec5e4, nixsuper 2.35.0pre-b327961)

Pure evaluation mode ensures that the result of Nix expressions is fully determined by explicitly declared inputs, and not influenced by external state:

- Restrict file system and network access to files specified by cryptographic hash
- Disable impure constants:
  - [`builtins.currentSystem`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-currentSystem)
  - [`builtins.currentTime`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-currentTime)
  - [`builtins.nixPath`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-nixPath)
  - [`builtins.storePath`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-storePath)

## doc (nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4)

Pure evaluation mode ensures that the result of Nix expressions is fully determined by explicitly declared inputs, and not influenced by external state:

- Restrict file system and network access to files specified by cryptographic hash
- Disable impure constants:
  - [`builtins.currentSystem`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-currentSystem)
  - [`builtins.currentTime`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-currentTime)
  - [`builtins.nixPath`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-nixPath)
  - [`builtins.storePath`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-storePath)

As a result, every fetch must be a []{#pure-fetch}*pure fetch* — one that references immutable content:
[`fetchTree`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-fetchTree) and [`fetchGit`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-fetchGit) require a locked revision, and [`fetchTarball`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-fetchTarball) and [`fetchurl`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-fetchurl) require a `sha256` hash.
A mutable reference, such as a Git branch or tag without a revision, is rejected, since its result could otherwise change over time.

## doc (lix 2.95.4, lix 2.96.0)

Pure evaluation mode ensures that the result of Nix expressions is fully determined by explicitly declared inputs, and not influenced by external state:

- File system and network access is restricted to accesses to immutable data only:
  - Path literals relative to the home directory like `~/lix` are rejected at parse time.
  - Access to absolute paths that did not result from Nix language evaluation is rejected when such paths are given as parameters to builtins like, for example, [`builtins.readFile`](https://docs.lix.systems/manual/lix/stable/language/builtins.html#builtins-readFile).

    Access is nonetheless allowed to (absolute) paths in the Nix store that are returned by builtins like [`builtins.filterSource`](https://docs.lix.systems/manual/lix/stable/language/builtins.html#builtins-filterSource), [`builtins.fetchTarball`](https://docs.lix.systems/manual/lix/stable/language/builtins.html#builtins-fetchTarball) and similar.
  - Impure fetches such as not specifying a commit ID for `builtins.fetchGit` or not specifying a hash for `builtins.fetchTarball` are rejected.
  - In flakes, access to relative paths outside of the root of the flake's source tree (often, a git repository) is rejected.
- The evaluator ignores `NIX_PATH`, `-I` and the `nix-path` setting. Thus, [`builtins.nixPath`](https://docs.lix.systems/manual/lix/stable/language/builtin-constants.html#builtins-nixPath) is an empty list.
- The builtins [`builtins.currentSystem`](https://docs.lix.systems/manual/lix/stable/language/builtin-constants.html#builtins-currentSystem) and [`builtins.currentTime`](https://docs.lix.systems/manual/lix/stable/language/builtin-constants.html#builtins-currentTime) are absent from `builtins`.
- [`builtins.getEnv`](https://docs.lix.systems/manual/lix/stable/language/builtin-constants.html#builtins-currentSystem) always returns empty string for any variable.
- [`builtins.storePath`](https://docs.lix.systems/manual/lix/stable/language/builtins.html#builtins-storePath) throws an error (Lix may change this, tracking issue: <https://git.lix.systems/lix-project/lix/issues/402>)
