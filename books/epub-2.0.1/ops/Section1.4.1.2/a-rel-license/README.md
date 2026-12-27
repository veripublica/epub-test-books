# An EPUB 2 link with `rel="license"` (valid)

- Book: `a-rel-license.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.4.1.2/a-rel-license/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, after the library census that bindery-cli posted in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#894](https://github.com/veripublica/epub-test-books/issues/894)
- Other clauses: XML 1.0 `nmtok`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a link has rel="license". Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. XHTML 1.1 declares rel as NMTOKENS, and license is a name token. XHTML lists some link types that authors may use and does not forbid others. This is the valid twin of a-rel-url.

## Question

In `content.xhtml`, a link has `rel="license"`. Does a validator accept it?

## Clause

OPS 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.2):

> A conformant XHTML Content Document must meet these conditions:

> it is a valid XML document according to the NVDL schema interaction provided in Appendix A; and

XHTML Modularization 1.1, [`a_module_XHTML_Datatypes`](https://www.w3.org/TR/xhtml-modularization/dtd_module_defs.html#a_module_XHTML_Datatypes) (F.2.3. XHTML Datatypes):

> `<!ENTITY % LinkTypes.datatype "NMTOKENS" >`

XML 1.0, Fifth Edition, [`nmtok`](https://www.w3.org/TR/xml/#nmtok) (3.3.1 Attribute Types):

> Values of type NMTOKEN MUST match the Nmtoken production; values of type NMTOKENS MUST match Nmtokens.

## Expected result

Valid. XHTML 1.1 declares `rel` as `NMTOKENS`, and `license` is a name token. XHTML lists some link types that authors may use and does not forbid others. This is the valid twin of `a-rel-url`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i a-rel-license.epub -u --advisory` | no findings; VALID | `a-rel-license.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck a-rel-license.epub -u` | no findings; VALID | `a-rel-license.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds a link to `about.xhtml` with `rel="license"`.

## History

- 2026-12-03: First version.
