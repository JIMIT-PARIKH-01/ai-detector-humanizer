"""Tests for document text extraction."""

import zipfile

from ai_text_toolkit.docio import extract_text


def test_odt_preserves_heading_and_paragraph_order(tmp_path):
    content_xml = """<?xml version="1.0" encoding="UTF-8"?>
    <office:document-content
        xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0"
        xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0">
      <office:body>
        <office:text>
          <text:h>Introduction</text:h>
          <text:p>First section.</text:p>
          <text:h>Conclusion</text:h>
          <text:p>Final section.</text:p>
        </office:text>
      </office:body>
    </office:document-content>
    """

    document = tmp_path / "ordered.odt"
    with zipfile.ZipFile(document, "w") as archive:
        archive.writestr("content.xml", content_xml)

    assert extract_text(document) == (
        "Introduction\nFirst section.\nConclusion\nFinal section."
    )
