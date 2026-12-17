+++
name = "nix-setting-eval-max-fibers"
description = "nix.conf setting eval-max-fibers -- The maximum number of fibers that the multi-threaded evaluator keeps in existence at the same time."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-eval-max-fibers"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: eval-max-fibers

`eval-max-fibers = ...` in nix.conf, `--eval-max-fibers` / `--option eval-max-fibers ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | yes | `0` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (determinate 3.24.5-main.59ec5e4)

The maximum number of fibers that the multi-threaded evaluator keeps in existence at the same time.

Each work item (e.g. an attribute evaluated by `nix search` or `nix flake show`) runs on its own fiber, which has its own stack.
When a fiber blocks on a value that is being evaluated by another thread, it is suspended and its worker thread starts the next work item on a new fiber.
A suspended fiber is always resumed by the thread that started it, so this limit is applied per evaluation thread (see `eval-cores`): each thread may keep at most `eval-max-fibers / eval-cores` fibers (but at least one) in existence, and when it reaches that limit, it only resumes its suspended fibers instead of starting new work items.
Lower values reduce memory usage and page faults; higher values allow more work to be in progress at the same time.

The value `0` means four fibers per evaluation thread.
