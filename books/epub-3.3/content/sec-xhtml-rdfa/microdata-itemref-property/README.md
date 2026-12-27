# An `itemprop` that belongs to an item only through `itemref`

- Book: `microdata-itemref-property.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-rdfa/microdata-itemref-property/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1010
- Issue: [#1010](https://github.com/veripublica/epub-test-books/issues/1010)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml gets \<div itemscope="" itemtype="https://schema.org/Book" itemref="title">\</div> and then \<p id="title" itemprop="name">A test book.\</p>. The p has no ancestor with itemscope; the item reaches it through itemref. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The div is an item, and its itemref names the p, so finding the properties of the item adds the p to pending and then to results, and its itemprop adds the property name to that item. It is the valid twin of microdata-itemprop-no-item (a p with the same itemprop and text, no id and no item) and the counterpart of microdata-itemref-no-itemscope. A checker that looks only for an itemscope ancestor rejects this book.

## Question

`content.xhtml` gets `<div itemscope="" itemtype="https://schema.org/Book" itemref="title"></div>` and then `<p id="title" itemprop="name">A test book.</p>`. The `p` has no ancestor with `itemscope`; the item reaches it through `itemref`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`names:-the-itemprop-attribute`](https://html.spec.whatwg.org/multipage/microdata.html#names:-the-itemprop-attribute) (5.2.3 Names: the itemprop attribute):

> Every HTML element may have an itemprop attribute specified, if doing so adds one or more properties to one or more items (as defined below).

HTML Living Standard, [`associating-names-with-items`](https://html.spec.whatwg.org/multipage/microdata.html#associating-names-with-items) (5.2.5 Associating names with items):

> If root has an itemref attribute, split the value of that itemref attribute on ASCII whitespace. For each resulting token ID, if there is an element in the tree of root with the ID ID, then add the first such element to pending.

> If current has an itemprop attribute specified and has one or more property names, then add current to results.

## Expected result

Valid. The `div` is an item, and its `itemref` names the `p`, so finding the properties of the item adds the `p` to pending and then to results, and its `itemprop` adds the property `name` to that item. It is the valid twin of `microdata-itemprop-no-item` (a `p` with the same `itemprop` and text, no `id` and no item) and the counterpart of `microdata-itemref-no-itemscope`. A checker that looks only for an `itemscope` ancestor rejects this book.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i microdata-itemref-property.epub -u --advisory` | no findings; VALID | `microdata-itemref-property.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck microdata-itemref-property.epub -u` | no findings; VALID | `microdata-itemref-property.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<div itemscope="" itemtype="https://schema.org/Book" itemref="title"></div>` and then `<p id="title" itemprop="name">A test book.</p>` (`microdata_itemref_property()` in `scripts/lib/xhtmlextvariants.py`).

## History

- 2026-12-19: First version.
