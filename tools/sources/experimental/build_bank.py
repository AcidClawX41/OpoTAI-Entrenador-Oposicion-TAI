# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Genera el banco experimental 2027 (no oficial) a partir de las fuentes de ``banco/``.

Uso (desde ``tools/``)::

    uv run python sources/experimental/build_bank.py          # escribe el banco
    uv run python sources/experimental/build_bank.py --check  # falla si la salida cambiaría

Las preguntas se escriben en ``banco/p1_*.py`` (1.ª parte) y ``banco/s<n>_*.py`` (supuestos),
cada una con la función :func:`banco.comun.q`. Este script numera, asigna los ids del contrato de
datos (``<banco>-<sección>-<NNN>`` y ``…-r<n>`` en la reserva), comprueba lo básico (4 opciones,
una respuesta, nota en cada distractor y ninguna en la correcta) y escribe
``data/banks/practica/opotai-experimental-2027.json``.

Si el temario vigente (``data/meta/temario.json``) aún no tiene el tema II.6 (IA y BI, nuevo en
la convocatoria BOE-A-2026-24839), esas preguntas se clasifican provisionalmente en el II.5 y
llevan la etiqueta ``tema-II.6`` para reclasificarlas cuando exista.

Autor: Eric Valls Gramunt.
"""

from __future__ import annotations

import argparse
import importlib
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
DATA = REPO / "data"
OUT = DATA / "banks" / "practica" / "opotai-experimental-2027.json"
BANK_ID = "opotai-experimental-2027"
sys.path.insert(0, str(HERE))

from banco import comun  # noqa: E402

P1_MODULES = ["p1_ia_bi", "p1_ria", "p1_ens", "p1_videoconferencia", "p1_metodologias", "p1_cloud", "p1_repaso"]
CASE_MODULES = ["s1_bi_agil", "s2_asistente_rag", "s3_nube_videoconferencia", "s4_infra_ia"]
FALLBACK = {"II.6": "II.5"}


def _topics() -> set[str]:
    temario = json.loads((DATA / "meta" / "temario.json").read_text(encoding="utf-8"))
    return {t["id"] for b in temario["blocks"] for t in b["topics"]}


def _question(raw: dict, qid: str, number: int, topics: set[str]) -> dict:
    where = f"{qid} ({raw['text'][:50]}…)"
    if len(raw["options"]) != 4 or len(set(raw["options"])) != 4:
        raise SystemExit(f"{where}: deben ser 4 opciones distintas")
    letter = raw["answer"]
    idx = "ABCD".index(letter)
    notes = raw["notes"]
    if len(notes) != 4 or notes[idx] is not None or any(not n for i, n in enumerate(notes) if i != idx):
        raise SystemExit(f"{where}: option_notes debe explicar los 3 distractores y dejar null la correcta")
    topic = raw["topic"]
    tags = list(raw["tags"])
    if topic not in topics:
        if topic in FALLBACK and FALLBACK[topic] in topics:
            tags.append(f"tema-{topic}")
            topic = FALLBACK[topic]
        else:
            raise SystemExit(f"{where}: el tema {topic} no existe en meta/temario.json")
    return {
        "id": qid,
        "number": number,
        "text": raw["text"],
        "options": list(raw["options"]),
        "answer": letter,
        "annulled": False,
        "topic": topic,
        "explanation": raw["explanation"],
        "option_notes": list(notes),
        "references": list(raw["refs"]),
        "tags": ["experimental", *tags],
        "media": list(raw.get("media", [])),
        "outdated": False,
        "outdated_note": None,
        "needs_review": False,
    }


def _section(sid: str, base: dict, questions: list[dict], reserve: list[dict], topics: set[str]) -> dict:
    sec = dict(base)
    sec["id"] = sid
    sec["questions"] = [
        _question(r, f"{BANK_ID}-{sid}-{i:03d}", i, topics) for i, r in enumerate(questions, start=1)
    ]
    sec["reserve"] = [_question(r, f"{BANK_ID}-{sid}-r{i}", i, topics) for i, r in enumerate(reserve, start=1)]
    return sec


def build() -> dict:
    topics = _topics()
    p1: list[dict] = []
    p1_reserve: list[dict] = []
    for name in P1_MODULES:
        try:
            mod = importlib.import_module(f"banco.{name}")
        except ModuleNotFoundError:
            continue
        p1 += mod.QUESTIONS
        p1_reserve += getattr(mod, "RESERVE", [])
    sections = [
        _section(
            "p1",
            {
                "part": 1,
                "kind": "theory",
                "title": "Primera parte · Cuestionario (experimental, no oficial)",
                "block": None,
                "statement": None,
                "media": [],
            },
            p1,
            p1_reserve,
            topics,
        )
    ]
    for n, name in enumerate(CASE_MODULES, start=1):
        try:
            mod = importlib.import_module(f"banco.{name}")
        except ModuleNotFoundError:
            continue
        case = mod.CASE
        sections.append(
            _section(
                f"p2-s{n}",
                {
                    "part": 2,
                    "kind": "case",
                    "title": case["title"],
                    "block": case["block"],
                    "blocks": ["II", case["block"]],
                    "statement": case["statement"],
                    "media": list(case.get("media", [])),
                },
                case["questions"],
                case["reserve"],
                topics,
            )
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
        "duration_minutes": 120,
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
    dist = Counter(q["answer"] for s in bank["sections"] for q in s["questions"] + s["reserve"])
    per_topic = Counter(q["topic"] for s in bank["sections"] for q in s["questions"] + s["reserve"])
    counts = ", ".join(f"{s['id']}: {len(s['questions'])}+{len(s['reserve'])}" for s in bank["sections"])
    print(f"{BANK_ID}: {counts}")
    print("respuestas:", dict(sorted(dist.items())))
    print("temas:", dict(sorted(per_topic.items())))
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
