# A `META-INF/rights.xml` with elements in no namespace

- Book: `rights-xml-unqualified.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ocf/Section3.5.6/rights-xml-unqualified/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1039
- Issue: [#1039](https://github.com/veripublica/epub-test-books/issues/1039)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The container also holds META-INF/rights.xml: an XML declaration, \<?xml version="1.0" encoding="UTF-8"?>, then \<rights>\<note>Rights information.\</note>\</rights> with no namespace. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. The file is well-formed and uses no namespace prefix, so it meets the MUST. Namespace-qualified elements are only a SHOULD here; a warning would fit. For metadata.xml the same wording is a MUST (section 3.5.3, "its contents MUST be valid XML with namespace-qualified elements"), which makes metadata-xml-unqualified invalid; this book shows whether a checker applies that rule to rights.xml too. The file is written as metadata-xml-unqualified writes its metadata.xml, with rights as the root.

## Question

The container also holds `META-INF/rights.xml`: an XML declaration, `<?xml version="1.0" encoding="UTF-8"?>`, then `<rights><note>Rights information.</note></rights>` with no namespace. Does a validator accept the book?

## Clause

OCF 2.0.1, [section 3.5.6](https://idpf.org/epub/20/spec/OCF_2.0.1_draft.doc) (Rights Management – META-INF/rights.xml (Optional); Recommended Specification, 4 September 2010):

> If the “META-INF/rights.xml” file exists, it MUST be a well-formed XML document which uses and conforms to XML Namespaces it uses, and its contents SHOULD be valid XML with namespace-qualified elements to avoid collision with future versions of OCF that MAY specify a particular format this file.

## Expected result

Valid. The file is well-formed and uses no namespace prefix, so it meets the MUST. Namespace-qualified elements are only a SHOULD here; a warning would fit. For `metadata.xml` the same wording is a MUST (section 3.5.3, "its contents MUST be valid XML with namespace-qualified elements"), which makes `metadata-xml-unqualified` invalid; this book shows whether a checker applies that rule to `rights.xml` too. The file is written as `metadata-xml-unqualified` writes its `metadata.xml`, with `rights` as the root.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i rights-xml-unqualified.epub -u --advisory` | no findings; VALID | `rights-xml-unqualified.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck rights-xml-unqualified.epub -u` | no findings; VALID | `rights-xml-unqualified.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`META-INF/rights.xml` is added: `<?xml version="1.0" encoding="UTF-8"?>`, then `<rights><note>Rights information.</note></rights>` with no namespace (`rights_xml_unqualified()` in `scripts/lib/ocf2variants.py`).

## History

- 2026-12-19: First version.
