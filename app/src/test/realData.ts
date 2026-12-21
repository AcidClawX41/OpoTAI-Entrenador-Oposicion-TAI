// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
/** Datos reales de `data/` para los tests del motor del navegador (solo tests, Node). */
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import type { BankFile } from "@/api/mock/bankTypes";
import { toDevExtra, toTemario, type DevData } from "@/api/mock/devData";
import type { ScoringScheme } from "@/api/types";

const DATA = resolve(__dirname, "../../../data");
const EXTRA = resolve(DATA, "extra/ingles-tecnico");
const json = <T>(path: string): T => JSON.parse(readFileSync(resolve(DATA, path), "utf8")) as T;
const banksIn = (dir: string) =>
  readdirSync(resolve(DATA, "banks", dir))
    .filter((f) => f.endsWith(".json"))
    .sort()
    .map((f) => json<BankFile>(`banks/${dir}/${f}`));

export function dev(): DevData {
  const scoring = json<{ schemes: ScoringScheme[]; default_scheme: string }>("meta/scoring.json");
  const index = json<{ chapters: { file: string }[] } & Record<string, unknown>>("extra/ingles-tecnico/index.json");
  const contents = Object.fromEntries(index.chapters.map((c) => [c.file, readFileSync(resolve(EXTRA, c.file), "utf8")]));
  const extra = toDevExtra({ index, contents });
  return {
    banks: [...banksIn("oficiales"), ...banksIn("practica")],
    temario: toTemario(json("meta/temario.json")),
    temario_changes: json<{ previous?: { changes?: DevData["temario_changes"] } }>("meta/temario.json").previous?.changes ?? [],
    general_plazas: {},
    cutoffs: {},
    schemes: scoring.schemes,
    default_scheme: scoring.default_scheme,
    convocatorias: [],
    target_convocatoria: null,
    updated: null,
    grades: {},
    destinations: {},
    assignments: {},
    tiers: [],
    localities: [],
    theory: [],
    extras: extra ? [extra] : [],
    priorities: [],
    license: null,
  };
}

/** Banco de práctica del módulo de inglés técnico. */
export const ENGLISH_BANK = "opotai-ingles-tecnico";
/** Hay teoría y banco de inglés técnico en `data/` (los tests que los usan se saltan si no). */
export const HAS_ENGLISH = existsSync(resolve(EXTRA, "index.json")) && existsSync(resolve(DATA, "banks/practica", `${ENGLISH_BANK}.json`));
