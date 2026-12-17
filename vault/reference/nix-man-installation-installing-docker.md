---
source: cairns/nix-man-installation-installing-docker.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-installation-installing-docker

> nix 2.35.6+jobserver (live) manual, installation/installing-docker.md: Using Nix within Docker -- To run the latest stable release of Nix with Docker run the following command:

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/installation/installing-docker.md`
url: https://nix.dev/manual/nix/latest/installation/installing-docker.html

# Using Nix within Docker

To run the latest stable release of Nix with Docker run the following command:

```console
$ docker run -ti docker.io/nixos/nix
Unable to find image 'docker.io/nixos/nix:latest' locally
latest: Pulling from docker.io/nixos/nix
5843afab3874: Pull complete
b52bf13f109c: Pull complete
1e2415612aa3: Pull complete
Digest: sha256:27f6e7f60227e959ee7ece361f75d4844a40e1cc6878b6868fe30140420031ff
Status: Downloaded newer image for docker.io/nixos/nix:latest
35ca4ada6e96:/# nix --version
nix (Nix) 2.3.12
35ca4ada6e96:/# exit
```

> If you want the latest pre-release you can use ghcr.io/nixos/nix and view them at https://github.com/nixos/nix/pkgs/container/nix

## Related cairns

- [[nix-reference]]
