# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Genera el banco «OpoTAI · Inglés técnico de IT (AENA/ENAIRE, no oficial)».

Uso (desde ``tools/``)::

    uv run python sources/ingles/build_bank.py          # escribe el banco
    uv run python sources/ingles/build_bank.py --check  # falla si la salida cambiaría

Las preguntas se escriben en ``banco/p1_*.py`` (1.ª parte: vocabulario, siglas, *false friends*,
verbos frasales y gramática) y ``banco/s<n>_*.py`` (textos de comprensión lectora, como supuestos),
con :func:`banco.comun.q`. Este script:

- coloca la opción correcta en la letra que le toca según una secuencia de grupos de cuatro letras
  barajadas con semilla fija (reparto A/B/C/D equilibrado y estable al añadir preguntas al final);
- asigna los ids del contrato de datos (``<banco>-<sección>-<NNN>``);
- comprueba 4 opciones distintas, explicación y nota en **todas** las opciones;
- deja ``topic`` a ``null`` (el inglés técnico no es un tema del temario TAI) y marca el banco como
  ``experimental`` (no oficial);
- escribe ``data/banks/practica/opotai-ingles-tecnico.json``.

Autor: Eric Valls Gramunt.
"""

from __future__ import annotations

import argparse
import importlib
import json
import random
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT = REPO / "data" / "banks" / "practica" / "opotai-ingles-tecnico.json"
BANK_ID = "opotai-ingles-tecnico"
SEED = "opotai-ingles-tecnico-2026"
sys.path.insert(0, str(HERE))

from banco import comun  # noqa: E402

P1_MODULES = ["p1_vocabulario", "p1_siglas", "p1_false_friends", "p1_phrasal", "p1_gramatica"]
CASE_MODULES = ["s1_manual", "s2_aviso_seguridad", "s3_ticket", "s4_notas_version", "s5_politica"]


def _letters():
    """Secuencia infinita y reproducible de letras: grupos de «ABCD» barajados."""
    rng = random.Random(SEED)
    while True:
        group = list("ABCD")
        rng.shuffle(group)
        yield from group


def _question(raw: dict, qid: str, number: int, letter: str) -> dict:
    where = f"{qid} ({raw['text'][:50]}…)"
    ok_text, ok_note = raw["ok"]
    wrong = raw["wrong"]
    if len(wrong) != 3:
        raise SystemExit(f"{where}: deben ser 3 distractores")
    idx = "ABCD".index(letter)
    options = [w[0] for w in wrong]
    notes = [w[1] for w in wrong]
    options.insert(idx, ok_text)
    notes.insert(idx, ok_note)
    if len({o.strip() for o in options}) != 4 or any(not o.strip() for o in options):
        raise SystemExit(f"{where}: deben ser 4 opciones distintas y no vacías")
    if any(not n or not n.strip() for n in notes):
        raise SystemExit(f"{where}: falta la nota de alguna opción")
    if not ok_note.startswith("Correcta"):
        raise SystemExit(f"{where}: la nota de la correcta debe empezar por «Correcta»")
    if not raw["explanation"].strip():
        raise SystemExit(f"{where}: falta la explicación")
    return {
        "id": qid,
        "number": number,
        "text": raw["text"],
        "options": options,
        "answer": letter,
        "annulled": False,
        "topic": None,
        "explanation": raw["explanation"],
        "option_notes": notes,
        "references": list(raw["refs"]),
        "tags": ["ingles-tecnico", "experimental", raw["area"], *raw["tags"]],
        "media": [],
        "outdated": False,
        "outdated_note": None,
        "needs_review": False,
    }


def build() -> dict:
    letters = _letters()
    p1: list[dict] = []
    for name in P1_MODULES:
        try:
            mod = importlib.import_module(f"banco.{name}")
        except ModuleNotFoundError:
            continue
        p1 += mod.QUESTIONS
    sections = [
        {
            "id": "p1",
            "part": 1,
            "kind": "theory",
            "title": "Primera parte · Vocabulario, siglas, false friends, verbos frasales y gramática (no oficial)",
            "block": None,
            "statement": None,
            "media": [],
            "questions": [
                _question(r, f"{BANK_ID}-p1-{i:03d}", i, next(letters)) for i, r in enumerate(p1, start=1)
            ],
            "reserve": [],
        }
    ]
    n = 0
    for name in CASE_MODULES:
        try:
            mod = importlib.import_module(f"banco.{name}")
        except ModuleNotFoundError:
            continue
        n += 1
        case = mod.CASE
        sid = f"p2-s{n}"
        sections.append(
            {
                "id": sid,
                "part": 2,
                "kind": "case",
                "title": case["title"],
                "block": None,
                "statement": case["statement"],
                "media": [],
                "questions": [
                    _question(r, f"{BANK_ID}-{sid}-{i:03d}", i, next(letters))
                    for i, r in enumerate(case["questions"], start=1)
                ],
                "reserve": [],
            }
        )
    return {
        "schema_version": 1,
        "id": BANK_ID,
        "kind": "practice",
        "experimental": True,
        "title": comun.TITLE,
        "description": comun.DESCRIPTION,
        "access": None,
        "year": None,
        "convocatoria": None,
        "exam_date": None,
        "model": None,
        "duration_minutes": None,
        "scoring_scheme": None,
        "source": {
            "publisher": "OpoTAI · elaboración propia (Eric Valls Gramunt)",
            "documents": comun.DOCUMENTS,
            "answer_key": "propia",
            "retrieved": comun.REVIEWED,
            "notes": comun.SOURCE_NOTES,
        },
        "sections": sections,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="no escribe; falla si la salida cambiaría")
    args = ap.parse_args()
    bank = build()
    text = json.dumps(bank, ensure_ascii=False, indent=2) + "\n"
    allq = [q for s in bank["sections"] for q in s["questions"]]
    dist = Counter(q["answer"] for q in allq)
    areas = Counter(q["tags"][2] for q in allq)
    counts = ", ".join(f"{s['id']}: {len(s['questions'])}" for s in bank["sections"])
    print(f"{BANK_ID}: {len(allq)} preguntas ({counts})")
    print("respuestas:", dict(sorted(dist.items())))
    print("áreas:", dict(sorted(areas.items())))
    if args.check:
        current = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if current != text:
            print(f"{OUT.relative_to(REPO)} no está al día: ejecuta build_bank.py", file=sys.stderr)
            return 1
        return 0
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    print(f"escrito {OUT.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
