---
source: cairns/lix-man-package-management-garbage-collection-in-use-roots.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-package-management-garbage-collection-in-use-roots

> lix 2.96.0 manual, package-management/garbage-collection.md: In-use roots -- Lix will also perform a best-effort detection of paths that are in use by running processes when scanning for garbage collection roots, to avoid removing pat...

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/package-management/garbage-collection.md`

### In-use roots

Lix will also perform a best-effort detection of paths that are in use
by running processes when scanning for garbage collection roots, to
avoid removing paths that are still needed by running processes.

Exact details vary between platforms, but the following will generally
be taken into account:

- Executables in the store that are currently running;
- Other files in the store that are mapped into a process's address space (e.g. shared libraries);
- Files in the store to which processes have open handles;
- Store paths found in processes' environment variables.

Note that this detection is susceptible to missing paths that may still be in use for multiple reasons:

- Time-of-check-to-time-of-use (TOCTTOU): new processes may appear
  after Lix has enumerated the currently running processes, and will
  not be taken into account;
- Access privileges: if the garbage collection is not running as the
  root user (this is typically the case for single-user
  installations), it will not be able to scan processes belonging to
  other users;
- Other types of references: store paths may be stored in parts of the
  filesystem (e.g. databases) or process memory (e.g. environment
  variables changed since the start of the process) that Lix does not
  scan.

For this reason, it is recommended to create explicit roots whenever
using store paths that aren't obtained from some existing explicit GC
root.

## Related cairns

- [[nix-reference]]
