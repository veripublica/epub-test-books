# An EPUB 2 content document with `</i>` and no `i` open

- Book: `stray-end-tag-formatting.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.4.1.2/stray-end-tag-formatting/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubsana, for the rule of its fixer that deletes an end tag which closes no element (note of 2026-12-09)
- Issue: [#933](https://github.com/veripublica/epub-test-books/issues/933)
- Other clauses: XML 1.0 `GIMatch`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, the body holds \<p>a\</i>b\</p>. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. The end tag \</i> comes while p is the open element. Its name does not match, which breaks the well-formedness constraint Element Type Match, so the document is not well-formed XML.

## Question

In `content.xhtml`, the body holds `<p>a</i>b</p>`. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.2):

> A conformant XHTML Content Document must meet these conditions:

> it is a well-formed XML document (as defined by XML 1.0); and

XML 1.0, Fifth Edition, [`GIMatch`](https://www.w3.org/TR/xml/#GIMatch) (3 Logical Structures):

> The Name in an element's end-tag MUST match the element type in the start-tag.

## Expected result

Invalid. The end tag `</i>` comes while `p` is the open element. Its name does not match, which breaks the well-formedness constraint Element Type Match, so the document is not well-formed XML.

`i` is a formatting element, so an HTML parser runs the adoption agency algorithm for its end tag ([HTML Standard, "in body"](https://html.spec.whatwg.org/multipage/parsing.html#parsing-main-inbody)). Here no `i` is open and the result is the same as ignoring the tag. In general, whether an `i` is left in the list of active formatting elements depends on the HTML parser's own tree, which can differ from the XML one, so a repair tool may decline to delete such an end tag rather than follow that algorithm.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i stray-end-tag-formatting.epub -u --advisory` | FATAL RSC-016; INVALID | `stray-end-tag-formatting.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck stray-end-tag-formatting.epub -u` | FATAL RSC-016; INVALID | `stray-end-tag-formatting.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` is the template's document with its body replaced by `<p>a</i>b</p>`.

## History

- 2026-12-09: First version.
- 2026-12-09: The HTML paragraph no longer says that a document exists where this end tag changes what HTML builds (epubsana's review).
