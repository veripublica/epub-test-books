# An EPUB 2 content document with a `br` start tag and no end tag

- Book: `void-element-unclosed.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.4.1.2/void-element-unclosed/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the `xml_error` kinds of its 0.57.0 (note of 2026-12-09)
- Issue: [#937](https://github.com/veripublica/epub-test-books/issues/937)
- Other clauses: XML 1.0 `GIMatch`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, the body holds \<p>a\<br>b\</p>. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. The end tag \</p> comes while br is the open element. Its name does not match, which breaks the well-formedness constraint Element Type Match, so the document is not well-formed XML.

## Question

In `content.xhtml`, the body holds `<p>a<br>b</p>`. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.2):

> A conformant XHTML Content Document must meet these conditions:

> it is a well-formed XML document (as defined by XML 1.0); and

XML 1.0, Fifth Edition, [`GIMatch`](https://www.w3.org/TR/xml/#GIMatch) (3 Logical Structures):

> The Name in an element's end-tag MUST match the element type in the start-tag.

## Expected result

Invalid. The end tag `</p>` comes while `br` is the open element. Its name does not match, which breaks the well-formedness constraint Element Type Match, so the document is not well-formed XML.

In XML every start tag needs an end tag or the empty-element form, even for an element HTML calls void. The only repair that keeps the document's meaning is `<br/>`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i void-element-unclosed.epub -u --advisory` | FATAL RSC-016, ERROR RSC-005; INVALID | `void-element-unclosed.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck void-element-unclosed.epub -u` | ERROR RSC-005, FATAL RSC-016; INVALID | `void-element-unclosed.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages. Both also report RSC-005: before the fatal error, the text `b` is read as content of `br`, which may have none.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` is the template's document with its body replaced by `<p>a<br>b</p>`.

## History

- 2026-12-09: First version.
