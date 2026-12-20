# An XHTML `ops:case` holding `ruby` with no `required-modules`

- Book: `case-ruby-no-required-modules.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section2.6.3.1.2.2/case-ruby-no-required-modules/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: paskal, in #1041
- Issue: [#1041](https://github.com/veripublica/epub-test-books/issues/1041)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an ops:case with required-namespace set to XHTML holds a ruby element and has no required-modules attribute. The book is case-required-modules with required-modules="ruby" removed. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. The island is XHTML, a Preferred Vocabulary, and uses ruby, an Extended Module, so required-modules must be present, and it is not. The Appendix B schema makes required-modules optional without encoding this condition; the prose requires it for ruby. This is case-required-modules (valid, required-modules="ruby") without the attribute. Like that set, the document has no DOCTYPE.

## Question

In `content.xhtml`, an `ops:case` with `required-namespace` set to XHTML holds a `ruby` element and has no `required-modules` attribute. The book is `case-required-modules` with `required-modules="ruby"` removed. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section2.6.3.1.2.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.6.3.1.2.2):

> An Inline XML Island authored in a Preferred Vocabulary by definition incorporates use of Extended Modules. In this case, and with non-Preferred Vocabulary islands utilizing Extended Modules, the required-modules attribute must be present along with the required-namespace attribute.

> For XHTML, in the context of OPS, the Extended Modules include ruby, forms, server-side-image-map, and intrinsic-events.

## Expected result

Invalid. The island is XHTML, a Preferred Vocabulary, and uses ruby, an Extended Module, so `required-modules` must be present, and it is not. The Appendix B schema makes `required-modules` optional without encoding this condition; the prose requires it for ruby. This is `case-required-modules` (valid, `required-modules="ruby"`) without the attribute. Like that set, the document has no DOCTYPE.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i case-ruby-no-required-modules.epub -u --advisory` | ERROR SPEC-011; INVALID | `case-ruby-no-required-modules.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck case-ruby-no-required-modules.epub -u` | no findings; VALID | `case-ruby-no-required-modules.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: SPEC-011 is an `ops:case` that uses the ruby module with no `required-modules`. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.59.0 gave no finding here and called this book VALID. 0.60.0 is the first release with the fix.

## Build

`case-required-modules` with `required-modules="ruby"` removed from the `ops:case`. As in that set, `content.xhtml` has no DOCTYPE, since it holds an XML island (OPS 2.0.1 Section 2.1).

## History

- 2026-12-19: First version.
