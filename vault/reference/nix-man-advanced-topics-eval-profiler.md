---
source: cairns/nix-man-advanced-topics-eval-profiler.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-advanced-topics-eval-profiler

> nix 2.35.6+jobserver (live) manual, advanced-topics/eval-profiler.md: Using the `eval-profiler` -- Nix evaluator supports evaluation profiling>) compatible with `flamegraph.pl`.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/advanced-topics/eval-profiler.md`
url: https://nix.dev/manual/nix/latest/advanced-topics/eval-profiler.html

# Using the `eval-profiler`

Nix evaluator supports [evaluation](https://nix.dev/manual/nix/latest/language/evaluation.html)
[profiling](<https://en.wikipedia.org/wiki/Profiling_(computer_programming)>)
compatible with `flamegraph.pl`. The profiler samples the nix
function call stack at regular intervals. It can be enabled with the
[`eval-profiler`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-eval-profiler)
setting:

```console
$ nix-instantiate "<nixpkgs>" -A hello --eval-profiler flamegraph
```

Stack sampling frequency and the output file path can be configured with
[`eval-profile-file`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-eval-profile-file)
and [`eval-profiler-frequency`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-eval-profiler-frequency).
By default the collected profile is saved to `nix.profile` file in the current working directory.

The collected profile can be directly consumed by `flamegraph.pl`:

```console
$ flamegraph.pl nix.profile > flamegraph.svg
```

The line information in the profile contains the location of the [call
site](https://en.wikipedia.org/wiki/Call_site) position and the name of the
function being called (when available). For example:

```
/nix/store/2q71fdvr4h33g9832hiriwnf20fn630l-source/pkgs/top-level/default.nix:167:5:primop import
```

Here `import` primop is called at `/nix/store/2q71fdvr4h33g9832hiriwnf20fn630l-source/pkgs/top-level/default.nix:167:5`.

## Related cairns

- [[nix-reference]]
