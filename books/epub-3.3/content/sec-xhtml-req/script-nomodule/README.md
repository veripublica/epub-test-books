# A `script` with `src` and `nomodule` (valid)

- Book: `script-nomodule.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/script-nomodule/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#814](https://github.com/veripublica/epub-test-books/issues/814)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a script has src="script.js" and nomodule="". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The table allows nomodule on an external classic script, and a boolean attribute may be empty.

## Question

In `content.xhtml`, a `script` has `src="script.js"` and `nomodule=""`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-script-element`](https://html.spec.whatwg.org/multipage/scripting.html#the-script-element) (4.12.1 The script element; checked 2026-12-03):

> Which other attributes may be specified on a given script element is determined by the following table:

> | External classic scripts | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

HTML Living Standard, [`boolean-attributes`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#boolean-attributes) (2.3.2 Boolean attributes; checked 2026-12-03):

> If the attribute is present, its value must either be the empty string or a value that is an ASCII case-insensitive match for the attribute's canonical name, with no leading or trailing whitespace.

## Expected result

Valid. The table allows `nomodule` on an external classic script, and a boolean attribute may be empty.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i script-nomodule.epub -u --advisory` | no findings; VALID | `script-nomodule.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck script-nomodule.epub -u` | no findings; VALID | `script-nomodule.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<script src="script.js" nomodule=""></script>`. `script.js` is in the manifest, and the manifest item of `content.xhtml` has the `scripted` property.

## History

- 2026-12-03: First version.
