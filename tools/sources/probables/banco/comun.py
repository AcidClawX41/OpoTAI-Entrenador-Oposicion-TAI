# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Metadatos y ayudante común del banco «Preguntas probables 2027» (no oficial).

Autor: Eric Valls Gramunt.
"""

from __future__ import annotations

REVIEWED = "2026-12-21"

TITLE = "OpoTAI · Preguntas probables 2027 (no oficial)"

DESCRIPTION = (
    "**Banco NO OFICIAL** de elaboración propia con las preguntas más probables del examen TAI de "
    "ingreso libre de la convocatoria de 2026 (BOE-A-2026-24839, examen previsto en 2027). No "
    "procede del INAP ni de ningún tribunal y **nadie conoce las preguntas reales**: es una "
    "predicción fundamentada. Las preguntas se reparten por tema en proporción a las preguntas "
    "esperadas según los 16 exámenes oficiales de 2015 a 2025, con más peso para 2023-2025, y "
    "tratan los conceptos que más se repiten (método y cifras en «Predicción del examen TAI 2027», "
    "docs/datos/prediccion-2027.md). El peso va a los temas clásicos más preguntados; las "
    "novedades del programa de 2026 tienen unas pocas preguntas aquí y su banco propio "
    "(«Banco experimental 2027»). Los enunciados son nuevos: no copian los del INAP. Cada pregunta "
    "explica la respuesta correcta con su norma o estándar y por qué falla cada opción, y lleva "
    "su frecuencia histórica (frecuencia-alta o frecuencia-media). **Fecha de revisión normativa: "
    "21/12/2026.** Las preguntas con fechas, plazos o artículos llevan la etiqueta «caducable»: "
    "revísalas si cambia la normativa antes del examen."
)

SOURCE_NOTES = (
    "Elaboración propia de OpoTAI, no oficial. Respuestas propias (no hay plantilla oficial). El "
    "reparto por temas sale de tools/qa/prediccion_2027.py (data/meta/prioridad-temas.json). Cada "
    "dato normativo se ha comprobado en el BOE (textos consolidados y publicaciones del DOUE en "
    "boe.es) a 21/12/2026; los datos técnicos, en el estándar o la especificación citados en cada "
    "pregunta. Ningún enunciado reproduce uno oficial del INAP."
)

DOCUMENTS = [
    {
        "kind": "otro",
        "title": "Convocatoria TAI 2026 (Resolución de 24/11/2026, BOE-A-2026-24839): programa y estructura",
        "url": "https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839",
    },
    {
        "kind": "otro",
        "title": "Constitución Española (texto consolidado, BOE-A-1978-31229)",
        "url": "https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229",
    },
    {
        "kind": "otro",
        "title": "Ley 39/2015, del Procedimiento Administrativo Común (texto consolidado)",
        "url": "https://www.boe.es/buscar/act.php?id=BOE-A-2015-10565",
    },
    {
        "kind": "otro",
        "title": "Real Decreto Legislativo 5/2015, texto refundido del EBEP (texto consolidado)",
        "url": "https://www.boe.es/buscar/act.php?id=BOE-A-2015-11719",
    },
    {
        "kind": "otro",
        "title": "Reglamento (UE) 2016/679, general de protección de datos (DOUE-L-2016-80807)",
        "url": "https://www.boe.es/buscar/doc.php?id=DOUE-L-2016-80807",
    },
    {
        "kind": "otro",
        "title": "Real Decreto 311/2022, Esquema Nacional de Seguridad (texto consolidado)",
        "url": "https://www.boe.es/buscar/act.php?id=BOE-A-2022-7191",
    },
    {
        "kind": "otro",
        "title": "Reglamento (UE) 2024/1689 de inteligencia artificial (DOUE-L-2024-81079)",
        "url": "https://www.boe.es/buscar/doc.php?id=DOUE-L-2024-81079",
    },
]

FREQ = ("alta", "media")


def q(
    topic: str,
    text: str,
    options: list[str],
    answer: str,
    explanation: str,
    notes: list[str],
    refs: tuple[str, ...] | list[str] = (),
    tags: tuple[str, ...] | list[str] = (),
    freq: str = "alta",
    caducable: bool = False,
    novedad: bool = False,
) -> dict:
    """Una pregunta: 4 opciones, letra correcta, explicación y una nota para CADA opción.

    La nota de la correcta empieza por «Correcta» y las otras tres explican por qué fallan.
    ``freq`` es la frecuencia histórica del concepto (``alta`` o ``media``), ``caducable`` marca
    las que dependen de fechas, plazos o artículos y ``novedad`` las de contenido nuevo en 2026.
    """
    return {
        "topic": topic,
        "text": text,
        "options": options,
        "answer": answer,
        "explanation": explanation,
        "notes": notes,
        "refs": refs,
        "tags": tags,
        "freq": freq,
        "caducable": caducable,
        "novedad": novedad,
    }
