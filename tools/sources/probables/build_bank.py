# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Genera el banco «Preguntas probables 2027» (no oficial) a partir de las fuentes de ``banco/``.

Uso (desde ``tools/``)::

    uv run python sources/probables/build_bank.py          # escribe el banco
    uv run python sources/probables/build_bank.py --check  # falla si la salida cambiaría

Las preguntas se escriben en ``banco/b<n>_*.py`` (una lista ``QUESTIONS`` por bloque y, si hay,
``RESERVE``) con :func:`banco.comun.q`. Este script las ordena por tema, numera, asigna los ids del
contrato de datos (``opotai-probables-2027-p1-NNN`` y ``…-r<n>``) y comprueba:

* 4 opciones distintas, una letra válida y una nota para **cada** opción (la de la correcta
  empieza por «Correcta»);
* que el tema existe en ``data/meta/temario.json`` y la frecuencia es ``alta`` o ``media``;
* que ningún enunciado se parece demasiado a uno oficial (``data/banks/oficiales``) ni a uno del
  banco experimental 2027 (los enunciados del INAP no se reutilizan y los dos bancos de OpoTAI no
  se solapan);
* el reparto de letras (ninguna por debajo del 20 % ni por encima del 30 %).

Autor: Eric Valls Gramunt.
"""

from __future__ import annotations

import argparse
import difflib
import importlib
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
DATA = REPO / "data"
OUT = DATA / "banks" / "practica" / "opotai-probables-2027.json"
EXPERIMENTAL = DATA / "banks" / "practica" / "opotai-experimental-2027.json"
BANK_ID = "opotai-probables-2027"
MODULES = ["b1_organizacion", "b2_tecnologia", "b3_desarrollo", "b4_sistemas"]
SIMILARITY_MAX = 0.72
sys.path.insert(0, str(HERE))

from banco import comun  # noqa: E402

BLOCKS = ("I", "II", "III", "IV")


def _topic_key(t: str) -> tuple[int, int]:
    b, n = t.split(".")
    return BLOCKS.index(b), int(n)


def _topics() -> set[str]:
    temario = json.loads((DATA / "meta" / "temario.json").read_text(encoding="utf-8"))
    return {t["id"] for b in temario["blocks"] for t in b["topics"]}


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return " ".join(re.findall(r"[a-z0-9]+", s))


def _foreign_stems() -> list[tuple[str, str]]:
    out = []
    paths = sorted((DATA / "banks" / "oficiales").glob("*.json")) + [EXPERIMENTAL]
    for p in paths:
        if not p.exists():
            continue
        bank = json.loads(p.read_text(encoding="utf-8"))
        for s in bank["sections"]:
            for q in s["questions"] + (s.get("reserve") or []):
                out.append((q["id"], _norm(q["text"])))
    return out


def _check_similarity(questions: list[dict]) -> None:
    foreign = _foreign_stems()
    for q in questions:
        mine = _norm(q["text"])
        sm = difflib.SequenceMatcher(None, "", mine, autojunk=False)  # b = mi enunciado
        for fid, other in foreign:
            sm.set_seq1(other)
            if sm.real_quick_ratio() < SIMILARITY_MAX or sm.quick_ratio() < SIMILARITY_MAX:
                continue
            r = sm.ratio()
            if r >= SIMILARITY_MAX:
                raise SystemExit(f"{q['id']}: enunciado demasiado parecido a {fid} ({r:.2f})")


def _question(raw: dict, qid: str, number: int, topics: set[str]) -> dict:
    where = f"{qid} ({raw['text'][:50]}…)"
    if len(raw["options"]) != 4 or len(set(raw["options"])) != 4:
        raise SystemExit(f"{where}: deben ser 4 opciones distintas")
    letter = raw["answer"]
    if letter not in "ABCD" or len(letter) != 1:
        raise SystemExit(f"{where}: respuesta {letter!r} no válida")
    idx = "ABCD".index(letter)
    notes = raw["notes"]
    if len(notes) != 4 or any(not n or not n.strip() for n in notes):
        raise SystemExit(f"{where}: option_notes debe explicar las 4 opciones")
    if not notes[idx].startswith("Correcta"):
        raise SystemExit(f"{where}: la nota de la opción correcta debe empezar por «Correcta»")
    if any(n.startswith("Correcta") for i, n in enumerate(notes) if i != idx):
        raise SystemExit(f"{where}: una nota de distractor empieza por «Correcta»")
    if raw["topic"] not in topics:
        raise SystemExit(f"{where}: el tema {raw['topic']} no existe en meta/temario.json")
    if raw["freq"] not in comun.FREQ:
        raise SystemExit(f"{where}: frecuencia {raw['freq']!r} no válida")
    if not raw["explanation"].strip():
        raise SystemExit(f"{where}: falta la explicación")
    tags = ["probable-2027", "experimental", f"frecuencia-{raw['freq']}", *raw["tags"]]
    if raw["caducable"]:
        tags.append("caducable")
    if raw["novedad"]:
        tags.append("novedad-2026")
    if len(set(tags)) != len(tags):
        raise SystemExit(f"{where}: etiquetas repetidas {tags}")
    return {
        "id": qid,
        "number": number,
        "text": raw["text"],
        "options": list(raw["options"]),
        "answer": letter,
        "annulled": False,
        "topic": raw["topic"],
        "explanation": raw["explanation"],
        "option_notes": list(notes),
        "references": list(raw["refs"]),
        "tags": tags,
        "media": [],
        "outdated": False,
        "outdated_note": None,
        "needs_review": False,
    }


def build() -> dict:
    topics = _topics()
    main: list[dict] = []
    reserve: list[dict] = []
    for name in MODULES:
        try:
            mod = importlib.import_module(f"banco.{name}")
        except ModuleNotFoundError:
            continue
        main += mod.QUESTIONS
        reserve += getattr(mod, "RESERVE", [])
    # Orden estable por tema (el orden de escritura dentro de cada tema se conserva).
    main = sorted(main, key=lambda r: _topic_key(r["topic"]))
    reserve = sorted(reserve, key=lambda r: _topic_key(r["topic"]))
    questions = [_question(r, f"{BANK_ID}-p1-{i:03d}", i, topics) for i, r in enumerate(main, start=1)]
    res = [_question(r, f"{BANK_ID}-p1-r{i}", i, topics) for i, r in enumerate(reserve, start=1)]
    _check_similarity(questions + res)
    dist = Counter(q["answer"] for q in questions + res)
    total = sum(dist.values())
    for letter in "ABCD":
        share = dist.get(letter, 0) / total if total else 0
        if total >= 40 and not 0.20 <= share <= 0.30:
            raise SystemExit(f"reparto de letras desequilibrado: {dict(sorted(dist.items()))}")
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
        "sections": [
            {
                "part": 1,
                "kind": "theory",
                "title": "Cuestionario · Preguntas probables 2027 (no oficial)",
                "block": None,
                "statement": None,
                "media": [],
                "id": "p1",
                "questions": questions,
                "reserve": res,
            }
        ],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="no escribe; falla si la salida cambiaría")
    args = ap.parse_args()
    bank = build()
    text = json.dumps(bank, ensure_ascii=False, indent=2) + "\n"
    qs = [q for s in bank["sections"] for q in s["questions"] + s["reserve"]]
    dist = Counter(q["answer"] for q in qs)
    per_topic = Counter(q["topic"] for q in qs)
    per_block = Counter(q["topic"].split(".")[0] for q in qs)
    freq = Counter(t for q in qs for t in q["tags"] if t.startswith("frecuencia-"))
    sec = bank["sections"][0]
    print(f"{BANK_ID}: p1 {len(sec['questions'])}+{len(sec['reserve'])}")
    print("respuestas:", dict(sorted(dist.items())))
    print("bloques:", dict(sorted(per_block.items(), key=lambda kv: BLOCKS.index(kv[0]))))
    print("temas:", dict(sorted(per_topic.items(), key=lambda kv: _topic_key(kv[0]))))
    print("frecuencia:", dict(freq), "· novedad-2026:", sum("novedad-2026" in q["tags"] for q in qs))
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
