---
source: cairns/adguardhome-config-mechanics.md
tags: [adguard, adguardhome, nixos, nixpkgs, yaml, yaml-merge, bcrypt, auth, DynamicUser, declarative]
type: reference
status: migrated
verified: 2026-09-04
---

# adguardhome-config-mechanics

> How the nixpkgs services.adguardhome module and AdGuard Home 0.107.78 treat config: no users block means an unauthenticated API, mutableSettings replaces lists wholesale, and AdGuard rewrites its own config file.

Measured 2026-09-04 against AdGuard Home 0.107.78 from a locked nixpkgs. The binary was run on high ports with and without a `users` block, and `/control/status` and `/control/login` were queried with curl. The yaml-merge list behaviour was tested directly with two hand-written yaml files. The module source is `nixos/modules/services/networking/adguardhome.nix`. The `FilterYAML`, `webUser`, `dnsConfig` structs and the config defaults were read from the AdguardTeam/AdGuardHome repo at tag v0.107.78.

Three behaviours matter: a missing `users` block disables authentication, list merging replaces rather than appends, and the daemon rewrites its own config file.

## No `users` block means no auth at all

Not "a setup wizard". Not "locked out". **Open.** Measured on a real instance with the key absent:

```
[info] warning: no users in the configuration file; authentication is disabled

curl /control/status   -> 200, full JSON body
curl /control/profile  -> 200
```

Since `services.adguardhome.settings` does not declare `users`, a fresh declarative deployment starts with an unauthenticated admin API. If the web port is reachable from an interface the firewall trusts, every peer on that network can repoint the DNS for everyone who uses the resolver until a user is configured. That window is real and it is easy to not notice, because the UI looks normal.

`mkpasswd -m bcrypt` output is accepted as the `password` of an entry in a `users:` list (each entry has `name` and `password`, with a `$2b$05$...` hash). Verified both ends:

```
unauth /control/status   -> 401
correct password login   -> 200
wrong password login     -> 403
```

`$2b$` works, and cost 5 (`mkpasswd`'s default when `-R` is omitted) is accepted -- weak, but not rejected. Pass `-R 10` for a higher cost.

Declaring `users` in nix puts the bcrypt hash in the world-readable nix store. With `mutableSettings = true` the block can live only in the state file, where it survives every rebuild (see below), which keeps the hash out of the store. Declaring it is forced only by `mutableSettings = false`, and an immutable end-state therefore needs a secrets mechanism such as agenix first.

## yaml-merge replaces lists, deep-merges maps

The module's mutable path is:

```
AdGuardHome -c $STATE/AdGuardHome.yaml --check-config
yaml-merge $STATE/AdGuardHome.yaml <nix configFile> > tmp && mv tmp $STATE/...
```

Measured with two hand-written files:

```
a.yaml filters: [A, B]  +  b.yaml filters: [C]      ->  filters: [C]
a.yaml dns.port: 53     +  b.yaml dns.bind_hosts    ->  both kept
```

Two consequences, both load-bearing:

- **Anything added in the web UI to a list that nix declares gets wiped on the next restart.** Declaring `filters` in nix makes the nix config authoritative, which is usually intended -- but it means the UI is a scratchpad, not a source of truth, and any UI change to a declared list has to be copied into the nix config before the next rebuild.
- **Keys present only in the state file survive forever**, because nix has nothing to overwrite them with. That is why `users` is safe to hand-edit once.

## AdGuard rewrites the file itself

The module's own comment flags half of it:

```
# Note: --check-config has the side effect of modifying the file at rest!
```

But the daemon also writes a full normalised config out on its own. A config started minimal can later have keys such as `users: []` materialised into it, and a `users:` block appended by hand then collides with it: the next start fails with `mapping key "users" already defined`.

**So do not append to a config file while the service is running.** Edit it stopped, or edit the key that is already there. Measured caveat in the other direction: a `systemctl stop` did **not** clobber a hand-edited `users` block, so the rewrite is not unconditional-on-shutdown. When it writes is still UNKNOWN.

Also: editing the file changes nothing until a restart. AdGuard reads config at start only. `NRestarts` staying at 0 with an old `ExecMainStartTimestamp` is the tell.

## The derivation runs AdGuard's own validator

```nix
  configFile = (settingsFormat.generate "AdGuardHome.yaml" settings).overrideAttrs (_: {
    checkPhase = "${cfg.package}/bin/AdGuardHome -c $out --check-config";
  });
```

**If the config derivation builds, AdGuard validated it.** That is a cheap pre-flight -- reconstruct that derivation and `nix build` it to catch a bad key before a rebuild, instead of finding out from a crash loop. Rendering it and reading it back also catches the class of bug where a config builds but is not correct.

Schema keys worth having on hand, read from the v0.107.78 structs rather than guessed: `dns.bind_hosts` (list of addrs), `dns.port`, `dns.upstream_dns`, `dns.bootstrap_dns`, `dns.ratelimit`, `dns.use_private_ptr_resolvers`, `dns.cache_optimistic`, `dns.serve_plain_dns`, `filtering.*`, `querylog.{enabled,file_enabled,interval,size_memory}`, `statistics.{enabled,interval}`, `filters[].{id,enabled,url,name}`, `users[].{name,password}`.

## Defaults that bite

From the `configuration` literal in `internal/home/config.go`:

- **`Ratelimit: 20`**, bucketed by `/24` for v4. Fine for one desktop, wrong for a shared resolver -- a browser burst from one device trips it. Set `ratelimit = 0`.
- **`UsePrivateRDNS: true`** with an empty `local_ptr_upstreams`, which falls back to the OS resolver. If the OS resolver is this same daemon, that is a loop. Set `use_private_ptr_resolvers = false` unless there is a real private PTR upstream.
- **`QueryLog.Interval: 90 days`**, `FileEnabled: true`. On a small or ephemeral disk that is a slow disk fill. On any host it is 90 days of every device's browsing.
- **`Filters`** defaults to AdGuard DNS filter enabled + AdAway disabled. Declaring `filters` replaces both.

## Nix list order survives, key order does not

Per [[nix-attrset-yaml-alphabetical]], attrsets serialise A-Z and `pkgs.formats.yaml` has no toggle. That does **not** bite `filters`, because it is a nix *list* and lists keep order -- only the keys inside each entry get sorted, which AdGuard does not care about. Confirmed by rendering the real derivation and reading it back: the order of the `filters` entries is preserved exactly as written.

## Reading a filter list from JSON

`builtins.fromJSON (builtins.readFile ./filters.json)` reads a filter list into nix, so a JSON file of filter entries can be the source for the declared `filters`. Narrow each entry to `id name url enabled` before saving. `FilterYAML` marks `RulesCount` and `LastUpdated` as `yaml:"-"`, so the API returns fields the config schema does not want.

The API takes HTTP basic auth (`200` / `401`), so a client needs no cookie handling.

## Related cairns

- [[systemd-sandbox-af-unix]]
- [[nix-attrset-yaml-alphabetical]]
