# A link whose `href` has `&copy=` with no semicolon

- Book: `href-entity-legacy-before-equals.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.4.1.2/href-entity-legacy-before-equals/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubsana, after its fix for [veripublica/epubsana#11](https://github.com/veripublica/epubsana/issues/11) (note of 2026-12-18)
- Issue: [#962](https://github.com/veripublica/epub-test-books/issues/962)
- Other clauses: XML 1.0 `NT-AttValue`, `NT-Reference`, `NT-EntityRef`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a link has href="https://example.org/page?a=1&copy=2": an ampersand that is not escaped as &amp;, before a name that is also an entity. content.xhtml has the XHTML 1.1 DOCTYPE. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. In XML an ampersand in an attribute value must start a reference that ends with a semicolon, and &copy= has none. The document is not well-formed XML. That the XHTML 1.1 DTD declares copy does not change this. HTML keeps &copy as written when = follows it in an attribute value, so the repair that keeps the author's URL is &amp;copy=, not ©.

## Question

In `content.xhtml`, a link has `href="https://example.org/page?a=1&copy=2"`: an ampersand that is not escaped as `&amp;`, before a name that is also an entity. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.2):

> A conformant XHTML Content Document must meet these conditions:

> it is a well-formed XML document (as defined by XML 1.0); and

XML 1.0, Fifth Edition, [`NT-AttValue`](https://www.w3.org/TR/xml/#NT-AttValue) (2.3 Common Syntactic Constructs):

> AttValue ::= '"' ([^<&"] | Reference)* '"' | "'" ([^<&'] | Reference)* "'"

XML 1.0, Fifth Edition, [`NT-Reference`](https://www.w3.org/TR/xml/#NT-Reference) (4.1 Character and Entity References):

> Reference ::= EntityRef | CharRef

XML 1.0, Fifth Edition, [`NT-EntityRef`](https://www.w3.org/TR/xml/#NT-EntityRef) (4.1 Character and Entity References):

> EntityRef ::= '&' Name ';'

## Expected result

Invalid. In XML an ampersand in an attribute value must start a reference that ends with a semicolon, and `&copy=` has none. The document is not well-formed XML. That the XHTML 1.1 DTD declares `copy` does not change this. HTML keeps `&copy` as written when `=` follows it in an attribute value, so the repair that keeps the author's URL is `&amp;copy=`, not ©.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i href-entity-legacy-before-equals.epub -u --advisory` | FATAL RSC-016; INVALID | `href-entity-legacy-before-equals.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck href-entity-legacy-before-equals.epub -u` | FATAL RSC-016; INVALID | `href-entity-legacy-before-equals.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds a paragraph with `<a href="https://example.org/page?a=1&copy=2">`.

## History

- 2026-12-19: First version.
- 2026-12-20: The Clause section also quotes productions [10] `AttValue` and [67] `Reference`, which allow `&` in an attribute value only as the start of a reference; [68] alone defines an entity reference (#1082, reported by paskal). The expected result is unchanged.
