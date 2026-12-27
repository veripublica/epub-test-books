# An empty `seq` in a media overlay

- Book: `seq-empty.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/media-overlays/sec-smil-seq-elem/seq-empty/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #998
- Issue: [#998](https://github.com/veripublica/epub-test-books/issues/998)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

Start from seq, and close the seq empty, \<seq id="s1" epub:textref="content.xhtml#content" epub:type="chapter"/>, with the par that pairs p1 with the audio moved out beside it, as a child of body. The seq keeps its epub:textref, and the par still refers to content.xhtml. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The seq holds neither a par nor a seq. body-empty tests the same sentence on body; this is the seq content model, which a checker may test separately. seq-no-textref is a different defect, a seq without epub:textref.

## Question

Start from `seq`, and close the `seq` empty, `<seq id="s1" epub:textref="content.xhtml#content" epub:type="chapter"/>`, with the `par` that pairs `p1` with the audio moved out beside it, as a child of `body`. The `seq` keeps its `epub:textref`, and the `par` still refers to `content.xhtml`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-smil-seq-elem`](https://www.w3.org/TR/epub-33/#sec-smil-seq-elem):

> In any order: seq [0 or more] par [0 or more] MUST include at least one par or seq.

## Expected result

Invalid. The `seq` holds neither a `par` nor a `seq`. `body-empty` tests the same sentence on `body`; this is the `seq` content model, which a checker may test separately. `seq-no-textref` is a different defect, a `seq` without `epub:textref`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i seq-empty.epub -u --advisory` | ERROR RSC-005; INVALID | `seq-empty.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck seq-empty.epub -u` | ERROR RSC-005; INVALID | `seq-empty.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages. epubcheck reports the content model, "element \"seq\" incomplete; expected element \"par\" or \"seq\"" (RSC-005).

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.59.0 gave no finding here and called this book VALID. 0.60.0 is the first release with the fix.

## Build

`seq` with the `seq` closed empty, `<seq id="s1" epub:textref="content.xhtml#content" epub:type="chapter"/>`, and the `par` that pairs `p1` with the audio moved out beside it, as a child of `body`. The package gives the overlay's duration and the total, both `0:00:03`, the length of the one clip.

## History

- 2026-12-19: First version.
