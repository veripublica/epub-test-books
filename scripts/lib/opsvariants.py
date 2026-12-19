# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Pieces the OPS 2.0.1 content document sets share.

A set's content.xhtml is the EPUB 2 template's, with its own body and head
elements, and any extra manifest items in the form the template's
`package()` takes. Every change asserts that it found what it expected.
"""

from __future__ import annotations

import minijpeg
import minimedia

Files = list[tuple[str, str | bytes]]

DOCTYPE = ('<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.1//EN" '
           '"http://www.w3.org/TR/xhtml11/DTD/xhtml11.dtd">')
LINK = '<link rel="stylesheet" type="text/css" href="style.css"/>'
SVG_NS = 'xmlns="http://www.w3.org/2000/svg"'

JPG = ("image", "image.jpg", "image/jpeg", minijpeg.gray_jpeg())
BMP = ("bmp", "image.bmp", "image/bmp", minimedia.gray_bmp())


def css(data: str | bytes, media_type: str = "text/css") -> tuple:
    return ("css", "style.css", media_type, data)


def doc(epub2, inner: str, head: list[str] = ()) -> str:
    """content.xhtml with `inner` in its div, and `head` elements added."""
    html = epub2.xhtml("Content", '    <div id="content">\n    <h1>Content</h1>\n'
                                  f"{inner}\n    </div>")
    for element in head:
        html = swap(html, "  </head>", f"    {element}\n  </head>")
    return html


def without_doctype(files: Files) -> Files:
    """The files with the XHTML 1.1 DOCTYPE taken out of content.xhtml.
    OPS 2.0.1 §2.1: a content document with inline SVG or an XML island
    must not reference the XHTML DTD (#973)."""
    return [(n, swap(d, DOCTYPE + "\n", "") if n == "OEBPS/content.xhtml" else d)
            for n, d in files]


def swap(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, f"expected exactly one {old!r}"
    return text.replace(old, new)


def edit(files: Files, name: str, change) -> Files:
    out = []
    for n, data in files:
        if n == name:
            new = change(data)
            assert new != data, "the change did nothing"
            data = new
        out.append((n, data))
    return out


def content(files: Files, change) -> Files:
    return edit(files, "OEBPS/content.xhtml", change)


def encoded(html: str, encoding: str, charset: str) -> bytes:
    """The document re-declared and encoded in another encoding."""
    html = swap(html, 'encoding="UTF-8"', f'encoding="{encoding}"')
    html = swap(html, "charset=utf-8", f"charset={charset}")
    return html.encode(encoding.lower())


# --- DTBook content documents (#1035, #1036) ---------------------------------

DTBOOK_DOCTYPE = ('<!DOCTYPE dtbook PUBLIC "-//NISO//DTD dtbook 2005-2//EN" '
                  '"http://www.daisy.org/z3986/2005/dtbook-2005-2.dtd"')

# An internal subset that adds an SVG square to the DTD's externalblock hook,
# so the document stays valid against the DTBook DTD as extended.
DTBOOK_SVG_SUBSET = (' [\n'
                     '<!ENTITY % externalblock "| svg">\n'
                     '<!ELEMENT svg (rect)>\n'
                     '<!ATTLIST svg xmlns CDATA #FIXED "http://www.w3.org/2000/svg" width CDATA #IMPLIED'
                     ' height CDATA #IMPLIED viewBox CDATA #IMPLIED>\n'
                     '<!ELEMENT rect EMPTY>\n'
                     '<!ATTLIST rect width CDATA #IMPLIED height CDATA #IMPLIED fill CDATA #IMPLIED>\n'
                     ']')
DTBOOK_SVG = ('        <svg xmlns="http://www.w3.org/2000/svg" width="40" height="40" viewBox="0 0 40 40">'
              '<rect width="40" height="40" fill="gray"/></svg>\n')


def dtbook_doc(info, subset: str = "", block: str = "") -> str:
    """A DTBook 2005-2 document with the head metadata Z39.86-2005 section 4.1 asks for."""
    from epubbook import esc
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            f'{DTBOOK_DOCTYPE}{subset}>\n'
            '<dtbook xmlns="http://www.daisy.org/z3986/2005/dtbook/" version="2005-2" xml:lang="en">\n'
            '  <head>\n'
            f'    <meta name="dtb:uid" content="{esc(info.identifier)}"/>\n'
            f'    <meta name="dc:Title" content="{esc(info.title)}"/>\n'
            '  </head>\n'
            '  <book>\n'
            '    <frontmatter>\n'
            f'      <doctitle>{esc(info.title)}</doctitle>\n'
            '    </frontmatter>\n'
            '    <bodymatter>\n'
            '      <level1>\n'
            '        <h1>Content</h1>\n'
            '        <p>This is the document a set changes. Here it is a DTBook document.</p>\n'
            f'{block}'
            '      </level1>\n'
            '    </bodymatter>\n'
            '  </book>\n'
            '</dtbook>\n')


def dtbook_book(files: Files, doc: str) -> Files:
    """content.xhtml replaced by content.xml, application/x-dtbook+xml, in the manifest, spine and NCX."""
    out = []
    for n, d in files:
        if n == "OEBPS/content.xhtml":
            out.append(("OEBPS/content.xml", doc))
            continue
        if n == "OEBPS/package.opf":
            d = swap(d, '<item id="content" href="content.xhtml" media-type="application/xhtml+xml"/>',
                     '<item id="content" href="content.xml" media-type="application/x-dtbook+xml"/>')
        if n == "OEBPS/toc.ncx":
            d = swap(d, 'src="content.xhtml"', 'src="content.xml"')
        out.append((n, d))
    return out


# --- Out-of-line XML islands (#1032, #1033) ------------------------------------

ISLAND_NS = "https://example.org/ns/note"
ISLAND_TYPE = "application/vnd.epub-test-books.note+xml"
ISLAND = ('<?xml version="1.0" encoding="UTF-8"?>\n'
          '<!DOCTYPE note [\n'
          '<!ELEMENT note (#PCDATA)>\n'
          f'<!ATTLIST note xmlns CDATA #FIXED "{ISLAND_NS}">\n'
          ']>\n'
          f'<note xmlns="{ISLAND_NS}">A note.</note>\n')
ISLAND_CSS = "note { display: block; margin: 1em; }\n"


def island_book(files: Files, required_namespace: bool = True) -> Files:
    """note.xml in the manifest and the spine, with fallback-style naming note.css."""
    rn = f' required-namespace="{ISLAND_NS}"' if required_namespace else ""
    out = []
    for n, d in files:
        if n == "OEBPS/package.opf":
            d = swap(d, "  </manifest>",
                     f'    <item id="note" href="note.xml" media-type="{ISLAND_TYPE}"{rn} fallback-style="notecss"/>\n'
                     '    <item id="notecss" href="note.css" media-type="text/css"/>\n  </manifest>')
            d = swap(d, "  </spine>", '    <itemref idref="note"/>\n  </spine>')
        out.append((n, d))
    return out + [("OEBPS/note.xml", ISLAND), ("OEBPS/note.css", ISLAND_CSS)]


# --- Fonts (#1037, #1038) ----------------------------------------------------------

def font_face_book(epub2, info, descriptors: str = "") -> Files:
    """style.css with an @font-face rule for fonts/box.ttf, listed as application/vnd.ms-opentype."""
    import minifont
    sheet = ('@font-face { font-family: "Box"; src: url(fonts/box.ttf);' + descriptors + ' }\n'
             'p { font-family: "Box", serif; }\n')
    return epub2.package(info, content=doc(epub2, '    <p>Content.</p>', head=[LINK]),
                         extra=[css(sheet), ("font", "fonts/box.ttf", "application/vnd.ms-opentype", minifont.font())])
