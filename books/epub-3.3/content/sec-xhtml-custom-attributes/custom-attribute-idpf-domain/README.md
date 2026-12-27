# A prefixed attribute from a namespace at idpf.org

- Book: `custom-attribute-idpf-domain.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-custom-attributes/custom-attribute-idpf-domain/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1012
- Issue: [#1012](https://github.com/veripublica/epub-test-books/issues/1012)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

Start from custom-attribute-w3-domain, and change the namespace from https://www.w3.org/ns/epub-test-books to https://www.idpf.org/ns/epub-test-books: \<p xmlns:x="https://www.idpf.org/ns/epub-test-books" x:data="1">. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The namespace's domain, www.idpf.org, includes idpf.org, so the attribute is not a custom attribute, and HTML does not define it. The clause lists two strings; custom-attribute-w3-domain and custom-attribute-its-namespace test w3.org, and no set tests idpf.org. The namespace is not the EPUB one (http://www.idpf.org/2007/ops), so a checker that blocks only unknown epub: attributes would accept it.

## Question

Start from `custom-attribute-w3-domain`, and change the namespace from `https://www.w3.org/ns/epub-test-books` to `https://www.idpf.org/ns/epub-test-books`: `<p xmlns:x="https://www.idpf.org/ns/epub-test-books" x:data="1">`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-custom-attributes`](https://www.w3.org/TR/epub-33/#sec-xhtml-custom-attributes):

> XHTML content documents MAY contain custom attributes, which are prefixed [xml-names] attributes whose namespace URL does not include either of the following strings in its domain [url]: w3.org idpf.org

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`semantics-2`](https://html.spec.whatwg.org/multipage/dom.html#semantics-2) (3.2.1 Semantics):

> Authors must not use elements, attributes, or attribute values that are not permitted by this specification or other applicable specifications, as doing so makes it significantly harder for the language to be extended in the future.

## Expected result

Invalid. The namespace's domain, `www.idpf.org`, includes `idpf.org`, so the attribute is not a custom attribute, and HTML does not define it. The clause lists two strings; `custom-attribute-w3-domain` and `custom-attribute-its-namespace` test `w3.org`, and no set tests `idpf.org`. The namespace is not the EPUB one (`http://www.idpf.org/2007/ops`), so a checker that blocks only unknown `epub:` attributes would accept it.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i custom-attribute-idpf-domain.epub -u --advisory` | ERROR HTM_054; INVALID | `custom-attribute-idpf-domain.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck custom-attribute-idpf-domain.epub -u` | ERROR HTM_054; INVALID | `custom-attribute-idpf-domain.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`custom-attribute-w3-domain` with the namespace changed to `https://www.idpf.org/ns/epub-test-books`: `<p xmlns:x="https://www.idpf.org/ns/epub-test-books" x:data="1">`.

## History

- 2026-12-19: First version.
