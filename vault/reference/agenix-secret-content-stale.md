---
source: cairns/agenix-secret-content-stale.md
tags: [agenix, secrets, systemd]
type: reference
status: migrated
verified: 2026-07-27
---

# agenix-secret-content-stale

> Changing an agenix secret's content (same .age path) does not restart the units that consume it on a NixOS switch, so the running system keeps the old decrypted value until the units are restarted by hand.

After re-editing an agenix secret and running a NixOS switch, a oneshot unit that renders a settings file from that secret is not re-run: its journal still shows the run from boot. The new decrypted secret lands under `/run/agenix`, but the file the oneshot generated under `/run` still holds the old (for example blank-secret) version until the oneshot and the service reading it are restarted by hand.

## The mechanism

Editing an agenix `.age` file changes the *decrypted contents* at `/run/agenix/<name>`, but the consuming service's unit definition is usually unchanged. The `environmentFile` or secret path is a constant string, and `restartTriggers` key on store paths and derivations, not on decrypted runtime content. So on a switch, systemd sees no reason to restart the unit, and any service that read the secret at boot keeps running against the stale value. It is worse for oneshots with `RemainAfterExit = true`: they already "succeeded" and will not re-run to regenerate their output.

**Symptom:** the secret was fixed and the system rebuilt, but the running system behaves exactly as before. The config generated under `/run` is stale.

**How to confirm:** run `journalctl -u <unit>` and compare the unit's last run timestamp against the time of the rebuild. If it did not re-run, this is the cause.

## Fix

Restart the consuming units by hand, in dependency order: first the oneshot that renders the settings file (it regenerates the file with the now-present environment variable), then the service that reads it. A full reboot also self-heals, since everything runs fresh after agenix decrypts. This holds for any agenix-backed service where secret content changes without a change to the module.

## Related: the identity going stale

The above is about a secret's *content* changing. A different failure lives one layer down. When `age.identityPaths` points at the SSH host key, **the SSH host key is the agenix identity**.

- If that key is missing, agenix fails **silently at boot**. Consuming units come up without their secret rather than reporting why.
- A new machine means a new host key, so **every secret needs `agenix -r`** before that host can read any of them. Adding the recipient to `secrets.nix` does nothing on its own -- the files have to be re-encrypted.
- Putting the same host key back in place is what lets an existing secret set survive a reinstall.

## Related cairns

- [[searx-secret-envfile]]
