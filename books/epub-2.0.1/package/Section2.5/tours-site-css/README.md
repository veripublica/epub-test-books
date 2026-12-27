# A `tours` `site` that points to a CSS file

- Book: `tours-site-css.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.5/tours-site-css/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Deprecated: tours
- Asked for by: paskal, in #1064
- Issue: [#1064](https://github.com/veripublica/epub-test-books/issues/1064)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The book is the EPUB 2 template with \<tours>\<tour id="tour1" title="Tour">\<site title="Content" href="content.xhtml"/>\</tour>\</tours> after spine in the package document (the valid set tours-valid), with OEBPS/style.css added to the container and to the manifest as \<item id="css" href="style.css" media-type="text/css"/>, and the site href changed to style.css, as in guide-href-css and ncx-src-css. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. style.css is in the manifest but is not an OPS Content Document. It is the tours counterpart of guide-href-css and ncx-src-css.

## Question

The book is the EPUB 2 template with `<tours><tour id="tour1" title="Tour"><site title="Content" href="content.xhtml"/></tour></tours>` after `spine` in the package document (the valid set `tours-valid`), with `OEBPS/style.css` added to the container and to the manifest as `<item id="css" href="style.css" media-type="text/css"/>`, and the `site` `href` changed to `style.css`, as in `guide-href-css` and `ncx-src-css`. Does a validator reject it?

## Clause

OPF 2.0.1, [`Section2.5`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.5) (Tours [Deprecated]):

> The href attribute must refer to an OPS Content Document included in the manifest, and may include a fragment identifier as defined in section 4.1 of RFC 2396 (see http://www.ietf.org/rfc/rfc2396.txt).

## Expected result

Invalid. `style.css` is in the manifest but is not an OPS Content Document. It is the `tours` counterpart of `guide-href-css` and `ncx-src-css`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i tours-site-css.epub -u --advisory` | ERROR SPEC-017, USAGE ADV-010; INVALID | `tours-site-css.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck tours-site-css.epub -u` | no findings; VALID | `tours-site-css.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: SPEC-017 is a `site` that points to a style sheet, not an OPS Content Document. Its USAGE ADV-010 says no document loads `style.css`, which is true: only the `site` refers to it. epubcheck does not: it does not check what a `tours` `site` points to.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output, except USAGE ADV-010, which is an `--advisory` finding.

epubveri 0.59.0 gave only USAGE ADV-010 here and called this book VALID. 0.60.0 is the first release with the fix.

## Build

`OEBPS/style.css` (`text/css`, `p { margin: 0; }`) is added to the manifest, and the package document has `<tours><tour id="tour1" title="Tour"><site title="Content" href="style.css"/></tour></tours>` after the spine: `tours-valid` with the `href` changed.

## History

- 2026-12-20: First version.
