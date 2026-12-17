---
source: cairns/flake-eval-tracked-files-only.md
tags: [nix, flakes, gitignore, purity]
type: reference
status: migrated
verified: 2026-08-15
---

# flake-eval-tracked-files-only

> Flake eval copies the git tree into the store, so .# only sees git-tracked files; gitignored or untracked files are invisible to it while a plain import sees them, and --impure does not rescue this.

Measured 2026-08-14 by evaluating the identical expression three ways (`.#` pure, `.# --impure`, direct import) with a gitignored file present: the two flake forms failed identically and the import succeeded. After tracking the file, all three succeeded. Re-measured minimally 2026-08-15 with an untracked `_probe.nix`: a plain import saw it, the `git+file://` store copy did not, and `builtins.getFlake` on a bare path did (the trap documented below).

## The rule

**`nix build/eval/run .#` and `nix flake show` only see git-tracked files.** Flake eval copies the git tree into the store, so a gitignored or merely-untracked file does not exist as far as `.#` is concerned. A plain `import ./thing.nix` reads the working copy and sees everything.

**`--impure` does not help.** It relaxes purity restrictions on the *evaluation*, not on what got copied into the store. If the file was never copied, no flag brings it back.

## The typical case

A module option defaulted from a gitignored file, using `builtins.pathExists` plus `builtins.readFile` on a repo-relative path. It is tempting to think an untracked file still evaluates because a non-flake entrypoint reads the working copy. That is half right and the half it gets wrong is the expensive half: the non-flake tool does see the file, but `.#` does not.

The same expression, three ways:

- `nix eval '.#nixosConfigurations.<host>...drvPath'` failed, because the option read as empty.
- The same with `--impure` produced an **identical failure**.
- `nix eval --impure --expr '(import /abs/path/to/file.nix {}).nixosConfigurations...'` returned the `.drv` path.

`nix flake show` dies the same way, which matters more -- see [[nix-flake-show-works]].

## Re-proven minimally, plus a trap in the shortcut

Reduced to three commands with an untracked `_probe.nix` in the flake root:

```console
$ echo '{ probe = 42; }' > _probe.nix

$ nix eval --impure --expr '(import ./_probe.nix).probe'
42

$ ls "$(nix flake metadata --json | jq -r .path)"/_probe.nix
ls: cannot access '/nix/store/7fmlz1p...-source/_probe.nix': No such file or directory
```

`nix flake metadata` resolves `.` as a `git+file://` URL and its store copy does not contain the file. "Uncommitted" and "untracked" are different things: a file that is in the git index but not committed is copied into the store copy, a file that git does not know about is not. Only the second one breaks `.#`. Check the index (`git ls-files`), not your memory of what you did.

**The trap:** `builtins.getFlake (toString ./.)` is not a shortcut for this and gives the opposite answer.

| # | how the flake is referenced | sees the untracked file? |
| --- | --- | --- |
| 0 | `nix eval .#...` / `nix flake metadata` (resolves to `git+file://`) | **no** |
| 1 | `builtins.getFlake (toString ./.)` (bare path) | **yes** |

A bare path goes through the path fetcher and copies the directory regardless of git. So a quick check written with `getFlake` will report the file as visible while every real `.#` invocation disagrees. Verify with `nix flake metadata --json | jq -r .path` and look in the actual store copy, or use `git ls-files`.

## The diagnostic tell

**Works via `-f` / `--expr`, fails via `.#`** means a file the expression depends on is not tracked. That asymmetry is the whole signature. Check `git ls-files <path>` and `.gitignore` before hunting anything else.

Corollary: in a repo whose normal build path reads the working copy rather than going through flake eval, untracked files silently work for months and only break the day someone runs `.#`. Nothing pushes the user to notice.

## Fix pattern for a file that must stay out of git

Either track a harmless placeholder rather than weakening the check, or make the value come from somewhere flake eval can reach. A placeholder should say it is one, in the filename and in its contents, so it is never confused with the real thing later.

**Confirm what a file actually is before tracking it.** "Just track it, it is harmless" is only safe if the file really is a placeholder; compare its contents against the real one before committing.

## A brand-new file errors loudly when a module references it by path

Measured 2026-10-19: a new patch file added next to a module and referenced as `patches = [ ./some-new-patch ]` made `nix eval --raw ".#nixosConfigurations.<host>.config.programs.<name>.package.drvPath"` fail with `Path '<relative path>' in the repository "<repo path>" is not tracked by Git.` Tracking the file fixed it, and the same eval then returned the drv path.

So the silent-miss case above applies to files read through `pathExists`/`readFile`. A path that gets copied into the store as a derivation input gives a loud error instead. One passing eval of one attribute does not clear the other attributes that reference the file. Removing a file needs nothing special. When adding a file and checking it with `.#`, make sure it is tracked first (`git add`).

## Other things that break the same way

Any option defaulting from `builtins.pathExists`/`readFile` on a repo-relative path that is gitignored. Also anything reading generated-but-ignored artifacts. If it must stay out of git and `.#` must work, the value has to come from somewhere flake eval can reach.

## Related cairns

- [[nix-flake-show-works]]
