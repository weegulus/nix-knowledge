---
source: cairns/nix-getenv-impure-readdir.md
tags: [nix, eval, getenv, impure, readdir, purity, flakes]
type: reference
status: migrated
verified: 2026-07-23
---

# nix-getenv-impure-readdir

> Reading a shell env var as a path in Nix: use builtins.getEnv (not $VAR interpolation, since nix runs no shell); it only works in impure eval (pure eval and flakes return ""), and readDir coerces an absolute-path string straight to a path (no lib.path.append needed).

Using a shell env var as a path in a nix function like `builtins.readDir`, without hardcoding a literal path. `builtins.readDir (lib.path.append /. "$HOME/Documents")` does not work, for two reasons below.

## The answer

**Nix never invokes a shell**, so `"$HOME/Documents"` is a LITERAL string -- `$HOME` never expands. To read an actual env var you use `builtins.getEnv`:

```nix
builtins.readDir "${builtins.getEnv "HOME"}/Documents"
```

No `lib.path.append` needed -- `readDir` coerces an absolute-path STRING straight to a path.

## The three facts, all verified live with `nix eval` (2026-07-23)

1. **`builtins.getEnv "HOME"`** -> `"/home/<user>"` under `nix eval --impure`.
2. **Purity wall:** the SAME expr under a pure eval (`nix eval` with no `--impure`, and anything inside a **flake** / `nix build`) -> **`""`** (empty string, silently). So getEnv-driven paths only work with `--impure`, the repl, `nix-instantiate`, or old-style `nix-build`. In a flake it hands you nothing and the `readDir` blows up on `/Documents`.
3. **`readDir` accepts a bare abs-path string:** `builtins.typeOf (builtins.readDir "/etc")` -> `"set"`. String coercion to path works, no helper required. (Also confirmed `/. + h` where `h` is a string -> `typeOf = "path"` if you ever DO want an explicit path.)

## Why lib.path.append is doubly wrong

- `$HOME` is literal, not expanded.
- Even with that fixed, `lib.path.append` wants a **relative** subpath as arg 2, but `getEnv "HOME"` returns `/home/...` WITH a leading slash -- it rejects that. Just interpolate into a string instead.

## The caveat

Reading env vars and slurping a path outside the nix store at eval time is **impure by definition** -- it breaks reproducibility, which is exactly why flakes wall `getEnv` off. Fine for a throwaway script or repl poking. If the dir lives in the repo, the pure idiomatic move is a path literal: `builtins.readDir ./Documents` (stays pure, no getEnv). Env-var-driven external paths are inherently the impure path.

**How to apply:** env var as path -> `builtins.getEnv "NAME"`, interpolate into a string, feed straight to `readDir`/path builtins. Flag the `--impure` requirement immediately (it is the first thing that bites). If it is for a real flake or package, use a path literal or a passed-in argument instead of getEnv.

## Related cairns

- [[nixpkgs-channel-tarball-pin]]
