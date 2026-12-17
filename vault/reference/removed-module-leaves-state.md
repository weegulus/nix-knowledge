---
source: cairns/removed-module-leaves-state.md
tags: [preservation, persist, nixos, cleanup, uid, state]
type: reference
status: migrated
verified: 2026-08-08
---

# removed-module-leaves-state

> Deleting a NixOS module does not delete its persisted state or its uid/gid map entries; on an impermanence or preservation setup the leftovers survive indefinitely.

Removing a service from a NixOS config removes the **module**. It does not remove:

1. the service's state directory under the persistent storage root (for example `/persist`). Preservation stops managing it, so it sits there unowned by anything
2. the service's entry in `/var/lib/nixos/uid-map` and `gid-map`, which are **append-only**

Both survive rebuilds, reboots and generation GC. Nothing reaps them.

## The id maps never delete

`nixos/modules/config/update-users-groups.pl`:

```perl
11:  my $uidMap = -e $uidMapFile ? decode_json(read_file($uidMapFile)) : {};
264:     $uidMap->{$name} = $u->{uid};        # only inside the loop over DECLARED users
284: updateFile($uidMapFile, to_json($uidMap, {canonical => 1}));
```

The map is loaded once, only ever added to, and written back whole. There is no delete path in the script. A name that stops being declared is never rewritten and never removed.

Worse, line 107 then treats those entries as reserved:

```perl
$uidsPrevUsed{$_} = 1 foreach values %{$uidMap};
```

so dead services keep holding numbers against future allocation. A dead entry can also collide with the uid of a live service, which makes an unrelated uid-drift problem harder to read.

## What lingers

Leftover state directories are typically small but can hold live credentials (session tokens, API keys) in a config file or database: "I removed that module months ago" feels like it is gone and is not. A stale copy from a `DynamicUser` era also stays under `<persist root>/var/lib/private/`, while a static-user service uses `/var/lib/<name>`.

## The rule

Removing a module is half the job on a preservation setup. The other half is two checks. For state, run `ls -la` on `<persist root>/var/lib/<svc>` and on `<persist root>/var/lib/private/<svc>`. For id map corpses, load `/var/lib/nixos/uid-map` as JSON with `python3` (`json.load`) and print the entries whose name contains the service name.

A sweep for the general case: any file on the persistent storage whose uid has no passwd entry renders as a bare number, so `%U` and `%u` printing the same string is the tell. Run `find` over the persist root with `-xdev -printf '%U %u %p\n'` and filter the output with `awk '$1==$2'`.

Validate that sweep before trusting an empty result, see [[empty-grep-is-not-absence]]. It will not catch root-owned leftovers (`0 root` never matches). For those, inspect `<persist root>/var/lib/private/` directly, since `DynamicUser` state lands there and stays after a service moves to a static user.

"Fully removed" written from a config diff is a claim about the config only. Check the disk before saying it.

## Related cairns

- [[preservation]]
- [[empty-grep-is-not-absence]]
