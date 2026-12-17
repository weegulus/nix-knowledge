---
source: cairns/preservation-bare-string-root.md
tags: [preservation, nixos, persist, ownership, privateusers, statedirectory]
type: reference
status: migrated
verified: 2026-09-01
---

# preservation-bare-string-root

> A bare string in preservation's `directories` list silently defaults to root:root 0755, because the coercion supplies defaultOwner = "root"; an attrset with user/group does not. A root-owned top directory is a declaration, not drift, and it does not break services running with PrivateUsers=yes.

Measured 2026-09-01: `options.nix` and `lib.nix` were read from the pinned preservation source in the store, and `config.preservation.preserveAt` was evaluated for the authoritative list of generated declarations.

## The mechanism, from source

`options.nix` coerces a bare string, and the submodule supplies the default owner:

```nix
coercedTo str (d: { directory = d; }) (submodule [
  { _module.args.defaultOwner = "root"; ... }
  directoryPath
])
```

So `"/var/lib/myservice"` becomes `{ directory = ...; }` with `user = "root"`, group = root's primary group, `mode = "0755"`. The per-user `users.<name>.directories` lists instead set `defaultOwner = attrs.config.username`.

`lib.nix` (`mkTmpfilesRules`) then emits `.d` rules for **both** the persistent-storage source and the mountpoint, both taking the same user/group/mode.

**Because tmpfiles `d` is not recursive (it adjusts only the named directory; `Z` is the recursive form), converting a bare string to an attrset changes ONLY the top directory, on both sides. Existing contents are untouched.**

## What this means

A bare string for a service that does NOT run as root gives a root:root top directory. That is a declaration being honoured, not drift: the generated tmpfiles declarations say root:root, so root:root is what lands on disk. Bare strings are correct for services that do run as root. The real inconsistency is only stylistic, when some non-root services sit as bare strings in the same list where others are attrsets.

## Why it is not broken, proven not assumed

The obvious worry is that a non-root service cannot create entries in a root-owned 0755 parent. Any service that writes directly into its state directory is the test case.

File birth times settle it: if the service started at T and its new files have birth times seconds after T inside the root:root parent, creating an entry succeeded despite the ownership. Creating an entry requires write on the parent.

The reason is `PrivateUsers=yes`, which a number of upstream nixpkgs service modules set (not the user configuration). The service runs in a user namespace with uid mapping, so **the host-side ownership is not what the service operates under**. Do not diagnose these dirs from the host view alone. Check which services set it by evaluating the unit configs.

Also note that a service need not have a `StateDirectory` at all. Where it does, `StateDirectory=` recursively chowns when the top dir's owner does not match the unit's User/Group, and skips entirely when it matches (systemd 261.2 man page, systemd.exec).

## Apply

Converting such entries to attrsets is a **consistency choice, not a fix**. Nothing is failing. If it is done, the change is limited to the top directory on both sides, and the services already work either way.

## Related cairns

- [[preservation]]
- [[impermanence-vs-preservation]]
