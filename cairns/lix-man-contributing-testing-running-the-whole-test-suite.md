+++
name = "lix-man-contributing-testing-running-the-whole-test-suite"
description = "lix 2.96.0 manual, contributing/testing.md: Running the whole test suite -- <div class=\"warning\"> FIXME(meson): this section is wrong for meson and commented out accordingly."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/contributing/testing.md`

### Running the whole test suite

<div class="warning">
FIXME(meson): this section is wrong for meson and commented out accordingly. See "Running Tests" above, and ask the Lix team if you need further clarification.
</div>

<!--
The whole test suite can be run with:

```shell-session
$ make install && make installcheck
ran test tests/functional/foo.sh... [PASS]
ran test tests/functional/bar.sh... [PASS]
...
```
