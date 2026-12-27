# An EPUB 2 script file that is not in the manifest

- Book: `script-file-not-in-manifest.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.3/script-file-not-in-manifest/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for places where it still follows epubcheck instead of the specification; built after the answer in w3c/epub-specs#3147
- Issue: [#1114](https://github.com/veripublica/epub-test-books/issues/1114)
- Other clauses: OPF 2.0.1 `Section1.4.1.2`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml has a script element whose src names script.js. The file is in the container, but the manifest does not list it. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. The script file is part of the publication, so the manifest must list it.

## Question

`content.xhtml` has a `script` whose `src` names `script.js`. The file is in the container, but the manifest does not list it. Does a validator reject the book?

## Clause

OPF 2.0.1, [`Section2.3`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.3):

> The required manifest must provide a list of all the files that are part of the publication

OPF 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section1.4.1.2):

> the OPF Package Document includes one and only one manifest entry corresponding to each other file in the OPS Publication excluding the file or files that make up the OPF Package Document itself; and

## Expected result

Invalid. The script file is part of the publication, so the manifest must list it.

OPS 2.0.1 section 2.3.7, on `script`, does not mention the manifest, so this was asked in [w3c/epub-specs#3147](https://github.com/w3c/epub-specs/discussions/3147). The specification's editor [answered](https://github.com/w3c/epub-specs/discussions/3147#discussioncomment-20803057) that scripts "are publication resources so they only have to be listed in the manifest", not in the spine.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i script-file-not-in-manifest.epub -u --advisory` | ERROR RSC-008, USAGE OPF-003; INVALID | `script-file-not-in-manifest.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck script-file-not-in-manifest.epub -u` | USAGE OPF-003; VALID | `script-file-not-in-manifest.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: RSC-008 is the script file that the manifest does not list. epubcheck does not: USAGE OPF-003 says that the container holds a file the manifest does not list, but not that the book uses it, and epubcheck calls the book valid.

- **epubcheck: missed.** No upstream issue.

The epubveri USAGE message here needs `-u`. None is an `--advisory` finding.

epubveri 0.62.0 gave only USAGE OPF-003 and called this book VALID. 0.63.0 is the first release with the fix.

## Build

`OEBPS/script.js` holds `var a = 1;` and is put in the container with no manifest item. The `head` of `content.xhtml` holds `<script type="text/javascript" src="script.js"></script>`.

## History

- 2026-12-27: First version.
