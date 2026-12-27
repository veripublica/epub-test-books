# An `epub:type` prefix declared only with the RDFa `prefix` attribute

- Book: `prefix-rdfa-only.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-prefix-attr/prefix-rdfa-only/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #991
- Issue: [#991](https://github.com/veripublica/epub-test-books/issues/991)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml has prefix="foo: https://example.org/epub-test-books/vocab#" on html, with no namespace, and \<p epub:type="foo:bar">. The book is prefix-declared with epub:prefix changed to prefix. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. In a content document the EPUB prefix attribute is epub:prefix, and there is none, so foo is never declared for epub:type. The prefix attribute without a namespace is RDFa's, and on its own it is valid (sec-xhtml-rdfa sets use it); it declares nothing for epub:type. A checker that reads any attribute named prefix accepts the book.

## Question

`content.xhtml` has `prefix="foo: https://example.org/epub-test-books/vocab#"` on `html`, with no namespace, and `<p epub:type="foo:bar">`. The book is `prefix-declared` with `epub:prefix` changed to `prefix`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-prefix-attr`](https://www.w3.org/TR/epub-33/#sec-prefix-attr):

> With the exception of reserved prefixes, EPUB creators MUST declare all prefixes used in a document.

> EPUB creators MUST declare the attribute in the namespace http://www.idpf.org/2007/ops in EPUB content documents and media overlay documents.

## Expected result

Invalid. In a content document the EPUB prefix attribute is `epub:prefix`, and there is none, so `foo` is never declared for `epub:type`. The `prefix` attribute without a namespace is RDFa's, and on its own it is valid (`sec-xhtml-rdfa` sets use it); it declares nothing for `epub:type`. A checker that reads any attribute named `prefix` accepts the book.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i prefix-rdfa-only.epub -u --advisory` | ERROR OPF-028; INVALID | `prefix-rdfa-only.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck prefix-rdfa-only.epub -u` | ERROR OPF-028; INVALID | `prefix-rdfa-only.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`prefix-declared` with `epub:prefix` on `html` changed to `prefix` (`prefix_rdfa_only()` in `scripts/lib/xhtmlextvariants.py`).

## History

- 2026-12-19: First version.
