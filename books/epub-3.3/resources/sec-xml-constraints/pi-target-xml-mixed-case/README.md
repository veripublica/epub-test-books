# A processing instruction whose target is `XmL`

- Book: `pi-target-xml-mixed-case.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/resources/sec-xml-constraints/pi-target-xml-mixed-case/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, after its 0.59.0 release made these shapes fatal (note of 2026-12-18)
- Issue: [#970](https://github.com/veripublica/epub-test-books/issues/970)
- Other clauses: XML 1.0 `NT-PITarget`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, the body holds the processing instruction \<?XmL ?>. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The target of a processing instruction may not be the letters x, m, l in any mix of case, and XmL is that name in mixed case. The document is not well-formed XML. A check that compares the target with xml and XML only would miss it.

## Question

In `content.xhtml`, the body holds the processing instruction `<?XmL ?>`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xml-constraints`](https://www.w3.org/TR/epub-33/#sec-xml-constraints):

> MUST be a conformant XML 1.0 Document as defined in Conformance of Documents [xml-names].

XML 1.0, Fifth Edition, [`NT-PITarget`](https://www.w3.org/TR/xml/#NT-PITarget) (2.6 Processing Instructions):

> PITarget ::= Name - (('X' | 'x') ('M' | 'm') ('L' | 'l'))

## Expected result

Invalid. The target of a processing instruction may not be the letters x, m, l in any mix of case, and `XmL` is that name in mixed case. The document is not well-formed XML. A check that compares the target with `xml` and `XML` only would miss it.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i pi-target-xml-mixed-case.epub -u --advisory` | FATAL RSC-016; INVALID | `pi-target-xml-mixed-case.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck pi-target-xml-mixed-case.epub -u` | FATAL RSC-016; INVALID | `pi-target-xml-mixed-case.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `content.xhtml`, `<?XmL ?>` follows the `h1`, inside the `section`, and a paragraph follows it.

## History

- 2026-12-19: First version.
- 2026-12-20: The Build section says where the processing instruction is: after the `h1`, not at the start of the body (#1082, reported by paskal). The expected result is unchanged.
