# A prefix for the Dublin Core `/elements/1.1/` namespace on `package`

- Book: `package-prefix-dc-elements.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-prefix-attr/package-prefix-dc-elements/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1056
- Issue: [#1056](https://github.com/veripublica/epub-test-books/issues/1056)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In package.opf, package gets prefix="dc: http://purl.org/dc/elements/1.1/". No property uses dc. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The prefix attribute declares dc for http://purl.org/dc/elements/1.1/. The template's xmlns:dc="http://purl.org/dc/elements/1.1/" on metadata is an XML namespace declaration, not the prefix attribute, and stays as it is; a checker must not confuse the two. dc is not a reserved prefix of the package document, so the book does not also override one. No set tests this sentence, in a package or a content document.

## Question

In `package.opf`, `package` gets `prefix="dc: http://purl.org/dc/elements/1.1/"`. No `property` uses `dc`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-prefix-attr`](https://www.w3.org/TR/epub-33/#sec-prefix-attr):

> For future compatibility with alternative serializations of the package document, EPUB creators MUST NOT declare a prefix for the Dublin Core /elements/1.1/ namespace [dcterms].

## Expected result

Invalid. The `prefix` attribute declares `dc` for `http://purl.org/dc/elements/1.1/`. The template's `xmlns:dc="http://purl.org/dc/elements/1.1/"` on `metadata` is an XML namespace declaration, not the `prefix` attribute, and stays as it is; a checker must not confuse the two. `dc` is not a reserved prefix of the package document, so the book does not also override one. No set tests this sentence, in a package or a content document.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i package-prefix-dc-elements.epub -u --advisory` | ERROR OPF-007c; INVALID | `package-prefix-dc-elements.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck package-prefix-dc-elements.epub -u` | ERROR OPF-007c; INVALID | `package-prefix-dc-elements.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same message.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`package` has `prefix="dc: http://purl.org/dc/elements/1.1/"` (`package_prefix()` in `scripts/lib/packagevariants.py`). The `xmlns:dc` declaration on `metadata` is the template's.

## History

- 2026-12-20: First version.
