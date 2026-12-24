# A link that climbs above the container root, `../../OEBPS/about.xhtml`

- Book: `href-above-root.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container-iri/href-above-root/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1001
- Issue: [#1001](https://github.com/veripublica/epub-test-books/issues/1001)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In OEBPS/content.xhtml, a link has href="../../OEBPS/about.xhtml". The first .. reaches the root directory and the second one climbs above it. Parsed against the content URL of OEBPS/content.xhtml, which the container root URL determines, the link still gives the content URL of about.xhtml, a file in the container. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. With the test root https://a.example.org/A/, the base is https://a.example.org/A/OEBPS/content.xhtml and the link parses to https://a.example.org/OEBPS/about.xhtml. With https://b.example.org/B/ it parses to https://b.example.org/OEBPS/about.xhtml. Both keep their test host, so step 9 does not return true; both lose their /A/ or /B/, so step 10 does not either, and step 11 returns false. The note in the same section names the case: "relative URL strings containing more double-dot URL path segments than needed to reach the target file (for example, EPUB/../../../../config.xml) are disallowed". The section's other MUST, a file that exists, is met, so only the depth check catches it. A twin with ../OEBPS/about.xhtml parses to https://a.example.org/A/OEBPS/about.xhtml and is valid.

## Question

In `OEBPS/content.xhtml`, a link has `href="../../OEBPS/about.xhtml"`. The first `..` reaches the root directory and the second one climbs above it. Parsed against the content URL of `OEBPS/content.xhtml`, which the container root URL determines, the link still gives the content URL of `about.xhtml`, a file in the container. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In the OCF abstract container, any URL string MUST be an absolute-url-with-fragment string or a valid-relative-ocf-URL-with-fragment string.

From the algorithm that defines a valid-relative-ocf-URL-with-fragment string, in the same section:

> 9. If testURLStringA does not start with https://a.example.org/ or testURLStringB does not start with https://b.example.org/, return true.

> 10. If testURLStringA starts with https://a.example.org/A/ and testURLStringB starts with https://b.example.org/B/, return true.

> 11. Return false.

## Expected result

Invalid. With the test root `https://a.example.org/A/`, the base is `https://a.example.org/A/OEBPS/content.xhtml` and the link parses to `https://a.example.org/OEBPS/about.xhtml`. With `https://b.example.org/B/` it parses to `https://b.example.org/OEBPS/about.xhtml`. Both keep their test host, so step 9 does not return true; both lose their `/A/` or `/B/`, so step 10 does not either, and step 11 returns false. The note in the same section names the case: "relative URL strings containing more double-dot URL path segments than needed to reach the target file (for example, EPUB/../../../../config.xml) are disallowed". The section's other MUST, a file that exists, is met, so only the depth check catches it. A twin with `../OEBPS/about.xhtml` parses to `https://a.example.org/A/OEBPS/about.xhtml` and is valid.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i href-above-root.epub -u --advisory` | ERROR RSC-026; INVALID | `href-above-root.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck href-above-root.epub -u` | ERROR RSC-026; INVALID | `href-above-root.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` gets `<a href="../../OEBPS/about.xhtml">A link</a>` after its paragraph text (`href_above_root()` in `scripts/lib/ocfvariants.py`).

## History

- 2026-12-19: First version.
