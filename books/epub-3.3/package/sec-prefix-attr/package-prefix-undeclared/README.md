# A `meta` `property` with a prefix the package document never declares

- Book: `package-prefix-undeclared.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-prefix-attr/package-prefix-undeclared/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1055
- Issue: [#1055](https://github.com/veripublica/epub-test-books/issues/1055)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In package.opf, the metadata gets \<meta property="foo:bar">Content.\</meta>. No prefix attribute is added to package. It is prefix-undeclared moved from content.xhtml to the package document. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. foo is not one of the reserved prefixes for the package document (a11y, dcterms, marc, media, onix, rendition, schema, xsd), and nothing declares it. The library's undeclared-prefix sets are all in content documents; in its package documents every prefixed property uses a reserved prefix. The valid twin, with prefix="foo: https://example.org/epub-test-books/vocab#" added to package, is package-prefix-declared.

## Question

In `package.opf`, the metadata gets `<meta property="foo:bar">Content.</meta>`. No `prefix` attribute is added to `package`. It is `prefix-undeclared` moved from `content.xhtml` to the package document. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-prefix-attr`](https://www.w3.org/TR/epub-33/#sec-prefix-attr):

> With the exception of reserved prefixes, EPUB creators MUST declare all prefixes used in a document.

## Expected result

Invalid. `foo` is not one of the reserved prefixes for the package document (`a11y`, `dcterms`, `marc`, `media`, `onix`, `rendition`, `schema`, `xsd`), and nothing declares it. The library's undeclared-prefix sets are all in content documents; in its package documents every prefixed `property` uses a reserved prefix. The valid twin, with `prefix="foo: https://example.org/epub-test-books/vocab#"` added to `package`, is `package-prefix-declared`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i package-prefix-undeclared.epub -u --advisory` | ERROR OPF-028; INVALID | `package-prefix-undeclared.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck package-prefix-undeclared.epub -u` | ERROR OPF-028; INVALID | `package-prefix-undeclared.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same message.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The metadata has `<meta property="foo:bar">Content.</meta>`, and `package` has no `prefix` attribute (`meta_foo_bar()` in `scripts/lib/packagevariants.py`).

## History

- 2026-12-20: First version.
