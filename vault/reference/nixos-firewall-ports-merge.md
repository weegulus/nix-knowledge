---
source: cairns/nixos-firewall-ports-merge.md
tags: [nixos, firewall, nftables, module-system, networking, allowedTCPPorts]
type: reference
status: migrated
verified: 2026-09-10
---

# nixos-firewall-ports-merge

> networking.firewall.allowedTCPPorts is a MERGED list. A module setting it to [ ] does not close anything, because other modules append to the same option. Reading one module's empty list and concluding the LAN is firewalled off is wrong.

Measurement basis (2026-09-10): the modules of a NixOS configuration that touch the firewall were found with `rg 'openFirewall|allowedTCPPorts|allowPing|trustedInterfaces'`. Listener state was confirmed with `ss -lntp`. The live nftables ruleset was NOT read: `nft list ruleset` returns zero lines as non-root.

## The trap

A networking module that sets `allowedTCPPorts = [ ]` and `allowedUDPPorts = [ ]` can read like a locked door. The obvious reading is that nothing on the physical LAN can reach the host. **That reading is wrong.**

## Why: the option is a merged list, not an assignment

NixOS merges list-typed options across every module that sets them. `allowedTCPPorts = [ ]` in one file contributes nothing to the union; it does not constrain what other files add. If two other modules add ports to it, those ports are open on every non-trusted interface, and `ss -lntp` shows the services bound on all interfaces.

Note also that `services.<name>.openFirewall = true` sitting a few lines under the empty list is the tell that the list was never meant to be exhaustive. Options like `openFirewall` contribute ports from wherever they are set.

## The generalisation

**One module's value for a mergeable option is a contribution, not a conclusion.** Before claiming a port is shut, `rg` the whole config for every module that touches the option, and prefer observed behaviour over declared config. Same shape as [[empty-grep-is-not-absence]]: reading one file and not finding the port is a fact about the file, not about the firewall.

An empty list in one module also says nothing about why an off-box probe gets no answer: establish the symptom first, then look for a mechanism.

## How to actually check

Cheapest to most authoritative:

1. `rg 'allowedTCPPorts|openFirewall' <config repo>` catches every contributing module.
2. `ss -lntp` proves what is bound, though not what the firewall permits.
3. Probe from an off-box client with a validated instrument (`nc -z` against a port you KNOW is closed, so you can tell a real block from a broken tool).
4. `nft list ruleset` is the authoritative answer, and it needs root. As an ordinary user it returns zero lines, which is silent and easy to mistake for "no rules".

## Related cairns

- [[empty-grep-is-not-absence]]
