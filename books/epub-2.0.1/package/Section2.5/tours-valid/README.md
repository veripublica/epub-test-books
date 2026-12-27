# A `tours` element with one `tour` (valid)

- Book: `tours-valid.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.5/tours-valid/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Deprecated: tours
- Asked for by: paskal, in #1062
- Issue: [#1062](https://github.com/veripublica/epub-test-books/issues/1062)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In the EPUB 2 template's package document, after spine, the package gains \<tours>\<tour id="tour1" title="Tour">\<site title="Content" href="content.xhtml"/>\</tour>\</tours>. content.xhtml is in the manifest and the spine. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. tours is deprecated, and the specification keeps it, as with dc-metadata-deprecated. The schema in Appendix A places tours after spine and before guide. The tour has a title, and its site has a title and an href to an OPS Content Document in the manifest. No book in the library has a tours element.

## Question

In the EPUB 2 template's package document, after `spine`, the package gains `<tours><tour id="tour1" title="Tour"><site title="Content" href="content.xhtml"/></tour></tours>`. `content.xhtml` is in the manifest and the spine. Does a validator accept it?

## Clause

OPF 2.0.1, [`Section2.5`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.5) (Tours [Deprecated]):

> An OPS Package Document may, but need not, contain one tours element, which in turn contains one or more tour elements. Each tour must have a title attribute, intended for presentation to the user.

> Each tour element contains one or more site elements, each of which must have an href attribute and a title attribute. The href attribute must refer to an OPS Content Document included in the manifest, and may include a fragment identifier as defined in section 4.1 of RFC 2396 (see http://www.ietf.org/rfc/rfc2396.txt).

## Expected result

Valid. `tours` is deprecated, and the specification keeps it, as with `dc-metadata-deprecated`. The schema in Appendix A places `tours` after `spine` and before `guide`. The `tour` has a `title`, and its `site` has a `title` and an `href` to an OPS Content Document in the manifest. No book in the library has a `tours` element.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i tours-valid.epub -u --advisory` | no findings; VALID | `tours-valid.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck tours-valid.epub -u` | no findings; VALID | `tours-valid.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. Both report nothing.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The package document has `<tours><tour id="tour1" title="Tour"><site title="Content" href="content.xhtml"/></tour></tours>` after the spine.

## History

- 2026-12-20: First version.
