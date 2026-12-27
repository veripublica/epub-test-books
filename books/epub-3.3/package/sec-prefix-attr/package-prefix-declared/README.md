# A prefix declared on `package` and used in a `meta` `property` (valid)

- Book: `package-prefix-declared.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-prefix-attr/package-prefix-declared/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1054
- Issue: [#1054](https://github.com/veripublica/epub-test-books/issues/1054)
- Other clauses: EPUB 3.3 `sec-meta-elem`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In package.opf, package gets prefix="foo: https://example.org/epub-test-books/vocab#", with no namespace, and the metadata gets \<meta property="foo:bar">Content.\</meta>. It is prefix-declared moved from content.xhtml to the package document. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. foo is declared on the root element of the package document, in the form of Example 81. No book in the library has a prefix attribute on package: every prefixed property in its package documents uses a reserved prefix (dcterms, media, rendition, schema). The same meta with no prefix on package is the invalid twin, package-prefix-undeclared.

## Question

In `package.opf`, `package` gets `prefix="foo: https://example.org/epub-test-books/vocab#"`, with no namespace, and the metadata gets `<meta property="foo:bar">Content.</meta>`. It is `prefix-declared` moved from `content.xhtml` to the package document. Does a validator accept the book?

## Clause

EPUB 3.3, [`sec-prefix-attr`](https://www.w3.org/TR/epub-33/#sec-prefix-attr):

> With the exception of reserved prefixes, EPUB creators MUST declare all prefixes used in a document. EPUB creators MUST only specify the prefix attribute on the root element [xml] of the respective format.

> The attribute is not namespaced when used in the package document.

EPUB 3.3, [`sec-meta-elem`](https://www.w3.org/TR/epub-33/#sec-meta-elem):

> EPUB creators MAY add terms from other vocabularies as defined in D.1 Vocabulary association mechanisms.

## Expected result

Valid. `foo` is declared on the root element of the package document, in the form of Example 81. No book in the library has a `prefix` attribute on `package`: every prefixed `property` in its package documents uses a reserved prefix (`dcterms`, `media`, `rendition`, `schema`). The same `meta` with no `prefix` on `package` is the invalid twin, `package-prefix-undeclared`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i package-prefix-declared.epub -u --advisory` | no findings; VALID | `package-prefix-declared.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck package-prefix-declared.epub -u` | no findings; VALID | `package-prefix-declared.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. Both report nothing.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`package` has `prefix="foo: https://example.org/epub-test-books/vocab#"`, and the metadata has `<meta property="foo:bar">Content.</meta>` (`package_prefix()` and `meta_foo_bar()` in `scripts/lib/packagevariants.py`).

## History

- 2026-12-20: First version.
