# A link to a fragment no element has (valid)

- Book: `link-fragment-missing.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/link-fragment-missing/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: intended; epubcheck: intended
- Asked for by: paskal, in #1079
- Issue: [#1079](https://github.com/veripublica/epub-test-books/issues/1079)
- Other clauses: EPUB 3.3 `sec-container-iri`; EPUB 3.3 `sec-nav-def-model`; HTML `links-created-by-a-and-area-elements`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a new paragraph holds \<a href="about.xhtml#nope">About this book\</a>. about.xhtml is the template's first spine document, and it has no element with the ID nope. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The href is a valid URL and the file it names exists. No rule asks that the fragment of a link in a content document name an element; only the toc, landmarks and page-list navs have such a rule. The link is still broken for a reader, so a tool may report it.

## Question

In `content.xhtml`, a new paragraph holds `<a href="about.xhtml#nope">About this book</a>`. `about.xhtml` is the template's first spine document, and it has no element with the ID `nope`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`links-created-by-a-and-area-elements`](https://html.spec.whatwg.org/multipage/links.html#links-created-by-a-and-area-elements) (4.6.2 Links created by a and area elements; checked 2026-12-23):

> The href attribute on a and area elements must have a value that is a valid URL potentially surrounded by spaces.

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.

EPUB 3.3, [`sec-nav-def-model`](https://www.w3.org/TR/epub-33/#sec-nav-def-model):

> MUST, in the case of the toc nav, landmarks nav and page-list nav, resolve to a top-level content document or fragment therein.


## Expected result

Valid. The `href` is a valid URL, which is all HTML asks, and `about.xhtml` exists. The only MUST on the target of a link's fragment is the navigation document's, for the `toc`, `landmarks` and `page-list` navs (`toc-link-fragment-missing`, invalid).

Read literally, the container sentence of EPUB 3.3 would fail every relative URL that has a fragment. This library compares the URLs without the fragment, as EPUB 3.4 words it ("with exclude fragments set to true"; Candidate Recommendation Draft, 18 December 2026).

This was asked in [w3c/epub-specs#3145](https://github.com/w3c/epub-specs/discussions/3145). The [answer](https://github.com/w3c/epub-specs/discussions/3145#discussioncomment-20569062) that such a link conforms, because no requirement says its fragment must match an ID, has the [agreement](https://github.com/w3c/epub-specs/discussions/3145#discussioncomment-20585029) of the Working Group's staff contact. The specification's editor [added](https://github.com/w3c/epub-specs/discussions/3145#discussioncomment-20596730) that a validator is still right to report broken references, without naming a rule that forbids them.

The EPUB 2 counterpart, `epub-2.0.1/ops/Section2.3/link-fragment-missing`, is invalid: OPS 2.0.1 takes in the rules of HTML 4.01, which calls such a reference an error.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i link-fragment-missing.epub -u --advisory` | ERROR RSC-012; INVALID | `link-fragment-missing.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck link-fragment-missing.epub -u` | ERROR RSC-012; INVALID | `link-fragment-missing.epubcheck-5.4.0.txt` |

Neither agrees with the expected result. Both report the same message: RSC-012 is the fragment that names no element. A broken reference is worth reporting, but no rule in the specification makes it an error.

- **epubveri: intended.** It follows epubcheck here.
- **epubcheck: intended.** The check goes further than the specification on purpose. In [w3c/epub-specs#3145](https://github.com/w3c/epub-specs/discussions/3145#discussioncomment-20596730) the specification's editor expects that it is "providing validation that publishers/vendors want", and does not think that everything epubcheck checks needs a requirement in the specification.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds, after the heading, `<p><a href="about.xhtml#nope">About this book</a></p>`. `about.xhtml` is the template's, with no element whose `id` is `nope`.

## History

- 2026-12-23: First version.
