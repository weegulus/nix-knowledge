---
source: cairns/lix-man-installation-multi-user-trusted-users.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-installation-multi-user-trusted-users

> lix 2.96.0 manual, installation/multi-user.md: Trusted users -- Trusted users are permitted to set any setting and bypass security restrictions on the daemon.

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/installation/multi-user.md`

### Trusted users

Trusted users are permitted to set any setting and bypass security restrictions on the daemon.
They are currently in widespread use for a couple of reasons such as remote builds (which we [intend to fix](https://git.lix.systems/lix-project/lix/issues/171)).

Trusted users are effectively root on Nix daemons running as root (the default configuration) for *at least* the following reasons, and should be thus thought of as equivalent to passwordless sudo.
This is not a comprehensive list.

- They may copy an unsigned malicious built output into the store for `systemd` or anything else that will run as root, then when the system is upgraded, that path will be used from the local store rather than substituted.
- They may set the following settings that are commands the daemon will run as root:
  - `build-hook`
  - `diff-hook`
  - `pre-build-hook`
  - `post-build-hook`
- They may set `build-users-group`.

  In particular, they may set it to empty string, which runs builds as root with respect to the rest of the system (!!).
  We, too, [think that is absurd and intend to not accept such a configuration](https://git.lix.systems/lix-project/lix/issues/242).
  It is then simply an exercise to the reader to find a daemon that does `SCM_CREDENTIALS` over a `unix(7)` socket and lets you run commands as root, and mount it into the sandbox with `extra-sandbox-paths`.

  At the very least, the Lix daemon itself (since `root` is a trusted user by default) and probably `systemd` qualify for this.
- They may set the `builders` list, which will have ssh run as root.
  We aren't sure if there is a way to abuse this for command execution but it's plausible.

Note that setting `accept-flake-config` allows arbitrary Nix flakes to set Nix settings in the `nixConfig` stanza.
Do not set this setting or pass `--accept-flake-config` while executing untrusted Nix language code as a trusted user for the reasons above!

## Related cairns

- [[nix-reference]]
