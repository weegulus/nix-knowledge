---
source: cairns/nix-yaml-indent-trap.md
type: reference
status: migrated
verified: 2026-08-13
---

# nix-yaml-indent-trap

> A nested `''` block interpolated into a `''` YAML heredoc dedents to column 0 and silently corrupts the YAML. The fix is to never nest: build the section as a list of lines, each carrying its own literal indent, joined with newlines.

Reproduced in an isolated nix build on 2026-08-13. The fixed version was re-rendered and confirmed uniform.

## The trap

Nix strips the common leading indentation of a `''...''` string. When an **inner** `''` block is interpolated into an **outer** `''` block, the inner one gets dedented on its own terms, and its first line lands at the `${` position while later lines keep their own relative indent. In YAML that silently produces mixed indentation, which is malformed.

**Isolated repro, built and read back:**

```nix
''
  runcmd:
    - swapoff -a
  ${lib.optionalString cond ''
    - mkdir -p /etc/apt/keyrings
      - apt-get update''}
''
```

renders as:

```yaml
runcmd:
  - swapoff -a
- mkdir -p /etc/apt/keyrings      # column 0 -- terminates the list
  - apt-get update
```

The `- mkdir` line escapes the `runcmd` sequence entirely. A strict consumer such as cloud-init rejects it, and the failure surfaces as a guest that boots without its configuration, not as a build error.

## The fix: build lines, never nest

Emit the whole section as a **list of strings, each carrying its own literal indent**, joined with `"\n"`, and interpolate that on a line of its own. A sketch: define `runcmdBlock` as `lib.concatStringsSep "\n"` over a list whose first element is the string `"  - swapoff -a"`, add the conditional lines (`"  - mkdir -p /etc/apt/keyrings"` and `"  - apt-get update"`) with `lib.optionals cond`, and write each string with its full indent. Then place `${runcmdBlock}` on a line of its own directly under `runcmd:` in the outer `''` string.

Every line's indentation is explicit and survives the outer dedent unchanged. The same pattern works for `write_files`, `packages`, or any conditional YAML sequence.

## Why it keeps recurring

The lesson is not "indentation is tricky". It is that **a conditional block inside a `''` YAML heredoc is a known-bad construct**, and the next conditional section is easy to write as a nested `''` again out of habit. Reach for the list-of-lines builder every time, without re-deriving it.

## How to catch it

Nix builds fine and the module evaluates fine. The only way to see it is to **render the artifact and read it**: build the derivation (for example with `nix build --impure --no-link --print-out-paths --expr '<the derivation>'`) and read the generated file from the output, extracting it first if it is packed inside an image or archive.

Never trust that a generated config is well-formed because the build succeeded.

Sibling trap, different mechanism: a literal `''` inside a `''` string terminates it, see [[nix-multiline-string-quotes]].

## Related cairns

- [[nix-multiline-string-quotes]]
- [[nix-attrset-yaml-alphabetical]]
