# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""The accessibility sets' changes to the two templates.

Every change asserts that it found what it expected.
"""

from __future__ import annotations

import json
import re

import navvariants as nv
import packagevariants as pv
import resourcevariants as rv

Files = pv.Files

SCHEMA = re.compile(r'<meta property="schema:(\w+)">([^<]*)</meta>')
NO_MEDIA = "It has no images, audio, video or other non-text content, and no known hazards."


def without(files: Files, name: str) -> Files:
    """No schema:<name> in the package document."""
    return pv._edit(files, lambda s: re.sub(rf' *<meta property="schema:{name}">[^<]*</meta>\n', "", s))


def epub2_form(files: Files) -> Files:
    """Each schema: property as an EPUB 2 meta, with name and content."""
    return pv._edit(files, lambda s: SCHEMA.sub(r'<meta name="schema:\1" content="\2"/>', s))


def other_prefix(files: Files) -> Files:
    """The schema: properties under a declared prefix of another name."""
    files = pv._edit(files, lambda s: s.replace('property="schema:', 'property="s:'))
    return pv.package_prefix(files, "s: http://schema.org/")


def claim(files: Files, value: str, *, certified: bool = True, refines: bool = False) -> Files:
    """A dcterms:conformsTo with this value and, unless certified is False,
    an a11y:certifiedBy, which refines the claim if asked."""
    files = pv._add_metadata(files, f'<meta property="dcterms:conformsTo"{' id="conf"' if refines else ""}>{value}</meta>')
    if certified:
        files = pv._add_metadata(files, f'<meta property="a11y:certifiedBy"{' refines="#conf"' if refines else ""}>veripublica</meta>')
    return files


def hazards(files: Files, *values: str) -> Files:
    """These schema:accessibilityHazard values in place of the template's none."""
    line = '<meta property="schema:accessibilityHazard">%s</meta>'
    return pv._replace(files, line % "none", "\n    ".join(line % v for v in values))


def epub2_without_all(files: Files) -> Files:
    """No schema: property in an EPUB 2 package document."""
    return pv._edit(files, lambda s: re.sub(r' *<meta name="schema:[^>]*/>\n', "", s))


def epub2_claim(files: Files, value: str, *, certified: bool = True) -> Files:
    """The claim, and the evaluator's name unless certified is False, as EPUB 2 metas."""
    files = pv._add_metadata(files, f'<meta name="dcterms:conformsTo" content="{value}"/>')
    if certified:
        files = pv._add_metadata(files, '<meta name="a11y:certifiedBy" content="veripublica"/>')
    return files


def doc(epub3, inner: str) -> str:
    """content.xhtml in the template's shape, with this content."""
    return epub3.xhtml("Content", pv.section(inner))


# The metadata stays true of a book with an image (#978, #989).
image_with_alternative = pv.book_has_image
image_no_alternative = pv.book_has_image_no_alt


def image_decorative(files: Files) -> Files:
    return pv._replace(files, NO_MEDIA, "It has one small decorative image, no audio or video, and no known hazards.")


def linked_record_only(files: Files) -> Files:
    """The template's schema: properties in OEBPS/record.json, which a link
    references, and none in the package document."""
    values: dict[str, list[str]] = {}
    for name, value in SCHEMA.findall(dict(files)[pv.OPF]):
        values.setdefault(name, []).append(value)
    assert len(values) == 5, values
    record = {"@context": "https://schema.org", "@type": "Book"} | {
        k: v if len(v) > 1 else v[0] for k, v in values.items()}
    files = pv._edit(files, lambda s: re.sub(r' *<meta property="schema:[^\n]*</meta>\n', "", s))
    files = pv._add_metadata(files, '<link rel="record" href="record.json" media-type="application/ld+json"/>')
    return files + [("OEBPS/record.json", json.dumps(record, indent=2, ensure_ascii=False) + "\n")]


def epub2_image_no_alternative(files: Files) -> Files:
    """pv.book_has_image_no_alt for an EPUB 2 package document."""
    mode = '<meta name="schema:accessMode" content="%s"/>'
    files = pv._replace(files, mode % "textual", f'{mode % "textual"}\n    {mode % "visual"}')
    return pv._replace(files, NO_MEDIA, "It has one small gray image without a text alternative, "
                                        "no audio or video, and no known hazards.")


def page_break(n: int, attrs: str = 'epub:type="pagebreak" role="doc-pagebreak" id="page{n}"') -> str:
    return f'<span {attrs.format(n=n)} aria-label="{n}"/>'


def paged(epub3, first: str = page_break(1), second: str = page_break(2)) -> str:
    """content.xhtml with page break markers for pages 1 and 2."""
    return doc(epub3, "\n".join(f"    <p>{mark}The text of page {n}.</p>"
                                for n, mark in ((1, first), (2, second))))


def paged_from_start(epub3) -> str:
    """The marker of page 1 before everything else in the document."""
    return rv.swap(paged(epub3, first=""), "<body>\n", f"<body>\n    {page_break(1)}\n")


def page_list(files: Files, *pages: int, targets: dict[int, str] | None = None) -> Files:
    """A page list in nav.xhtml that links these page break markers. `targets`
    gives a page another link than its marker's id."""
    targets = targets or {}
    items = "".join(f'        <li><a href="{targets.get(n, f"content.xhtml#page{n}")}">{n}</a></li>\n' for n in pages)
    return nv._add_nav(files, '    <nav epub:type="page-list" role="doc-pagelist">\n      <h2>Pages</h2>\n'
                              f"      <ol>\n{items}      </ol>\n    </nav>\n")


def page_features(files: Files, *names: str) -> Files:
    """The metadata of a book with page break markers or a page list."""
    line = '<meta property="schema:accessibilityFeature">%s</meta>'
    if line % "readingOrder" not in dict(files)[pv.OPF]:
        line = '<meta name="schema:accessibilityFeature" content="%s"/>'
    return pv._replace(files, line % "readingOrder", "\n    ".join(line % n for n in ("readingOrder", *names)))


def epub2_paged(epub2) -> str:
    """content.xhtml of an EPUB 2 book with link targets for pages 1 and 2."""
    return rv.swap(epub2.content_doc(), "    </div>", "".join(
        f'    <p><span id="page{n}"></span>The text of page {n}.</p>\n' for n in (1, 2)) + "    </div>")


def epub2_page_list(files: Files) -> Files:
    """A pageList in toc.ncx for the two pages of epub2_paged()."""
    targets = "".join(
        f'    <pageTarget id="pt{n}" type="normal" value="{n}" playOrder="{n + 2}">\n'
        f"      <navLabel><text>{n}</text></navLabel>\n"
        f'      <content src="content.xhtml#page{n}"/>\n    </pageTarget>\n' for n in (1, 2))
    out = []
    for name, data in files:
        if name.endswith("toc.ncx"):
            data = rv.swap(data, "  </navMap>\n", f"  </navMap>\n  <pageList>\n{targets}  </pageList>\n")
            for meta in ("totalPageCount", "maxPageNumber"):
                data = rv.swap(data, f'"dtb:{meta}" content="0"', f'"dtb:{meta}" content="2"')
        out.append((name, data))
    return out
