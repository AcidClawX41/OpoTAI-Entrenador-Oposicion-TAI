# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Respuestas propias (``own_answer_key``) y plantillas escaneadas transcritas (``transcription``)."""

from __future__ import annotations

import pymupdf
import pytest

from opotai.answer_key import key_from_letters, load_answer_key
from opotai.parse_exam import BuildError, own_answer_key


def test_own_answer_key_builds_entries_ignoring_spaces():
    key = own_answer_key({"own_answer_key": {"p2-s1": {"questions": "AB CD", "reserve": "D"}}})
    assert key.order == ["p2-s1"]
    assert [key.get("p2-s1", False, n).answer for n in range(1, 5)] == ["A", "B", "C", "D"]
    assert key.get("p2-s1", True, 1).answer == "D"
    assert key.counts() == {"p2-s1": (4, 1)}


def test_own_answer_key_rejects_non_letters():
    with pytest.raises(BuildError, match="no es A-D"):
        own_answer_key({"own_answer_key": {"p1": {"questions": "AXB"}}})


def test_transcribed_key_marks_annulled_with_dash():
    key = key_from_letters({"p1": {"questions": "AB -D", "reserve": "-C"}}, allow_annulled=True)
    e = key.get("p1", False, 3)
    assert e.annulled and e.answer is None
    assert key.get("p1", False, 4).answer == "D"
    assert key.get("p1", True, 1).annulled
    assert key.get("p1", True, 2).answer == "C"


def test_dash_is_rejected_without_allow_annulled():
    with pytest.raises(ValueError, match="no es A-D"):
        key_from_letters({"p1": {"questions": "A-"}})


def test_transcription_rejected_when_pdf_has_text(tmp_path):
    pdf = tmp_path / "plantilla.pdf"
    doc = pymupdf.open()
    doc.new_page().insert_text((72, 72), "1. a")
    doc.save(pdf)
    with pytest.raises(ValueError, match="capa de texto"):
        load_answer_key(pdf, {"transcription": {"p1": {"questions": "A"}}})


def test_transcription_used_for_scanned_pdf(tmp_path):
    pdf = tmp_path / "escaneo.pdf"
    doc = pymupdf.open()
    doc.new_page()  # sin texto, como un escaneo
    doc.save(pdf)
    key = load_answer_key(pdf, {"transcription": {"p1": {"questions": "-B"}}})
    assert key.get("p1", False, 1).annulled
    assert key.get("p1", False, 2).answer == "B"
