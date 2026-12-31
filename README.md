# epub-test-books

These are small EPUBs for testing EPUB tools. Each book asks one question: it
shows one rule from the EPUB or CSS specifications, or one defect I have seen
in real books, and nothing else. If your validator, converter or reader trips
over one, you can tell exactly what it tripped over.

Every book starts from a template that is already valid, so the only finding
it raises is the one it was built for. I write the expected result from the
specification before the book exists, and I run every book through two
validators, [epubveri](https://github.com/veripublica/epubveri) and
[epubcheck](https://github.com/w3c/epubcheck), keeping their outputs next to
it. Where either of them disagrees with the specification, the book's
README says so and why. None of the books
contain commercial content.

The expected result says whether the book is valid, so it settles what a
validator should answer. It does not say what a reader, editor or converter
should do with the book. For those, look at what the specification asks of
your kind of tool and at the features you support: a reader may leave out an
optional feature, or refuse a broken book, and still be right. The invalid
books are a good way to see how your tool handles an error.

The latest release, v0.19.0, holds the two templates, one for EPUB 3 and one
for EPUB 2, and 1185 sets: the EPUB container, the package document, the
navigation document, publication resources, content documents, fixed layout
and media overlays in EPUB 3; the container, content documents, and the
package and NCX in EPUB 2; the CSS that EPUB style sheets use; 18 sets for
rules that are settled in the EPUB 3.4 draft; and 68 sets for accessibility
checks, which have a second expected result of their own. Every book
is listed on one page, [`books/INDEX.md`](./books/INDEX.md), with what it
should give and what each validator says, and
[`books/DIFFERENCES.md`](./books/DIFFERENCES.md) lists only the books where a
validator differs from the specification. Each release also has every book
in one download, as a zip or a tar.gz with the same files, and the differing
books in a smaller download of their own.

To use the books in CI, check out a release tag and read them in place:

```yaml
- uses: actions/checkout@v7
  with:
    repository: veripublica/epub-test-books
    ref: v0.19.0
    path: epub-test-books
```

Pin a tag rather than `main`, because every new set changes what your tests
see.

If a book broke your tool, or you know a rule nobody checks, open an issue.
You don't need to build anything: I make the book, and the discussion stays
under the issue for anyone to read. If you think a book's expected result is
wrong, say so there too. [`CONTRIBUTING.md`](./CONTRIBUTING.md) explains how
a set is built and checked. The folder layout, the release rules
and the rest of the detail are in [`AGENTS.md`](./AGENTS.md). If you believe
a book here carries your work, open an issue or write to me at
baris@kayadelen.com: I remove the book first and we talk after.

## Licence

The books and documentation are [CC BY 4.0](./LICENSE), and the build scripts
are [AGPL-3.0-only](./LICENSE-AGPL). [`NOTICE`](./NOTICE) has the details. If
you copy books into your own project, one line of credit is enough:

```
EPUB test books © veripublica contributors, CC BY 4.0, https://github.com/veripublica/epub-test-books
```
