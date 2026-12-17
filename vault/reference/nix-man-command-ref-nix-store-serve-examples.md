---
source: cairns/nix-man-command-ref-nix-store-serve-examples.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-store-serve-examples

> nix 2.35.6+jobserver (live) manual, command-ref/nix-store/serve.md: Examples -- To turn a host into a build server, the `authorized_keys` file can be used to provide build access to a given SSH public key:

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/serve.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/serve.html

# Examples

To turn a host into a build server, the `authorized_keys` file can be
used to provide build access to a given SSH public key:

```console
$ cat <<EOF >>/root/.ssh/authorized_keys
command="nice -n20 nix-store --serve --write" ssh-rsa AAAAB3NzaC1yc2EAAAA...
EOF
```

## Related cairns

- [[nix-reference]]
