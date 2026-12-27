# An EPUB 3 `META-INF/metadata.xml` with another root element (valid)

- Book: `metadata-xml-other-root.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container-metainf-metadata.xml/metadata-xml-other-root/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the EPUB 3 rules on `metadata.xml`
- Issue: [#1132](https://github.com/veripublica/epub-test-books/issues/1132)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The container also holds META-INF/metadata.xml. Its root element is record, in a namespace of its own, not metadata in http://www.idpf.org/2013/metadata. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The root element is a SHOULD, and the same sentence allows other root elements. The elements are namespace-qualified.

## Question

The container also holds `META-INF/metadata.xml`. Its root element is `record`, in a namespace of its own, not `metadata` in `http://www.idpf.org/2013/metadata`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-container-metainf-metadata.xml`](https://www.w3.org/TR/epub-33/#sec-container-metainf-metadata.xml):

> If EPUB creators include a metadata.xml file, they SHOULD use only namespace-qualified elements [xml-names] in it. The file SHOULD contain the root element [xml] metadata in the namespace http://www.idpf.org/2013/metadata, but this specification allows other root elements for backwards compatibility.

## Expected result

Valid. The root element is a SHOULD, and the same sentence allows other root elements. The elements are namespace-qualified.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i metadata-xml-other-root.epub -u --advisory` | no findings; VALID | `metadata-xml-other-root.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck metadata-xml-other-root.epub -u` | no findings; VALID | `metadata-xml-other-root.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. Both report nothing.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 3 template with one change. `META-INF/metadata.xml` is added: `<ext:record xmlns:ext="https://example.org/epub-test-books/ns">` holding one `<ext:note>`.

## History

- 2026-12-27: First version.
