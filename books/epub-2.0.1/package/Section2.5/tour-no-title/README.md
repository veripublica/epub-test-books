# A `tour` with no `title`

- Book: `tour-no-title.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.5/tour-no-title/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Deprecated: tours
- Asked for by: paskal, in #1063
- Issue: [#1063](https://github.com/veripublica/epub-test-books/issues/1063)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The book is the EPUB 2 template with \<tours>\<tour id="tour1" title="Tour">\<site title="Content" href="content.xhtml"/>\</tour>\</tours> after spine in the package document (the valid set tours-valid), with one change: the tour element has no title attribute. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. The tour has no title. The schema in Appendix A requires the attribute as well.

## Question

The book is the EPUB 2 template with `<tours><tour id="tour1" title="Tour"><site title="Content" href="content.xhtml"/></tour></tours>` after `spine` in the package document (the valid set `tours-valid`), with one change: the `tour` element has no `title` attribute. Does a validator reject it?

## Clause

OPF 2.0.1, [`Section2.5`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.5) (Tours [Deprecated]):

> Each tour must have a title attribute, intended for presentation to the user.

## Expected result

Invalid. The `tour` has no `title`. The schema in Appendix A requires the attribute as well.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i tour-no-title.epub -u --advisory` | ERROR RSC-005; INVALID | `tour-no-title.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck tour-no-title.epub -u` | ERROR RSC-005; INVALID | `tour-no-title.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same message.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The package document has `<tours><tour id="tour1"><site title="Content" href="content.xhtml"/></tour></tours>` after the spine: `tours-valid` with the `title` of `tour` removed.

## History

- 2026-12-20: First version.
