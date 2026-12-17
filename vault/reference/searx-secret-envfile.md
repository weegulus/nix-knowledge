---
source: cairns/searx-secret-envfile.md
type: reference
status: migrated
verified: 2026-07-27
---

# searx-secret-envfile

> SearXNG's NixOS `services.searx.environmentFile` is a systemd EnvironmentFile, so the secret MUST be a `SEARX_SECRET_KEY=<hex>` line. A bare value makes envsubst blank it, secret_key becomes YAML null, and the result is 'Invalid settings.yml' and a 500.

Measured 2026-07-27: the exact swallowed error was reproduced by loading the generated settings as the searx user with `logging.ERROR` enabled, which printed `server.secret_key: The value has to be one of these types/values: str`.

The NixOS searx module generates `settings.yml` at boot via `searx-init`, which runs `envsubst` over the settings and replaces `$SEARX_SECRET_KEY` (from `server.secret_key = "$SEARX_SECRET_KEY"`) with the env var. That var comes from `environmentFile`, which is a **systemd EnvironmentFile**, and it only defines variables from `NAME=value` lines.

**The trap:** if the secret file (for example one decrypted by a secrets manager) contains a BARE value (just the hex, with no `SEARX_SECRET_KEY=` in front), systemd defines nothing. envsubst then substitutes `$SEARX_SECRET_KEY` with an empty string, the YAML line becomes `secret_key:` (null), and SearXNG's `apply_schema` rejects it, because `secret_key` must be `str` and null fails. The result is `ValueError: Invalid settings.yml`, the uwsgi vassal cannot load `searx.webapp`, and every request returns 500.

**The diagnosis that works:** the schema error is logged via `logger.error` and then swallowed by a generic raise, so it does NOT reach the journal by default. Load the real settings as the searx user with logging forced on:

```
sudo -u searx env SEARXNG_SETTINGS_PATH=/run/searx \
  <searx-python-env>/bin/python3 -c "import logging; logging.basicConfig(level=logging.ERROR); import searx"
```

That prints the exact `KEY: <problem>` line.

**The fix:** the secret content must be exactly `SEARX_SECRET_KEY=<hex>` on one line.

## Related cairns

- [[agenix-secret-content-stale]]
