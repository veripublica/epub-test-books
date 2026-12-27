# A link to a fragment no element has

- Book: `link-fragment-missing.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section2.3/link-fragment-missing/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1080
- Issue: [#1080](https://github.com/veripublica/epub-test-books/issues/1080)
- Other clauses: XHTML 1.1 `s_doctype`; XHTML Modularization 1.1 `s_xhtmlmodules`; HTML 4.01 12.1.1; HTML 4.01 12.2.4; OPS 2.0.1 `Section1.4.1.2`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a new paragraph holds \<a href="about.xhtml#nope">About this book\</a>. about.xhtml is the template's first spine document, and it has no element with the ID nope. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid, on the reading that OPS 2.0.1 takes in the HTML 4.01 rules for links. OPS section 2.3 says the XHTML vocabulary follows XHTML 1.1, XHTML 1.1 points to XHTML Modularization, and Modularization takes the semantics of its elements from HTML 4. There, a link to an element names it by its fragment identifier, and a reference to a resource that is not there is an error. about.xhtml has no element nope, so the link names no destination anchor. Each step of the chain is stated in the specifications, and HTML 4.01 calls the missing target an error in so many words.

## Question

In `content.xhtml`, a new paragraph holds `<a href="about.xhtml#nope">About this book</a>`. `about.xhtml` is the template's first spine document, and it has no element with the ID `nope`. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section2.3`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.3):

> As previously noted, the semantics and rendering behavior of the XHTML Preferred Vocabulary (elements, attributes, and associated attribute values) strictly follows that of XHTML 1.1.

XHTML 1.1, [`s_doctype`](https://www.w3.org/TR/xhtml11/doctype.html#s_doctype):

> The elements, attributes, and minimal content models associated with these modules are defined in "XHTML Modularization" [XHTMLMOD]). The elements are listed here for information purposes, but the definitions in "XHTML Modularization" should be considered definitive.

XHTML Modularization 1.1, [`s_xhtmlmodules`](https://www.w3.org/TR/xhtml-modularization/abstract_modules.html#s_xhtmlmodules):

> Except when overridden in this document, the semantics of these elements and attributes are defined in [HTML4].

HTML 4.01, [12.1.1 Visiting a linked resource](https://www.w3.org/TR/html401/struct/links.html#h-12.1.1):

> The destination anchor of a link may be an element within an HTML document. The destination anchor must be given an anchor name and any URI addressing this anchor must include the name as its fragment identifier.

HTML 4.01, [12.2.4 Unavailable and unidentifiable resources](https://www.w3.org/TR/html401/struct/links.html#h-12.2.4):

> A reference to an unavailable or unidentifiable resource is an error.

OPS 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.2):

> it is a valid XML document according to the NVDL schema interaction provided in Appendix A; and

## Expected result

Invalid, on the reading that OPS 2.0.1 takes in the HTML 4.01 rules for links. OPS section 2.3 says the XHTML vocabulary follows XHTML 1.1, XHTML 1.1 points to XHTML Modularization, and Modularization takes the semantics of its elements from HTML 4. There, a link to an element names it by its fragment identifier, and a reference to a resource that is not there is an error. `about.xhtml` has no element `nope`, so the link names no destination anchor. Each step of the chain is stated in the specifications, and HTML 4.01 calls the missing target an error in so many words.

The other reading gives valid. The conditions for a conformant XHTML Content Document in section 1.4.1.2 are DTD validity and the like, and in the XHTML 1.1 DTD that Appendix A names, `href` is `%URI.datatype;`, which is `CDATA`, so DTD validity does not look at the target. On this reading, HTML 4.01's "is an error" describes link processing: the sentences after it tell user agents what to do when they cannot locate a resource. The NCX rule `ncx-src-fragment-missing` is separate. The EPUB 3 counterpart, `epub-3.3/content/sec-xhtml-req/link-fragment-missing`, is valid: EPUB 3 follows today's HTML, which has no such rule (#1079).

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i link-fragment-missing.epub -u --advisory` | ERROR RSC-012; INVALID | `link-fragment-missing.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck link-fragment-missing.epub -u` | ERROR RSC-012; INVALID | `link-fragment-missing.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same message. RSC-012 is the fragment that names no element.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds, after the heading, `<p><a href="about.xhtml#nope">About this book</a></p>` (`doc()` in `scripts/lib/opsvariants.py`). `about.xhtml` is the template's, with no element whose `id` is `nope`.

## History

- 2026-12-20: First version.
