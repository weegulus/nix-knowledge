+++
name = "nix-man-language-string-interpolation-attribute-name"
description = "nix 2.35.6+jobserver (live) manual, language/string-interpolation.md: Attribute name -- <!-- FIXME: these examples are redundant with the main page on attribute sets."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/string-interpolation.md`
url: https://nix.dev/manual/nix/latest/language/string-interpolation.html

### Attribute name

<!--
FIXME: these examples are redundant with the main page on attribute sets.
figure out what to do about that
-->

Attribute names can be interpolated strings.

> **Example**
>
> ```nix
> let name = "foo"; in
> { ${name} = 123; }
> ```
>
>     { foo = 123; }

Attributes can be selected with interpolated strings.

> **Example**
>
> ```nix
> let name = "foo"; in
> { foo = 123; }.${name}
> ```
>
>     123
