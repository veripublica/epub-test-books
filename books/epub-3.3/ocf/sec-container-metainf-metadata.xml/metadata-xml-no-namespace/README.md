# An EPUB 3 `META-INF/metadata.xml` with elements in no namespace (valid)

- Book: `metadata-xml-no-namespace.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container-metainf-metadata.xml/metadata-xml-no-namespace/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the EPUB 3 rules on `metadata.xml`
- Issue: [#1131](https://github.com/veripublica/epub-test-books/issues/1131)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The container also holds META-INF/metadata.xml, whose elements are in no namespace. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. Namespace-qualified elements are a SHOULD in EPUB 3.3; a warning would fit.

## Question

The container also holds `META-INF/metadata.xml`, whose elements are in no namespace. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-container-metainf-metadata.xml`](https://www.w3.org/TR/epub-33/#sec-container-metainf-metadata.xml):

> If EPUB creators include a metadata.xml file, they SHOULD use only namespace-qualified elements [xml-names] in it. The file SHOULD contain the root element [xml] metadata in the namespace http://www.idpf.org/2013/metadata, but this specification allows other root elements for backwards compatibility.

## Expected result

Valid. Namespace-qualified elements are a SHOULD in EPUB 3.3; a warning would fit.

In OCF 2.0.1 the same rule is a MUST, so `metadata-xml-unqualified`, the EPUB 2 book with the same file, is invalid.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i metadata-xml-no-namespace.epub -u --advisory` | WARNING RSC-017; VALID | `metadata-xml-no-namespace.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck metadata-xml-no-namespace.epub -u` | no findings; VALID | `metadata-xml-no-namespace.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. epubveri gives a warning (RSC-017), which fits the SHOULD. epubcheck reports nothing.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 3 template with one change. `META-INF/metadata.xml` is added: `<metadata><note>Container-level metadata.</note></metadata>`.

## History

- 2026-12-27: First version.
