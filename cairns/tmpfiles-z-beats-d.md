+++
name = "tmpfiles-z-beats-d"
description = "systemd-tmpfiles: a Z line beats a d line on the same path regardless of line order, and d still creates the dir; no Duplicate-line warning since that dedup is cross-file only."
type = "reference"
tags = ["systemd", "tmpfiles", "nixos", "ownership"]
related = []
status = "migrated"
verified = 2026-09-01
+++

Measured by running real `systemd-tmpfiles --create` on scratch dirs in both line orders plus the absent-dir case, and by reading the `tmpfiles.d(5)` ordering paragraph. Re-confirmed 2026-09-01 by layering a second `Z` over an upstream `d` on a service state directory: the wrong-owner files inside were repaired, `resetup` exited 0, and there was no duplicate-line warning.

Layering a `Z` (recursive chown) on top of an upstream module's `d` (create dir) for the same path is safe. Tested, not assumed.

## What the man page says

`tmpfiles.d(5)`, the ordering paragraph:

> All configuration files are sorted by their filename in lexicographic order, regardless of which
> of the directories they reside in. If multiple **files** specify the same path, the entry in the
> file with the lexicographically earliest name will be applied ... All other conflicting entries
> will be logged as errors. ... Except for those cases, the files/directories are processed in the
> order they are listed.

Read literally that suggests line order matters within a file. It does not, for `Z` vs `d`.

## What actually happens

Real `systemd-tmpfiles --create` against throwaway dirs, a pre-seeded `0600` file inside each:

| conf order | resulting dir mode | resulting file mode |
|---|---|---|
| `Z <p> 0755` then `d <p> 0711` | 755 | 755 |
| `d <p> 0711` then `Z <p> 0755` | 755 | 755 |

`Z` wins both ways and recurses into the contents both ways. The `d` line's mode never survives.

Third case, path absent, `Z` listed first: `d` still created it. So a `Z` sitting above the `d` that creates the directory does not break first-boot creation, even though `Z` itself is documented as only acting "if it exists".

No `Duplicate line for path ..., ignoring` warning in any case. That dedup is cross-file. When a persistence (impermanence) module generates its own tmpfiles file, it is what produces a `<module>.conf:<line>: Duplicate line for path "<path>"` message in the journal, not same-file `Z`/`d` pairs.

## Why this matters

It means you can bolt a recursive-ownership fix onto a service whose upstream nixpkgs module already declares its dirs, without forking or overriding the module. Add:

```nix
systemd.tmpfiles.rules = [ "Z /var/log/<svc> - <user> <group> - -" ];
```

Leave the mode field `-` so the upstream `d` line's mode still governs and only ownership gets repaired. Fixing one d-managed path in a module does nothing for the module's other d-managed paths, so add one `Z` per tree that needs it. A module can declare `d` for several paths and leave out the one a helper actually writes to, so check where the service really writes before deciding which trees need a `Z`.

## Test recipe (no sudo)

`systemd-tmpfiles --create <file>` works unprivileged as long as every path in the file is one you own, so ordering questions like this are cheap to settle against the real binary instead of reasoning from the man page:

```bash
mkdir -p /scratch/a && chmod 700 /scratch/a && touch /scratch/a/stale && chmod 600 /scratch/a/stale
printf 'Z /scratch/a 0755 - - - -\nd /scratch/a 0711 - -\n' > /scratch/a.conf
systemd-tmpfiles --create /scratch/a.conf
stat -c %a /scratch/a /scratch/a/stale
```

`--dry-run` is useless for this: it prints the `d` creation and stays silent about `Z`, so it looks like `Z` was dropped when it was not. Run it for real on paths you own.
