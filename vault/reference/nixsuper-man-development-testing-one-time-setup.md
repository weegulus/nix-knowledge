---
source: cairns/nixsuper-man-development-testing-one-time-setup.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixsuper-man-development-testing-one-time-setup

> nixsuper 2.35.0pre-b327961 manual, development/testing.md: One-time setup -- 1.

source: `/nix/store/qxln0kp6mi6v66958ipwdc9fcf47h8n7-source/doc/manual/source/development/testing.md`

### One-time setup

1. Have a GitHub account with a fork of the [Nix repository](https://github.com/NixOS/nix).
2. At cachix.org:
    - Create or log in to an account.
    - Create a Cachix cache using the format `<github-username>-nix-install-tests`.
    - Navigate to the new cache > Settings > Auth Tokens.
    - Generate a new Cachix auth token and copy the generated value.
3. At github.com:
    - Navigate to your Nix fork > Settings > Secrets > Actions > New repository secret.
    - Name the secret `CACHIX_AUTH_TOKEN`.
    - Paste the copied value of the Cachix cache auth token.

## Related cairns

- [[nix-reference]]
