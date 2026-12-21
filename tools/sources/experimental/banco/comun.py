# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Metadatos y ayudante común del banco experimental 2027 (no oficial). Autor: Eric Valls Gramunt."""

from __future__ import annotations

REVIEWED = "2026-12-21"

TITLE = "OpoTAI · Banco experimental 2027 (no oficial)"

DESCRIPTION = (
    "**Banco experimental y NO OFICIAL** de elaboración propia para preparar el examen TAI de "
    "ingreso libre de la convocatoria de 2026 (BOE-A-2026-24839, examen previsto en 2027). No "
    "procede del INAP ni de ningún tribunal: son preguntas de práctica con el estilo, la "
    "estructura y la dificultad de los exámenes oficiales. Cubre las novedades del programa: el "
    "tema nuevo II.6 (inteligencia artificial, uso responsable y riesgos, inteligencia de "
    "negocio, cuadros de mando, OLTP y OLAP), el Reglamento europeo de IA en el I.7, las guías "
    "CCN-STIC 800 en el I.8, la videoconferencia en el II.2, las metodologías clásicas y ágiles "
    "con la integración continua en el III.9 y el cloud computing en el IV.3. La segunda parte "
    "trae cuatro supuestos con el formato nuevo, que combina el bloque II con el III o con el IV. "
    "**Fecha de revisión normativa: 21/12/2026** (Reglamento (UE) 2024/1689 tal como lo modifica "
    "el Reglamento (UE) 2026/1744, «Ómnibus digital sobre IA»). Las preguntas con fechas o "
    "artículos llevan la etiqueta «caducable»: revísalas si cambia la normativa antes del examen."
)

SOURCE_NOTES = (
    "Elaboración propia de OpoTAI, no oficial. Respuestas propias (no hay plantilla oficial). Cada "
    "dato normativo se ha comprobado en el BOE (textos consolidados y publicaciones del DOUE en "
    "boe.es) a 21/12/2026. El campo «block» de los supuestos indica el bloque dominante (III o IV); "
    "todos combinan además el bloque II, como prevé la convocatoria de 2026 («bloques II y III o "
    "bien II y IV»). El reparto de preguntas del bloque II en cada supuesto es una hipótesis propia."
)

DOCUMENTS = [
    {
        "kind": "otro",
        "title": "Convocatoria TAI 2026 (Resolución de 24/11/2026, BOE-A-2026-24839): programa y estructura",
        "url": "https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839",
    },
    {
        "kind": "otro",
        "title": "Reglamento (UE) 2024/1689 de inteligencia artificial (DOUE-L-2024-81079)",
        "url": "https://www.boe.es/buscar/doc.php?id=DOUE-L-2024-81079",
    },
    {
        "kind": "otro",
        "title": "Reglamento (UE) 2026/1744, «Ómnibus digital sobre IA» (DOUE-L-2026-81147)",
        "url": "https://www.boe.es/buscar/doc.php?id=DOUE-L-2026-81147",
    },
    {
        "kind": "otro",
        "title": "Real Decreto 311/2022, Esquema Nacional de Seguridad (texto consolidado)",
        "url": "https://www.boe.es/buscar/act.php?id=BOE-A-2022-7191",
    },
    {
        "kind": "otro",
        "title": "Real Decreto 729/2023, Estatuto de la AESIA (texto consolidado)",
        "url": "https://www.boe.es/buscar/act.php?id=BOE-A-2023-18911",
    },
]


def q(
    topic: str,
    text: str,
    options: list[str],
    answer: str,
    explanation: str,
    notes: list[str | None],
    refs: tuple[str, ...] | list[str] = (),
    tags: tuple[str, ...] | list[str] = (),
    media: list[dict] | None = None,
) -> dict:
    """Una pregunta: 4 opciones, letra correcta, explicación y nota por distractor (None en la correcta)."""
    return {
        "topic": topic,
        "text": text,
        "options": options,
        "answer": answer,
        "explanation": explanation,
        "notes": notes,
        "refs": refs,
        "tags": tags,
        "media": media or [],
    }
