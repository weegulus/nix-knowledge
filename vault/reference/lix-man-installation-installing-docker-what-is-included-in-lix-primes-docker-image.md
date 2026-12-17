---
source: cairns/lix-man-installation-installing-docker-what-is-included-in-lix-primes-docker-image.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-installation-installing-docker-what-is-included-in-lix-primes-docker-image

> lix 2.96.0 manual, installation/installing-docker.md: What is included in Lix's Docker image? -- The official Docker image is created using [nix2container] (and not with `Dockerfile` as it is usual with Docker images).

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/installation/installing-docker.md`

# What is included in Lix's Docker image?

The official Docker image is created using [nix2container]
(and not with `Dockerfile` as it is usual with Docker images). You can still
base your custom Docker image on it as you would do with any other Docker
image.

[nix2container]: https://github.com/nlewo/nix2container

The Docker image is also not based on any other image and includes the nixpkgs
that Lix was built with along with a minimal set of tools in the system profile:

- bashInteractive
- cacert.out
- coreutils-full
- curl
- findutils
- gitMinimal
- gnugrep
- gnutar
- gzip
- iana-etc
- less
- libxml2
- lix
- man
- openssh
- sqlite
- wget
- which

## Related cairns

- [[nix-reference]]
