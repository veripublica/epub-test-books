# A custom attribute whose namespace has `w3.org` in its path

- Book: `custom-attribute-w3-in-path.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-custom-attributes/custom-attribute-w3-in-path/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1021
- Issue: [#1021](https://github.com/veripublica/epub-test-books/issues/1021)
- Other clauses: URL Living Standard `concept-domain`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

Start from custom-attribute, and change the namespace from https://example.org/epub-test-books/ns to https://example.org/w3.org/epub-test-books. The host is still example.org; w3.org is a path segment. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The clause looks at the domain only, and the domain here is example.org. A checker that searches the whole namespace string for w3.org would reject it. This is the valid twin of custom-attribute-w3-domain.

## Question

Start from `custom-attribute`, and change the namespace from `https://example.org/epub-test-books/ns` to `https://example.org/w3.org/epub-test-books`. The host is still `example.org`; `w3.org` is a path segment. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-custom-attributes`](https://www.w3.org/TR/epub-33/#sec-xhtml-custom-attributes):

> XHTML content documents MAY contain custom attributes, which are prefixed [xml-names] attributes whose namespace URL does not include either of the following strings in its domain [url]: w3.org idpf.org

URL Living Standard, [`concept-domain`](https://url.spec.whatwg.org/#concept-domain):

> A domain is a non-empty ASCII string that identifies a realm within a network.

## Expected result

Valid. The clause looks at the domain only, and the domain here is `example.org`. A checker that searches the whole namespace string for `w3.org` would reject it. This is the valid twin of `custom-attribute-w3-domain`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i custom-attribute-w3-in-path.epub -u --advisory` | no findings; VALID | `custom-attribute-w3-in-path.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck custom-attribute-w3-in-path.epub -u` | no findings; VALID | `custom-attribute-w3-in-path.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`custom-attribute` with the namespace changed to `https://example.org/w3.org/epub-test-books`.

## History

- 2026-12-19: First version.
