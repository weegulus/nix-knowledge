---
source: cairns/nix-pkgs-datadog-integrations-core.md
tags: [nix-ref-generated, nix-ref-noogle, pkgs-datadog-integrations-core]
type: reference
status: active
verified: 2026-12-08
---

> pkgs.datadog-integrations-core -- datadog-integrations-core pkgs.datadog-integrations-core Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!

# pkgs.datadog-integrations-core

source: https://noogle.dev/f/pkgs/datadog-integrations-core/ (fetched 2026-12-08T03:59:09Z, noogle's nixpkgs master, not the pin this reference was generated from)

### datadog-integrations-core

## pkgs.datadog-integrations-core

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
extras:
    callPackage ../tools/networking/dd-agent/integrations-core.nix {
      extraIntegrations = extras;
    }

```

## Related cairns

- [[nix-reference]]
