+++
name = "nixpkgs-man-hooks-python"
description = "nixpkgs manual, hooks/python.section.md: Python -- Adds the `python.sitePackages` subdirectory (i.e."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/python.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#setup-hook-python

# Python {#setup-hook-python}

Adds the `python.sitePackages` subdirectory (i.e. `lib/pythonX.Y/site-packages`) of each build input to the `PYTHONPATH` environment variable.
