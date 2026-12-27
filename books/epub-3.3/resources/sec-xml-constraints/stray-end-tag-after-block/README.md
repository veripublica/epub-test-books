# An EPUB 3 content document with an end tag that closes nothing, after a balanced block

- Book: `stray-end-tag-after-block.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/resources/sec-xml-constraints/stray-end-tag-after-block/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubsana, for the rule of its fixer that deletes an end tag which closes no element (note of 2026-12-09)
- Issue: [#939](https://github.com/veripublica/epub-test-books/issues/939)
- Other clauses: XML 1.0 `GIMatch`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, the body holds \<div>\<p>One\</p>\</div>\</div>\<p>Two\</p>. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The end tag \</div> comes while body is the open element. Its name does not match, which breaks the well-formedness constraint Element Type Match, so the document is not well-formed XML.

## Question

In `content.xhtml`, the body holds `<div><p>One</p></div></div><p>Two</p>`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xml-constraints`](https://www.w3.org/TR/epub-33/#sec-xml-constraints):

> MUST be a conformant XML 1.0 Document as defined in Conformance of Documents [xml-names].

XML 1.0, Fifth Edition, [`GIMatch`](https://www.w3.org/TR/xml/#GIMatch) (3 Logical Structures):

> The Name in an element's end-tag MUST match the element type in the start-tag.

## Expected result

Invalid. The end tag `</div>` comes while `body` is the open element. Its name does not match, which breaks the well-formedness constraint Element Type Match, so the document is not well-formed XML.

An HTML parser ignores this end tag ([HTML Standard, "in body"](https://html.spec.whatwg.org/multipage/parsing.html#parsing-main-inbody): an end tag with no element of that name in scope is a parse error and is ignored). Deleting it keeps what an HTML parser builds. That matters to repair tools, not to the verdict.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i stray-end-tag-after-block.epub -u --advisory` | FATAL RSC-016; INVALID | `stray-end-tag-after-block.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck stray-end-tag-after-block.epub -u` | FATAL RSC-016; INVALID | `stray-end-tag-after-block.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` is the template's document with its body replaced by `<div><p>One</p></div></div><p>Two</p>`.

## History

- 2026-12-09: First version.
