# An NCX with no meta for the unique identifier

- Book: `ncx-no-uid.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.4.2/ncx-no-uid/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: paskal, in #1031
- Issue: [#1031](https://github.com/veripublica/epub-test-books/issues/1031)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In OEBPS/toc.ncx, the dtb:uid meta is removed. The head keeps dtb:depth, dtb:totalPageCount and dtb:maxPageNumber. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. No meta in the NCX carries the OPF unique ID. The head still holds three meta elements, so the NCX DTD's (smilCustomTest | meta)+ is met, and the uid is the only thing missing. ncx-uid-mismatch has the meta with a wrong value; this book has none. The same paragraph says the name of that meta "remains dtb:id"; since this book has no uid meta under either name, its result does not depend on that.

## Question

In `OEBPS/toc.ncx`, the `dtb:uid` meta is removed. The `head` keeps `dtb:depth`, `dtb:totalPageCount` and `dtb:maxPageNumber`. Does a validator reject it?

## Clause

OPF 2.0.1, [`Section2.4.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.4.2):

> the only required meta is that which contains a content reference to the OPF unique ID.

## Expected result

Invalid. No meta in the NCX carries the OPF unique ID. The `head` still holds three `meta` elements, so the NCX DTD's `(smilCustomTest | meta)+` is met, and the uid is the only thing missing. `ncx-uid-mismatch` has the meta with a wrong value; this book has none. The same paragraph says the name of that meta "remains dtb:id"; since this book has no uid meta under either name, its result does not depend on that.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i ncx-no-uid.epub -u --advisory` | no findings; VALID | `ncx-no-uid.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck ncx-no-uid.epub -u` | no findings; VALID | `ncx-no-uid.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report nothing.

- **epubveri: missed.** No upstream issue.
- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `OEBPS/toc.ncx`, the `dtb:uid` meta is removed. The `head` keeps `dtb:depth`, `dtb:totalPageCount` and `dtb:maxPageNumber`.

## History

- 2026-12-19: First version.
