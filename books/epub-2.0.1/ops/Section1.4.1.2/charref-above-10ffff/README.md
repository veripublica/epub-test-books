# A character reference above U+10FFFF, `&#x110000;`

- Book: `charref-above-10ffff.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.4.1.2/charref-above-10ffff/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, after its 0.59.0 release made these shapes fatal (note of 2026-12-18)
- Issue: [#959](https://github.com/veripublica/epub-test-books/issues/959)
- Other clauses: XML 1.0 `wf-Legalchar`, `NT-Char`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a paragraph holds the character reference &#x110000;, one past the last Unicode code point. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. A character reference must name a character that XML allows, and U+110000 is not one: it is above U+10FFFF, the last code point in the production for Char. The document is not well-formed XML.

## Question

In `content.xhtml`, a paragraph holds the character reference `&#x110000;`, one past the last Unicode code point. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.2):

> A conformant XHTML Content Document must meet these conditions:

> it is a well-formed XML document (as defined by XML 1.0); and

XML 1.0, Fifth Edition, [`wf-Legalchar`](https://www.w3.org/TR/xml/#wf-Legalchar) (4.1 Character and Entity References):

> Characters referred to using character references MUST match the production for Char.

XML 1.0, Fifth Edition, [`NT-Char`](https://www.w3.org/TR/xml/#NT-Char) (2.2 Characters):

> Char ::= #x9 | #xA | #xD | [#x20-#xD7FF] | [#xE000-#xFFFD] | [#x10000-#x10FFFF]

## Expected result

Invalid. A character reference must name a character that XML allows, and U+110000 is not one: it is above U+10FFFF, the last code point in the production for Char. The document is not well-formed XML.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i charref-above-10ffff.epub -u --advisory` | FATAL RSC-016; INVALID | `charref-above-10ffff.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck charref-above-10ffff.epub -u` | FATAL RSC-016; INVALID | `charref-above-10ffff.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p>Past the last code point: &#x110000;</p>`.

## History

- 2026-12-19: First version.
