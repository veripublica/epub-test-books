# An EPUB 2 `map` without `id`

- Book: `map-no-id.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.4.1.2/map-no-id/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML and XHTML 1.1 content models it checks since 0.54.0
- Issue: [#884](https://github.com/veripublica/epub-test-books/issues/884)
- Other clauses: XHTML Modularization 1.1 `s_imapmodule`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a map has no id attribute. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. The asterisk after id means that the attribute is required.

## Question

In `content.xhtml`, a `map` has no `id` attribute. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.2):

> A conformant XHTML Content Document must meet these conditions:

> it is a valid XML document according to the NVDL schema interaction provided in Appendix A; and

XHTML Modularization 1.1, [`s_imapmodule`](https://www.w3.org/TR/xhtml-modularization/abstract_modules.html#s_imapmodule) (5.8. Client-side Image Map Module):

> I18N, Events, class (CDATA), id* (ID), title (CDATA)

XHTML Modularization 1.1, [`sec_4.1.`](https://www.w3.org/TR/xhtml-modularization/abstraction.html#sec_4.1.) (4.1. Syntactic Conventions):

> When an element requires the definition of an attribute, that attribute name is followed by an asterisk (*).

## Expected result

Invalid. The asterisk after `id` means that the attribute is required.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i map-no-id.epub -u --advisory` | ERROR RSC-005; INVALID | `map-no-id.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck map-no-id.epub -u` | ERROR RSC-005; INVALID | `map-no-id.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` shows a generated gray JPEG and holds `<map><area shape="rect" coords="0,0,8,8" href="about.xhtml" alt="About this book"/></map>`.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
