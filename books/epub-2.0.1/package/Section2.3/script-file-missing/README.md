# An EPUB 2 script file that does not exist

- Book: `script-file-missing.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.3/script-file-missing/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, after `script-file-not-in-manifest`
- Issue: [#1115](https://github.com/veripublica/epub-test-books/issues/1115)
- Other clauses: OCF 2.0.1 section 3.5.1

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml has a script element whose src names script.js. No such file is in the container, and the manifest does not list one. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. A script file the book uses must be listed in the manifest, and every file the manifest lists must be in the container.

## Question

`content.xhtml` has a `script` whose `src` names `script.js`. The file is not in the container, and the manifest does not list it. Does a validator reject the book?

## Clause

OPF 2.0.1, [`Section2.3`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.3):

> The required manifest must provide a list of all the files that are part of the publication

OCF 2.0.1, [section 3.5.1](https://idpf.org/epub/20/spec/OCF_2.0.1_draft.doc) (Container – META-INF/container.xml (Required); Recommended Specification, 4 September 2010):

> The `<manifest>` element contained within the OPF root package file specifies the one and only manifest used for OPS processing; all items referenced in this manifest MUST be included in the ZIP archive.

## Expected result

Invalid. A script file the book uses must be listed in the manifest, and every file the manifest lists must be in the container.

No single sentence says that the target of a `script` must exist; the result follows from the two together. That a script file must be listed was [answered](https://github.com/w3c/epub-specs/discussions/3147#discussioncomment-20803057) by the specification's editor in [w3c/epub-specs#3147](https://github.com/w3c/epub-specs/discussions/3147), for a file that is in the container but not listed (`script-file-not-in-manifest`). The editor was not asked about a file that does not exist. Listing it would not help: `manifest-file-missing` shows that defect.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i script-file-missing.epub -u --advisory` | no findings; VALID | `script-file-missing.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck script-file-missing.epub -u` | no findings; VALID | `script-file-missing.epubcheck-5.4.0.txt` |

Neither agrees with the expected result. Both report nothing and call the book valid.

- **epubveri: missed.** No issue; its maintainers asked for this book.
- **epubcheck: missed.** No upstream issue.

## Build

The `head` of `content.xhtml` holds `<script type="text/javascript" src="script.js"></script>`. No `script.js` is put in the container.

## History

- 2026-12-27: First version.
