# `alternate-script` that inherits the same language as its title

- Book: `alternate-script-same-lang.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-alternate-script/alternate-script-same-lang/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: paskal, in #1004
- Issue: [#1004](https://github.com/veripublica/epub-test-books/issues/1004)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In the package document, dc:title gets id="title", and a new \<meta refines="#title" property="alternate-script">テストブック\</meta> follows it. Neither element has xml:lang, so both take en from xml:lang="en" on package. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The in-scope xml:lang of both dc:title and the meta is the package element's en. A checker has to resolve the inherited language of each element and compare them. No other book in the library uses alternate-script. With xml:lang="ja" on the meta the book would be valid.

## Question

In the package document, `dc:title` gets `id="title"`, and a new `<meta refines="#title" property="alternate-script">テストブック</meta>` follows it. Neither element has `xml:lang`, so both take `en` from `xml:lang="en"` on `package`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-alternate-script`](https://www.w3.org/TR/epub-33/#sec-alternate-script):

> The language tags of the alternate-script property and its associated property — as expressed by their respective in-scope xml:lang attributes — MUST NOT be the same.

## Expected result

Invalid. The in-scope `xml:lang` of both `dc:title` and the `meta` is the `package` element's `en`. A checker has to resolve the inherited language of each element and compare them. No other book in the library uses `alternate-script`. With `xml:lang="ja"` on the `meta` the book would be valid.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i alternate-script-same-lang.epub -u --advisory` | ERROR RSC-005; INVALID | `alternate-script-same-lang.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck alternate-script-same-lang.epub -u` | no findings; VALID | `alternate-script-same-lang.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: RSC-005 is an `alternate-script` in the same language as the property it refines. epubcheck does not: it reports nothing. It does not compare the in-scope languages of the two elements.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.59.0 gave no finding here and called this book VALID. 0.60.0 is the first release with the fix.

## Build

`dc:title` gets `id="title"`, and `<meta refines="#title" property="alternate-script">テストブック</meta>` follows it (`alternate_script_same_lang()` in `scripts/lib/packagevariants.py`). `package` keeps `xml:lang="en"`.

## History

- 2026-12-19: First version.
