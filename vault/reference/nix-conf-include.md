---
source: cairns/nix-conf-include.md
tags: [nix, nix.conf, include, secrets, agenix, access-tokens, extraOptions, checkConfig]
type: reference
status: migrated
verified: 2026-08-31
---

# nix-conf-include

> How to get a secret into nix.conf without putting it in the world-readable /etc/nix/nix.conf: nix.extraOptions with a bare `!include <runtime path>`. On nix 2.34.8 a missing !include target is silently ignored (so it survives the build-time checkConfig), and `!include?` is a syntax error -- the opposite of what you would guess.

Every claim here was tested 2026-08-31 against nix 2.34.8 via `NIX_USER_CONF_FILES` and `nix config show`. The real `pkgs.formats.nixConf` derivation was built from a nixpkgs pin with `checkConfig`/`checkAllErrors` true and an include pointing at a path absent from the sandbox, and `nix.extraOptions` was read in that nixpkgs (`nixos/modules/config/nix.nix`).

The problem: `nix.settings.access-tokens` is a NixOS option, and everything under `nix.settings` lands verbatim in `/etc/nix/nix.conf`, which is **world-readable** and lives in the nix store. Any credential put there is public on the machine. So you cannot set a github token that way.

The fix: nix.conf carries only a pointer, and the actual credential is a runtime-decrypted file (for example one decrypted by agenix). In NixOS that is `nix.extraOptions` containing a single line, `!include <path of the decrypted secret>`.

The decrypted file's payload is a **nix.conf fragment**, not a bare token:

```
access-tokens = github.com=<token>
```

## The two things that are backwards from what you would assume

Both tested live on **nix 2.34.8** using `NIX_USER_CONF_FILES` pointed at scratch conf files.

**`!include <missing path>` is silently ignored.** No error, no warning, nix just carries on:

```
$ NIX_USER_CONF_FILES=.../hard.conf nix config show   # hard.conf: !include /nonexistent/nope.conf
warn-large-path-threshold = 0
warn-short-path-literals = false
  (exit 0, no error)
```

**`!include?` is a hard syntax error.** The optional-include form does NOT exist in nix 2.34.8:

```
error: syntax error in configuration line '!include? /nonexistent/nope.conf' in ".../soft.conf"
```

So: **always use plain `!include`.** The instinct to reach for `!include?` "so it does not break when the secret is absent" is exactly wrong -- the `?` is what breaks it, and the bare form already tolerates absence.

Relative include paths resolve against the including file's directory (confirmed: an `inc.conf` next to `main.conf` was picked up by `!include inc.conf`).

## It survives the NixOS build-time config check

`nix.checkConfig` (default true) makes the nix.conf derivation validate itself by parsing the generated file at BUILD time, inside a sandbox where the runtime secret path definitely does not exist. Because a missing include is a no-op, this passes. This was proven by building the real generator (`pkgs.formats.nixConf` with `package = pkgs.nix`, `checkConfig = true`, `checkAllErrors = true`, and an `!include` of a nonexistent runtime path in `extraOptions`) rather than by reasoning about it. It built clean. The output puts `extraOptions` last, after all settings, which matters because later nix.conf lines win.

`nix.extraOptions` is `types.lines`, "Additional text appended to nix.conf" (`nixos/modules/config/nix.nix:191` in the tested nixpkgs), and the generator call is at `:82-92`.

## Who reads it

**nix itself** reads `access-tokens` out of nix.conf unconditionally. Side benefit: once this was in place, `nix config show` reported a populated `access-tokens`, so nix's own `fetchTree`/flake fetches went from anonymous to authenticated with no extra work.

Other tools that scrape nix.conf for tokens may be more lenient than nix (one such scraper was observed to follow `!include` to depth 16 and strip a leading `?` off the target, so it tolerated `!include?` even though nix rejects it). Do not let a tool's leniency fool you into writing a form nix rejects.

## Why this shape and not the alternatives

- plaintext in `nix.settings.access-tokens`: leaks into a public repo AND a world-readable file.
- an encrypted file kept outside the repo, referenced by absolute path: **pure eval forbids it.** Tested with a scratch flake: `error: access to absolute path '/.../blob.age' is forbidden in pure evaluation mode (use '--impure' to override)`. You would have to run every rebuild `--impure`.
- `environment.sessionVariables.GITHUB_TOKEN`: exports the credential to every process in the session, and does nothing for nix itself.

The `!include` shape keeps the ciphertext in the repo (fine, it is ciphertext), the plaintext in `/run` at 0400, and nothing sensitive in the store.

## Related cairns

- [[agenix-authoring]]
- [[agenix-secret-content-stale]]
