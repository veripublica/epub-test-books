# An empty `span` inside a navigation link that has text (valid)

- Book: `label-empty-inner-span.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/nav/sec-nav-def-model/label-empty-inner-span/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error; epubcheck: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1207](https://github.com/veripublica/epub-test-books/issues/1207)
- Other clauses: HTML Living Standard `palpable-content`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

A link in the toc nav holds an empty span and then the text "Content". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The clause asks for a label on the a or span that is a child of the li, after all its content is put together, and the link has one. It asks nothing of a span deeper down. In label-empty-span the empty span is the child of the li.

## Question

A link in the `toc` nav holds an empty `span` and then the text "Content". Does a validator accept it?

## Clause

EPUB 3.3, [`sec-nav-def-model`](https://www.w3.org/TR/epub-33/#sec-nav-def-model):

> The child a or span element MUST provide a non-zero-length text label after concatenation of all child content and application of whitespace normalization rules.

HTML Living Standard, [`palpable-content`](https://html.spec.whatwg.org/multipage/dom.html#palpable-content) (checked 2027-01-01):

> This requirement is not a hard requirement, however, as there are many cases where an element can be empty legitimately

## Expected result

Valid. The clause asks for a label on the `a` or `span` that is a child of the `li`, after all its content is put together, and the link has one. It asks nothing of a `span` deeper down. In `label-empty-span` the empty `span` is the child of the `li`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i label-empty-inner-span.epub -u --advisory` | ERROR RSC-005; INVALID | `label-empty-inner-span.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck label-empty-inner-span.epub -u` | ERROR RSC-005; INVALID | `label-empty-inner-span.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.
- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `OEBPS/nav.xhtml`, the content document's link is `<a href="content.xhtml"><span class="icon"></span>Content</a>`.

## History

- 2027-01-01: First version.
