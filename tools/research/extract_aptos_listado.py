# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Notas de los aptos a partir de un listado de la CPS «superan el ejercicio único».

Uso (desde ``tools/``)::

    uv run python research/extract_aptos_listado.py <listado.pdf> --expected 904
    uv run python research/extract_aptos_listado.py <listado.pdf> --expected 904 --write li-2025

El listado (p. ej. ``1-TAI-L-DM-SUP_GEN_….pdf`` de TAI-L 2025) es alfabético, a dos columnas, con
NIF enmascarado, nombre y puntuación sobre 100. Se extrae con ``pdftotext -layout`` (poppler) y se
guardan **solo las notas**, ordenadas de mayor a menor, sin ningún dato personal. Comprueba que el
número de notas coincide con el «Nº Registros» del pie (``--expected``) y muestra el puesto de corte
de las plazas (``--plazas``). Con ``--write`` sustituye ``grades_of_aptos.values`` y ``count`` de esa
convocatoria en ``data/meta/convocatorias.json`` (el ``source`` se mantiene).
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONVOCATORIAS = ROOT / "data" / "meta" / "convocatorias.json"
# NIF enmascarado («***1234**» o «****1234*»), nombre y nota con coma decimal al final del bloque.
ENTRY_RE = re.compile(r"\*{3,4}\d{4}\*{1,2}\s+.+?\s(\d{2,3}),(\d{2})(?=\s|$)")


def grades_from_text(text: str) -> list[float]:
    cents = [
        int(m.group(1)) * 100 + int(m.group(2)) for line in text.splitlines() for m in ENTRY_RE.finditer(line)
    ]
    return [c / 100 for c in sorted(cents, reverse=True)]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf", type=Path)
    ap.add_argument("--expected", type=int, required=True, help="«Nº Registros» del listado")
    ap.add_argument("--plazas", type=int, default=844, help="plazas del turno (puesto de corte)")
    ap.add_argument("--write", metavar="CONV", help="id de la convocatoria que se actualiza")
    args = ap.parse_args(argv)

    text = subprocess.run(
        ["pdftotext", "-layout", str(args.pdf), "-"], check=True, capture_output=True, text=True
    ).stdout
    grades = grades_from_text(text)
    if len(grades) != args.expected:
        print(f"✗ {len(grades)} notas extraídas; el listado declara {args.expected}", file=sys.stderr)
        return 1
    median = statistics.median(grades)
    print(f"✓ {len(grades)} notas: máx. {grades[0]:.2f}, mín. {grades[-1]:.2f}, mediana {median:.3f}")
    if 0 < args.plazas <= len(grades):
        last = grades[args.plazas - 1]
        tied_from = sum(g > last for g in grades) + 1
        tied_to = sum(g >= last for g in grades)
        nxt = grades[args.plazas] if args.plazas < len(grades) else None
        print(
            f"  puesto {args.plazas}: {last:.2f} (empatan los puestos {tied_from}–{tied_to}; siguiente {nxt})"
        )
    if args.write:
        data = json.loads(CONVOCATORIAS.read_text(encoding="utf-8"))
        conv = next((c for c in data["convocatorias"] if c["id"] == args.write), None)
        if conv is None or not conv.get("grades_of_aptos"):
            print(
                f"✗ {args.write}: no existe o no tiene grades_of_aptos (añade antes su source)",
                file=sys.stderr,
            )
            return 1
        conv["grades_of_aptos"]["values"] = grades
        conv["grades_of_aptos"]["count"] = len(grades)
        CONVOCATORIAS.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"  escrito en {CONVOCATORIAS.relative_to(ROOT)} ({args.write})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
