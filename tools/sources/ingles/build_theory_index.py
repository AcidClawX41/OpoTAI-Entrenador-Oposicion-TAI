# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Genera ``data/extra/ingles-tecnico/index.json`` (teoría de Inglés técnico de IT, no oficial).

Uso (desde ``tools/``)::

    uv run python sources/ingles/build_theory_index.py          # escribe el índice
    uv run python sources/ingles/build_theory_index.py --check  # falla si la salida cambiaría

La teoría de inglés técnico **no pertenece al temario TAI** (``data/meta/temario.json``), así que no
va en ``data/teoria/index.json`` (cuyo esquema exige un tema ``I.1``…``IV.10``). Vive aparte, con
un índice propio parecido: un capítulo por fichero Markdown, con título, resumen, minutos de lectura
(misma fórmula que ``opotai.build_theory``: palabras / 170), puntos clave y fuentes.

Autor: Eric Valls Gramunt.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT_DIR = REPO / "data" / "extra" / "ingles-tecnico"
OUT = OUT_DIR / "index.json"
sys.path.insert(0, str(REPO / "tools"))

from opotai.build_theory import count_words, reading_minutes  # noqa: E402

UPDATED = "2026-12-21"

SOURCES_EXAMS = [
    {
        "title": "Aena · Programa de selección 2026, IIIJ05 Técnico/a de Informática TIC (inglés técnico)",
        "url": "https://empleo.aena.es/ocupaciones/Lists/Ocupaciones/Attachments/144/3.Programa_IIIJ05_TIC.pdf",
    },
    {"title": "Aena Empleo · convocatorias y plantillas", "url": "https://empleo.aena.es/"},
    {"title": "ENAIRE Empleo · convocatorias (niveles A y B de 06/11/2026)", "url": "https://empleo.enaire.es/empleo/"},
]
SOURCES_RFC = [
    {"title": "RFC 2119 · Key words for use in RFCs to Indicate Requirement Levels", "url": "https://www.rfc-editor.org/rfc/rfc2119"},
    {"title": "RFC 8174 · Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words", "url": "https://www.rfc-editor.org/rfc/rfc8174"},
    {"title": "RFC 9110 · HTTP Semantics (códigos de estado)", "url": "https://www.rfc-editor.org/rfc/rfc9110"},
]

CHAPTERS = [
    {
        "id": "vocabulario",
        "file": "01-vocabulario.md",
        "title": "Vocabulario técnico por áreas, siglas y acrónimos",
        "summary": "Términos de hardware, redes, sistemas, bases de datos, desarrollo, ciberseguridad, cloud e IA, servicio TI (ITIL) y del contexto aeroportuario, con traducción y ejemplos; siglas más frecuentes y errores típicos.",
        "key_points": [
            "Aprende cada término en su colocación: free disk space, raise a ticket, apply a patch.",
            "Sustantivo junto, verbo frasal separado: a backup / to back up; a login / to log in; a setup / to set up.",
            "driver es «controlador», library es «biblioteca», outage es «caída del servicio» y workaround, «solución provisional».",
            "update corrige dentro de la versión; upgrade pasa a una versión superior.",
            "Siglas que cambian de orden: UPS → SAI, DBMS → SGBD, SLA → ANS, OS → SO.",
        ],
        "sources": SOURCES_EXAMS,
    },
    {
        "id": "false-friends-phrasal-verbs",
        "file": "02-false-friends-y-phrasal-verbs.md",
        "title": "False friends y verbos frasales técnicos",
        "summary": "Falsos amigos que más se confunden en informática (actual, eventually, library, support, advise, sensible…) y verbos frasales del día a día técnico (log in, set up, back up, roll back, shut down, run out of, time out…).",
        "key_points": [
            "actual = real; actually = en realidad; current/currently = actual/actualmente.",
            "eventually = finalmente, no «eventualmente»; sensitive = sensible; sensible = sensato.",
            "support = admitir o dar soporte; advise = recomendar; prevent = impedir; enter = introducir.",
            "roll back = revertir; roll out = desplegar de forma progresiva; phase out = retirar poco a poco.",
            "Con un pronombre, el verbo frasal separable lo lleva en medio: back them up, no «back up them».",
        ],
        "sources": SOURCES_EXAMS,
    },
    {
        "id": "gramatica",
        "file": "03-gramatica-documentacion.md",
        "title": "Gramática para leer documentación técnica",
        "summary": "Voz pasiva, modales de especificación según la RFC 2119 (must, shall, should, may), condicionales en manuales (if, unless, in case), imperativos en procedimientos, comparativos y sustantivos en cadena.",
        "key_points": [
            "Pasiva = be + participio; en español, mejor pasiva refleja: logs are rotated daily → los registros se rotan a diario.",
            "MUST/SHALL = obligatorio; SHOULD = recomendado; MAY = opcional (RFC 2119, en mayúsculas).",
            "must not = prohibido; don't have to / need not = no hace falta.",
            "unless = a menos que (si no); in case = por si; otherwise = de lo contrario.",
            "version 2.4 or later = la 2.4 o posterior; fewer con contables y less con incontables.",
            "Los sustantivos en cadena se traducen de derecha a izquierda.",
        ],
        "sources": SOURCES_RFC,
    },
    {
        "id": "lectura-redaccion",
        "file": "04-lectura-y-redaccion.md",
        "title": "Mensajes de error, logs y RFC; correos e incidencias",
        "summary": "Cómo descomponer mensajes de error, códigos HTTP, líneas de log con su nivel de gravedad y la estructura de una RFC, y cómo redactar en inglés un ticket o un correo de soporte con las fórmulas habituales.",
        "key_points": [
            "Un error dice qué falló, por qué y qué hacer: unable to / failed to / invalid / missing / expired.",
            "401 = sin autenticar; 403 = autenticado sin permiso; 503 = servicio no disponible; 504 = la pasarela no recibió respuesta a tiempo.",
            "Niveles de log: DEBUG, INFO, WARN (aviso), ERROR (fallo), CRITICAL/FATAL.",
            "En una RFC: obsoletes = sustituye a; normative references = obligatorias.",
            "Ticket: asunto claro, qué pasa, desde cuándo, impacto, qué se ha probado y qué se pide.",
        ],
        "sources": SOURCES_RFC,
    },
    {
        "id": "estrategias",
        "file": "05-estrategias-examen.md",
        "title": "Las pruebas de Aena y ENAIRE y cómo afrontarlas",
        "summary": "Formato del inglés técnico de Aena (Técnico/a de Informática TIC: 20 preguntas de traducción, eliminatoria) y del inglés B2 de los titulados de Aena y ENAIRE, estrategia de respuesta con penalización, plan de cuatro semanas y errores típicos.",
        "key_points": [
            "Aena IIIJ05: 20 preguntas de 3 opciones sobre la traducción de un texto técnico; +0,5 / −0,2; mínimo 5 de 10, eliminatoria.",
            "Aena IIIJ05: test de nivel aparte, 60 preguntas, no eliminatorio (A2 1-2 … C2 10 puntos).",
            "Titulados de Aena y ENAIRE (IIIJ01, IIIJ02): requisito B2; no hay test de temario informático.",
            "Con 3 opciones y −0,2, contestar al azar tiene esperanza positiva; descartando una, mucho más.",
            "Descarta las opciones con false friends, negación cambiada, otro tiempo verbal u otro modal.",
        ],
        "sources": SOURCES_EXAMS,
    },
]


def build() -> dict:
    chapters = []
    for ch in CHAPTERS:
        path = OUT_DIR / ch["file"]
        if not path.is_file():
            raise SystemExit(f"falta {path.relative_to(REPO)}")
        words = count_words(path.read_text(encoding="utf-8"))
        chapters.append({**ch, "reading_minutes": reading_minutes(words), "words": words})
    return {
        "schema_version": 1,
        "id": "ingles-tecnico",
        "title": "Inglés técnico de IT (AENA/ENAIRE, no oficial)",
        "description": (
            "Teoría de elaboración propia de OpoTAI, **no oficial** y **fuera del temario TAI**, para la "
            "parte de inglés técnico de las plazas de informática de Aena (Técnico/a de Informática TIC, "
            "IIIJ05) y el inglés B2 de las de titulados de Aena y ENAIRE. Nivel B1-B2."
        ),
        "experimental": True,
        "updated": UPDATED,
        "practice_bank": "opotai-ingles-tecnico",
        "chapters": chapters,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="no escribe; falla si la salida cambiaría")
    args = ap.parse_args()
    text = json.dumps(build(), ensure_ascii=False, indent=2) + "\n"
    if args.check:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            print(f"{OUT.relative_to(REPO)} no está al día: ejecuta build_theory_index.py", file=sys.stderr)
            return 1
        print(f"{OUT.relative_to(REPO)} al día")
        return 0
    OUT.write_text(text, encoding="utf-8")
    print(f"escrito {OUT.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
