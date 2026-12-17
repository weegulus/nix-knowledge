---
source: cairns/nix-lib-systems-inspect-patterns-isunix.md
tags: [nix-ref-generated, nix-ref-libdata, isunix]
type: reference
status: active
verified: 2026-12-08
---

> lib.systems.inspect.patterns.isUnix -- 6 systems

# lib.systems.inspect.patterns.isUnix

```json
[
  {
    "kernel": {
      "families": {
        "bsd": {
          "name": "bsd"
        }
      }
    }
  },
  {
    "kernel": {
      "families": {
        "darwin": {
          "name": "darwin"
        }
      }
    }
  },
  {
    "kernel": {
      "execFormat": {
        "name": "elf"
      },
      "families": {},
      "name": "linux"
    }
  },
  {
    "kernel": {
      "execFormat": {
        "name": "elf"
      },
      "families": {},
      "name": "solaris"
    }
  },
  {
    "kernel": {
      "execFormat": {
        "name": "pe"
      },
      "families": {},
      "name": "cygwin"
    }
  },
  {
    "kernel": {
      "execFormat": {
        "name": "elf"
      },
      "families": {},
      "name": "redox"
    }
  }
]
```

## Related cairns

- [[nix-reference]]
