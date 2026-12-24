# A prefix on `package` for the Meta Properties Vocabulary's own URL

- Book: `package-prefix-default-vocab.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-prefix-attr/package-prefix-default-vocab/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1057
- Issue: [#1057](https://github.com/veripublica/epub-test-books/issues/1057)
- Other clauses: EPUB 3.3 `sec-meta-elem`, `app-meta-property-vocab`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In package.opf, package gets prefix="m: http://idpf.org/epub/vocab/package/meta/#". No property uses m. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. m maps to the URL of the Meta Properties Vocabulary, the default vocabulary for property. m is not used, so the book does not also put a prefix on a default vocabulary's term. ssv-prefix-declared tests the same rule in a content document under EPUB 3.4, because EPUB 3.3 gives no URL for the structural semantics vocabulary; EPUB 3.3 does give one for the Meta Properties Vocabulary, so this book has its result under EPUB 3.3.

## Question

In `package.opf`, `package` gets `prefix="m: http://idpf.org/epub/vocab/package/meta/#"`. No `property` uses `m`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-prefix-attr`](https://www.w3.org/TR/epub-33/#sec-prefix-attr):

> To avoid conflicts, EPUB creators MUST NOT use the prefix attribute to declare a prefix that maps to a default vocabulary.

EPUB 3.3, [`sec-meta-elem`](https://www.w3.org/TR/epub-33/#sec-meta-elem):

> The Meta Properties Vocabulary is the default vocabulary for use with the property attribute.

EPUB 3.3, [`app-meta-property-vocab`](https://www.w3.org/TR/epub-33/#app-meta-property-vocab):

> The prefix URL for referencing these properties is http://idpf.org/epub/vocab/package/meta/#.

## Expected result

Invalid. `m` maps to the URL of the Meta Properties Vocabulary, the default vocabulary for `property`. `m` is not used, so the book does not also put a prefix on a default vocabulary's term. `ssv-prefix-declared` tests the same rule in a content document under EPUB 3.4, because EPUB 3.3 gives no URL for the structural semantics vocabulary; EPUB 3.3 does give one for the Meta Properties Vocabulary, so this book has its result under EPUB 3.3.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i package-prefix-default-vocab.epub -u --advisory` | ERROR OPF-007b; INVALID | `package-prefix-default-vocab.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck package-prefix-default-vocab.epub -u` | ERROR OPF-007b; INVALID | `package-prefix-default-vocab.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same message.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`package` has `prefix="m: http://idpf.org/epub/vocab/package/meta/#"` (`package_prefix()` in `scripts/lib/packagevariants.py`). No `property` uses `m`.

## History

- 2026-12-20: First version.
