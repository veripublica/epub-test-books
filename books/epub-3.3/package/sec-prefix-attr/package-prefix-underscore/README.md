# The prefix `_` declared on `package`

- Book: `package-prefix-underscore.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-prefix-attr/package-prefix-underscore/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1058
- Issue: [#1058](https://github.com/veripublica/epub-test-books/issues/1058)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In package.opf, package gets prefix="_: https://example.org/epub-test-books/vocab#". No property uses _. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The package document declares _. prefix-underscore tests the same sentence with epub:prefix in content.xhtml; there the prefix is also used. Here _ is declared and not used, so the declaration is the one defect.

## Question

In `package.opf`, `package` gets `prefix="_: https://example.org/epub-test-books/vocab#"`. No `property` uses `_`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-prefix-attr`](https://www.w3.org/TR/epub-33/#sec-prefix-attr):

> EPUB creators MUST NOT declare the prefix '_' as this specification reserves this prefix for future compatibility with RDFa [rdfa-core] processing.

## Expected result

Invalid. The package document declares `_`. `prefix-underscore` tests the same sentence with `epub:prefix` in `content.xhtml`; there the prefix is also used. Here `_` is declared and not used, so the declaration is the one defect.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i package-prefix-underscore.epub -u --advisory` | ERROR OPF-007a; INVALID | `package-prefix-underscore.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck package-prefix-underscore.epub -u` | ERROR OPF-007a; INVALID | `package-prefix-underscore.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same message.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`package` has `prefix="_: https://example.org/epub-test-books/vocab#"` (`package_prefix()` in `scripts/lib/packagevariants.py`). No `property` uses `_`.

## History

- 2026-12-20: First version.
