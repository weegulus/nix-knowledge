+++
name = "shop-choices-cache"
description = "How nix-shop's choices cache works after the 2026-10-21 redesign: `--cache`, `--pick`, `-a`, a stderr line naming the package that ran, dated entries, a refusal instead of a silent first pick without a terminal, and a multi-package `-s` shell."
type = "project"
tags = ["nix-shop", "shop", "cache", "choices.json", "breaking", "ux", "nushell", "pty"]
related = ["nix-shop", "nix-shop-dependency-shim", "nix-release-traps"]
status = "migrated"
verified = 2026-10-21
+++

# nix-shop choices cache

When several nixpkgs attributes ship the same command name, `shop` remembers which one was chosen in `choices.json` (under the user cache directory, in a `shop` subdirectory). The behaviour was redesigned on 2026-10-21 (a breaking change, plus a follow-up that let `-l` and `-s` take `-a` and `--pick` and open one shell with several packages). Tool overview: [[nix-shop]].

## The old behaviour (superseded)

- The cache was sticky on every mode but `-p`: seeding `jq -> jaq` made `shop -l jq` list jaq's versions.
- A tty-less `shop -l convert` took the first of five candidates and wrote it to the cache with no output.
- There was no way to see, change or undo a pick except hand-editing `choices.json`.
- Nothing said which package a run had used.

## What the redesign does (`lib/shop.nu`)

1. Every run prints one dimmed stderr line: `convert -> imagemagick.out (remembered)`, `(picked)`, or `(only candidate)`. The unfree attribute fallback already printed its own hint, so it does not print a second. `-a` prints nothing, because the package was named.
2. No silent guess. If several candidates exist, nothing is remembered and there is no terminal, `refuse-to-guess` exits 1, lists the candidates, and shows three ways forward (`shop -a PKG CMD`, `shop --cache set CMD PKG`, `shop --pick CMD`). This is the breaking change. Remembered picks still work with no terminal; one-candidate and attribute-fallback resolutions are unchanged. "Terminal" means: at first, a tty on both stdin and stderr; since 2026-11-03 it is stderr a tty AND `/dev/tty` opens, so a pipe on stdin (`fortune | shop cowsay`) now gets the picker. A stderr that is not a tty, and a process with no controlling terminal, still refuse.
3. `shop --cache`: with no argument it lists (command, package, picked date); `rm <cmd>...`, `clear`, and `set <cmd> <attr.out>`. `rm` and `clear` print what they removed. `set` only accepts a package that `nix-locate` says ships the command, so a typo cannot be cached, and refuses when the command has no `/bin` entry at all. The list prints the cache path with `$HOME` collapsed to `~`.
4. `--pick <cmd>` re-asks even if a pick is remembered (it forces `resolve-choice` past the cache read) and needs a terminal only if several packages ship the command. `-a <attr.out>[@ver] <cmd> [args]` names the package and reads and writes nothing. A dotless name is a top-level attribute with the default output, because `split-choice` always splits on the last dot (the form `-p` prints) and a bare name would otherwise become `output="name"`.

Entries are now `{attr, output, picked: "YYYY-MM-DD"}`. Old entries (records without a date, or bare `attr.output` strings) still load through `as-choice` and show `-` for the date. Older shop builds read the new records fine, since they only use `.attr` and `.output`. This was observed by running the previous `shop.nu` against a cache the new one wrote: it wrote `{"attr":"imagemagick","output":"out","picked":"2026-10-21"}` and the old script's `-l convert` listed imagemagick's versions, rc 0.

## Design decisions and reasons

- `--cache`, not a `shop cache` subcommand. `nix-locate --whole-name /bin/cache` returns the flutter packages, so a bare word `cache` would shadow a real command and break the model the docs describe ("position decides; a first token starting with `-` is never a package").
- `--cache set` exists because `-a` is run-only. `-l` and `-s` need a remembered pick, and a caller with no terminal had no way to make one. `set` is the non-interactive way to remember.
- Single-candidate resolutions are still cached. That behaviour predates the redesign and was left alone. It is an open question, not a decision: caching a non-choice is part of why the file gets cluttered.
- `-a` and `--cache` read their own arguments, a small exception to "shop stops parsing at the first token". The help and README say so.

## Parity round: flag loop and the multi-package shell (shipped 2026-10-21)

- Leading flags are read until the first token that is not one (mutable variables in a `loop`, a `match` returning a mode or null). `--help`, `--rev` and `--cache` are recognised only as the very first token; `--cache` takes the rest of the line. Choosing two of `-l -p -s` is an error.
- `-l -a <pkg>` lists a named package's versions with no command; `-s -a <pkg>[@ver]` opens a shell with it. `-l -a` rejects `@version` and a second `-a`. `-p -a` is an error.
- `--pick` combines with `-l` and `-s`. With `-a` it is an error, since the package is already named.
- `-s` takes any number of `cmd[@ver]` tokens and any number of `-a` packages and runs `nix shell -f $SHOP_ENGINE sel1 sel2 ...`. Every token after the flags is a package, so there is nothing to pass through. `-a` packages come first, then commands. A command still goes through the remembered picks, announces itself, and asks at a terminal or refuses without one.
- Helpers `parse-attr`, `selection-for`, `resolve-command` and `resolve-named` hold what `main` used to inline. `shop -a PKG CMD args` is unchanged.
- One behaviour change that is not breaking by the old rules but is real: `shop -s rg --foo` used to ignore `--foo`; it now tries to resolve `--foo` as a command and fails (`no executable '--foo'`).

Measured:

- `-s rg@15.1.0 jq@1.8.1` gave ripgrep 15.1.0 from rev `2026-07-15-753cc8a3a874` and jq 1.8.1 from `2026-07-05-d407951447dc` in one shell, and `-s -a ripgrep.out@15.1.0 jq@1.8.1` mixed a named package with a command.
- Commands piped into the started shell run: `printf 'rg --version | head -1\njq --version\nexit\n' | shop -s rg@15.1.0 jq@1.8.1`. This is the programmatic route that exists.
- An interactive landing under a pty with bash: `command -v rg jq` showed two different store paths (`ripgrep-15.1.0`, `jq-1.8.1-bin`) and `exit` returned 0.
- The picker under a pty for `-l --pick` and `-s --pick` (Escape cancels with the entry unchanged; Enter re-picks, announces `(picked)`, lists), and for the second command of `-s rg convert` after `rg` was announced.

## Checks that were run

- The no-terminal case under a service manager: `systemd-run --user --wait --collect --pipe <shop> -l convert` printed the refusal and wrote nothing to the cache. A real cron daemon was not used.
- Both halves of the original tty test under a real pty (each alone: stdin a tty with stderr redirected to a file; stderr a tty with stdin `</dev/null`) refused with exit 1 and no picker. The second half is out of date since 2026-11-03, see above.
- `-s` honours a remembered pick (`convert -> imagemagick.out (remembered)`, rc 0, with stdin `/dev/null` so the shell exits at once).
- Dotted command names are safe: measured on nu 0.116.1, `get -o $k`, `merge { ($k): ... }` and `columns` all treat `python3.12` as one key.

## Testing notes (reusable)

- Changing `XDG_CACHE_HOME` to isolate a test run is a trap: nix's own fetcher cache lives under it too, so every nixpkgs tree would re-download.
- Run a development script against an existing engine: `SHOP_ENGINE=<engine from the wrapper> nu lib/shop.nu ...`. The wrapper exports `SHOP_ENGINE`; read it out of the wrapper text with `rg -o '/nix/store/[a-z0-9]{32}-shop-engine.nix'`.
- The interactive picker needs a pty and keystrokes, which `script -qec` cannot send; a stdlib Python pty driver can.
- `nu-check` is not the test. Parenthesised interpolation in nushell strings only fails at runtime. The checks that count are running the script and `nix build .#shop`.
- An exit code of 2 from `shop --pick rg` is ripgrep complaining about no pattern, not shop. Read the stderr before reading the exit code.
- A plain run of a command not yet remembered writes an entry, even a single-candidate one like `shop rg --version`, because single-candidate resolutions are cached. `shop -p <cmd>` (reads and writes nothing), `shop --cache` (read-only list) and `-a` forms avoid that. Removing an entry with `shop --cache rm rg` restores the same content, though the file is re-serialised and so not byte-identical.

## Known gaps

- Nothing prints or exports the resulting PATH of `shop -s` for a script (no `--path` or `env` form). Piping commands into the shell is the only scripted form.
- Single-candidate caching is unchanged, which is why a plain run mutates the cache.
- The multi-package shell was only run with ripgrep and jq (Rust and C, both on the binary cache). Nothing was tried with an old package that no longer builds or substitutes.
- A bad `-a` package fails with a raw nix error, not a shop message: `shop -s -a ripgrep.out -a nope.out` prints `error: attribute 'nope' in selection path '"pkgs"."nope"."out"' not found` plus nix's "did you mean". `knows-attr` exists in `shop.nu` and would be the natural guard, but for `-a` the attribute is whatever was typed, so nested attributes and outputs need thought.

## Repository

- https://github.com/weegs710/nix-shop
