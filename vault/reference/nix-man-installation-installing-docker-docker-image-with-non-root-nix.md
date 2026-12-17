---
source: cairns/nix-man-installation-installing-docker-docker-image-with-non-root-nix.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-installation-installing-docker-docker-image-with-non-root-nix

> nix 2.35.6+jobserver (live) manual, installation/installing-docker.md: Docker image with non-root Nix -- If you would like to run Nix in a container under a user other than `root`, you can build an image with a non-root single-user installation of Nix by specify...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/installation/installing-docker.md`
url: https://nix.dev/manual/nix/latest/installation/installing-docker.html

# Docker image with non-root Nix

If you would like to run Nix in a container under a user other than `root`,
you can build an image with a non-root single-user installation of Nix
by specifying the `uid`, `gid`, `uname`, and `gname` arguments to `docker.nix`:

```console
$ nix build --file docker.nix \
    --arg uid 1000 \
    --arg gid 1000 \
    --argstr uname user \
    --argstr gname user \
    --argstr name nix-user \
    --out-link nix-user.tar.gz
$ docker load -i nix-user.tar.gz
$ docker run -ti nix-user
```

## Related cairns

- [[nix-reference]]
