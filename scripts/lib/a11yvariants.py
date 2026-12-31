# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""The accessibility sets' changes to the EPUB 3 template.

Every change asserts that it found what it expected.
"""

from __future__ import annotations

import re

import packagevariants as pv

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


def doc(epub3, inner: str) -> str:
    """content.xhtml in the template's shape, with this content."""
    return epub3.xhtml("Content", pv.section(inner))


# The metadata stays true of a book with an image (#978, #989).
image_with_alternative = pv.book_has_image
image_no_alternative = pv.book_has_image_no_alt


def image_decorative(files: Files) -> Files:
    return pv._replace(files, NO_MEDIA, "It has one small decorative image, no audio or video, and no known hazards.")
