+++
name = "logrotate-files-list"
description = "NixOS services.logrotate.settings.<n>.files must be a list for multiple paths -- a space-joined string silently becomes one quoted literal path that matches nothing"
type = "reference"
tags = ["logrotate", "nixos", "nixpkgs", "logs", "silent-failure"]
related = []
status = "migrated"
verified = 2026-08-08
+++

`services.logrotate.settings.<name>.files` takes `either str (listOf str)`. If you hand it a single string with spaces in it, hoping it means "these two globs", you get a config that **silently rotates nothing, forever.** No error, no warning, logrotate exits 0 every run. The log it was meant to rotate grows without bound.

Verified 2026-08-08 by reading the nixpkgs logrotate module's `mkConf` generator and running logrotate 3.22.0 with `-d` against both config forms.

## The broken form

Take a service `myservice` with two log globs, and set `files = "/var/log/myservice/*.log /var/log/myservice/*.json";` on `services.logrotate.settings.myservice`. That is WRONG. The module renders it as one block header with the whole string in a single pair of double quotes, `"/var/log/myservice/*.log /var/log/myservice/*.json"`.

logrotate 3.22.0 (`logrotate -d`, real binary) then reports `considering log /var/log/myservice/*.log /var/log/myservice/*.json` followed by `does not exist -- skipping`.

One filename. The space is part of the name, not a separator.

## The fix

Make `files` a list with one element per glob: `"/var/log/myservice/*.log"` and `"/var/log/myservice/*.json"`. With the same binary and everything else unchanged, `logrotate -d` then prints a separate `considering log` line for each file that exists, with a real verdict for each (below threshold, or needs rotating).

## Why it happens (nixpkgs source, `nixos/modules/services/logging/logrotate.nix`)

```nix
mkConf = settings: ''
  ${lib.concatMapStringsSep "\n" (files: ''"${files}"'') (lib.toList settings.files)} {
```

`lib.toList` on a string gives a one-element list, so the whole string gets wrapped in **one** pair of double quotes. The option docstring even warns about it, just not loudly enough:

> The files are quoted with double-quotes in logrotate configuration, so globs and spaces are supported.

"Spaces are supported" means *inside a filename*. That is the trap -- it reads like reassurance that a space-separated list is fine, and it means the exact opposite.

## How to catch this class of bug

Do not trust that logrotate is working because the service is green. `logrotate.service` returning success proves nothing -- skipping a nonexistent path IS success. Dump the generated config out of the store and run the real binary against it in debug mode:

```bash
systemctl cat logrotate.service | grep -i exec        # get binary + conf paths out of the store
<logrotate-bin> -d -s /tmp/scratch.status <conf>      # -d writes nothing, -s to a throwaway state file
```

`-d` is read-only, so this is safe to run at any time without touching real state. Grep the output for `considering log` lines -- if the path printed there has a space in it, you have this bug.
