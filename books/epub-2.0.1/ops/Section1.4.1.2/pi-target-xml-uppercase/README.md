# A processing instruction whose target is `XML`

- Book: `pi-target-xml-uppercase.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.4.1.2/pi-target-xml-uppercase/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, after its 0.59.0 release made these shapes fatal (note of 2026-12-18)
- Issue: [#964](https://github.com/veripublica/epub-test-books/issues/964)
- Other clauses: XML 1.0 `NT-PITarget`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, the body holds the processing instruction \<?XML ?>. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. The target of a processing instruction may not be the letters x, m, l in any mix of case, and XML is that name. The document is not well-formed XML. No processing instruction may have the target xml in any mix of case; the XML declaration, which looks like one, is not a processing instruction.

## Question

In `content.xhtml`, the body holds the processing instruction `<?XML ?>`. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.2):

> A conformant XHTML Content Document must meet these conditions:

> it is a well-formed XML document (as defined by XML 1.0); and

XML 1.0, Fifth Edition, [`NT-PITarget`](https://www.w3.org/TR/xml/#NT-PITarget) (2.6 Processing Instructions):

> PITarget ::= Name - (('X' | 'x') ('M' | 'm') ('L' | 'l'))

## Expected result

Invalid. The target of a processing instruction may not be the letters x, m, l in any mix of case, and `XML` is that name. The document is not well-formed XML. No processing instruction may have the target `xml` in any mix of case; the XML declaration, which looks like one, is not a processing instruction. A target that only begins with those letters, as in `<?xml-stylesheet?>`, is allowed.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i pi-target-xml-uppercase.epub -u --advisory` | FATAL RSC-016; INVALID | `pi-target-xml-uppercase.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck pi-target-xml-uppercase.epub -u` | FATAL RSC-016; INVALID | `pi-target-xml-uppercase.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `content.xhtml`, `<?XML ?>` follows the `h1`, inside the `div`, and a paragraph follows it.

## History

- 2026-12-19: First version.
- 2026-12-20: The Build section says where the processing instruction is: after the `h1`, not at the start of the body; the expected result no longer says that only the XML declaration may begin with `<?xml`, since `<?xml-stylesheet?>` does too, and says instead what production [17] excludes (#1082, reported by paskal). The expected result is unchanged.
