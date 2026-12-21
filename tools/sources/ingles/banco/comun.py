# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Metadatos y ayudante común del banco de Inglés técnico de IT (no oficial). Autor: Eric Valls Gramunt."""

from __future__ import annotations

REVIEWED = "2026-12-21"

TITLE = "OpoTAI · Inglés técnico de IT (AENA/ENAIRE, no oficial)"

DESCRIPTION = (
    "**Banco de práctica NO OFICIAL** de elaboración propia para la parte de **inglés técnico** de "
    "las plazas de informática del Grupo Aena: la prueba de **Técnico/a de Informática TIC (IIIJ05)** "
    "de Aena, que incluye 20 preguntas eliminatorias sobre la traducción de un texto técnico, y el "
    "inglés **B2** de las plazas de titulados de Aena y ENAIRE (IIIJ01 Proyectos de Sistemas de "
    "Información, IIIJ02 Analista). **No forma parte del temario TAI de la AGE** ni procede de Aena, "
    "ENAIRE o ningún tribunal: ninguna de las dos entidades publica sus cuestionarios. La primera parte "
    "entrena vocabulario por áreas, siglas, *false friends*, verbos frasales y gramática de "
    "documentación; la segunda trae cinco textos técnicos breves (manual, aviso de seguridad, ticket, "
    "notas de versión y política TIC) con preguntas de traducción y comprensión. Las preguntas tienen "
    "4 opciones (las de inglés técnico de Aena tienen 3, con +0,5 por acierto y −0,2 por error). "
    "Nivel B1-B2. **Fecha de revisión: 21/12/2026.** Teoría en `data/extra/ingles-tecnico/`."
)

SOURCE_NOTES = (
    "Elaboración propia de OpoTAI, no oficial; respuestas propias. El formato se basa en las bases "
    "oficiales consultadas el 21/12/2026: programa de selección 2026 de IIIJ05 Técnico/a de "
    "Informática TIC de Aena (inglés técnico: 20 preguntas de traducción directa de un texto técnico, "
    "eliminatoria) y convocatorias de niveles A y B de Aena (01/07/2026) y ENAIRE (06/11/2026), con "
    "requisito de inglés B2. Los textos y organismos de los supuestos son ficticios. Detalle y fuentes en "
    "docs/datos/aena-enaire.md."
)

DOCUMENTS = [
    {
        "kind": "otro",
        "title": "Aena · Programa de selección 2026, IIIJ05 Técnico/a de Informática TIC",
        "url": "https://empleo.aena.es/ocupaciones/Lists/Ocupaciones/Attachments/144/3.Programa_IIIJ05_TIC.pdf",
    },
    {
        "kind": "otro",
        "title": "Aena Empleo · convocatorias de nivel D (29/04/2026) y de niveles A y B (01/07/2026)",
        "url": "https://empleo.aena.es/",
    },
    {
        "kind": "otro",
        "title": "ENAIRE Empleo · convocatoria de selección externa de niveles A y B de 06/11/2026",
        "url": "https://empleo.enaire.es/empleo/",
    },
    {
        "kind": "otro",
        "title": "RFC 2119 · Key words for use in RFCs to Indicate Requirement Levels",
        "url": "https://www.rfc-editor.org/rfc/rfc2119",
    },
]

AREAS = {
    "vocabulario",
    "siglas",
    "false-friends",
    "phrasal-verbs",
    "gramatica",
    "comprension-lectora",
}


def q(
    area: str,
    text: str,
    ok: tuple[str, str],
    wrong: list[tuple[str, str]],
    explanation: str,
    tags: tuple[str, ...] | list[str] = (),
    refs: tuple[str, ...] | list[str] = (),
) -> dict:
    """Una pregunta: la opción correcta con su nota, tres distractores con la suya y la explicación.

    ``build_bank.py`` coloca la correcta en la letra que toca para que el reparto A/B/C/D quede
    equilibrado; los distractores conservan su orden.
    """
    if area not in AREAS:
        raise SystemExit(f"área desconocida: {area}")
    return {
        "area": area,
        "text": text,
        "ok": ok,
        "wrong": wrong,
        "explanation": explanation,
        "tags": tuple(tags),
        "refs": tuple(refs),
    }
