---
source: cairns/lix-man-installation-installing-docker.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-installation-installing-docker

> lix 2.96.0 manual, installation/installing-docker.md: Using Lix within Docker -- Lix is available on the following two container registries: - ghcr.io/lix-project/lix - git.lix.systems/lix-project/lix To run the latest stable release of L...

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/installation/installing-docker.md`

# Using Lix within Docker

Lix is available on the following two container registries:
- [ghcr.io/lix-project/lix](https://ghcr.io/lix-project/lix)
- [git.lix.systems/lix-project/lix](https://git.lix.systems/lix-project/-/packages/container/lix)

To run the latest stable release of Lix with Docker run the following command:

```console
~ » sudo podman run -it ghcr.io/lix-project/lix:latest
Trying to pull ghcr.io/lix-project/lix:latest...

bash-5.2# nix --version
nix (Lix, like Nix) 2.90.0
```

## Related cairns

- [[nix-reference]]
