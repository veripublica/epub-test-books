# A link whose `href` has `&lang=` with no semicolon

- Book: `href-entity-no-semicolon.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.4.1.2/href-entity-no-semicolon/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epublift, after the upgrade bugs in [ePubLift/epublift#81](https://github.com/ePubLift/epublift/issues/81) (note of 2026-12-18)
- Issue: [#955](https://github.com/veripublica/epub-test-books/issues/955)
- Other clauses: XML 1.0 `syntax`, `NT-EntityRef`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a link has href="https://example.org/page?id=7&lang=en": an ampersand that is not escaped as &amp;. content.xhtml has the XHTML 1.1 DOCTYPE, whose DTD declares an entity named lang (U+2329, 〈). Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. In XML an ampersand in an attribute value must start a reference that ends with a semicolon, and &lang= has none. The document is not well-formed XML. That the DTD declares lang does not change this. A fixer that reads it as &lang; turns the URL into id=7〈=en; the repair that keeps the author's URL is &amp;lang=.

## Question

In `content.xhtml`, a link has `href="https://example.org/page?id=7&lang=en"`: an ampersand that is not escaped as `&amp;`. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.2):

> A conformant XHTML Content Document must meet these conditions:

> it is a well-formed XML document (as defined by XML 1.0); and

XML 1.0, Fifth Edition, [`syntax`](https://www.w3.org/TR/xml/#syntax) (2.4 Character Data and Markup):

> The ampersand character (&) and the left angle bracket (<) MUST NOT appear in their literal form, except when used as markup delimiters, or within a comment, a processing instruction, or a CDATA section.

XML 1.0, Fifth Edition, [`NT-EntityRef`](https://www.w3.org/TR/xml/#NT-EntityRef) (4.1 Character and Entity References):

> EntityRef ::= '&' Name ';'

## Expected result

Invalid. In XML an ampersand in an attribute value must start a reference that ends with a semicolon, and `&lang=` has none. The document is not well-formed XML. That the DTD declares `lang` does not change this. A fixer that reads it as `&lang;` turns the URL into `id=7〈=en`; the repair that keeps the author's URL is `&amp;lang=`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i href-entity-no-semicolon.epub -u --advisory` | FATAL RSC-016; INVALID | `href-entity-no-semicolon.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck href-entity-no-semicolon.epub -u` | FATAL RSC-016; INVALID | `href-entity-no-semicolon.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds a paragraph with `<a href="https://example.org/page?id=7&lang=en">`.

## History

- 2026-12-18: First version.
