// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
/** Simulacro 2027 en el motor del navegador con los datos reales (paridad con el núcleo). */
import { readdirSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import { beforeEach, describe, expect, it } from "vitest";
import { MockEngine } from "./engine";
import { clearDb, resetMemory } from "./store";
import type { BankFile } from "./bankTypes";
import { toConvocatoria, toTemario, type DevData, type DevTopicChange } from "./devData";
import { plan2027 } from "./simulacro2027";
import type { AnswerState, ScoringScheme } from "../types";

const DATA = resolve(__dirname, "../../../../data");
const json = <T>(path: string): T => JSON.parse(readFileSync(resolve(DATA, path), "utf8")) as T;
const banksIn = (dir: string) =>
  readdirSync(resolve(DATA, "banks", dir))
    .filter((f) => f.endsWith(".json"))
    .sort()
    .map((f) => json<BankFile>(`banks/${dir}/${f}`));

function dev(): DevData {
  const scoring = json<{ schemes: ScoringScheme[]; default_scheme: string }>("meta/scoring.json");
  const temario = json<{ previous?: { changes?: DevTopicChange[] } }>("meta/temario.json");
  const convs = json<{ convocatorias: ({ id: string; cutoff: DevData["cutoffs"][string] | null } & Record<string, unknown>)[] }>("meta/convocatorias.json");
  return {
    banks: [...banksIn("oficiales"), ...banksIn("practica")],
    temario: toTemario(temario),
    temario_changes: temario.previous?.changes ?? [],
    general_plazas: { "li-2026": 920, "li-2025": 844 },
    cutoffs: Object.fromEntries(convs.convocatorias.filter((c) => c.cutoff).map((c) => [c.id, c.cutoff!])),
    schemes: scoring.schemes,
    default_scheme: scoring.default_scheme,
    convocatorias: convs.convocatorias.map(toConvocatoria),
    target_convocatoria: "li-2026",
    updated: null,
    grades: {},
    destinations: {},
    assignments: {},
    tiers: [],
    // Con alguna localidad, la predicción usa las convocatorias reales (y no las de ejemplo).
    localities: [{ name: "Madrid", province: "Madrid", population: 3_300_000, is_provincial_capital: true, tier: "gran_ciudad", share_of_plazas: null }],
    theory: [],
    priorities: [],
    license: null,
  };
}

describe("Simulacro 2027 en el motor del navegador", () => {
  beforeEach(() => {
    clearDb();
    resetMemory();
  });

  it("sigue el plan del núcleo: I 19, II 17, III 23, IV 21 y 10 de temas nuevos o ampliados", () => {
    const d = dev();
    const plan = plan2027(d.banks, d.temario!, d.temario_changes, 80, { I: 0.25, II: 0.15, III: 0.27, IV: 0.33 });
    expect(plan.reference_banks).toEqual(["tai-li-2025", "tai-li-2024", "tai-li-2023"]);
    expect(plan.block_quotas).toEqual([
      ["I", 19],
      ["II", 17],
      ["III", 23],
      ["IV", 21],
    ]);
    expect(plan.new_topic_quotas).toEqual([
      ["II.6", 3],
      ["I.7", 2],
      ["I.8", 2],
      ["II.2", 1],
      ["III.9", 1],
      ["IV.3", 1],
    ]);
    expect(plan.probable).toBe(4);
  });

  it("80 preguntas, supuestos II + III y II + IV y corrección con tai-li-2026", () => {
    const e = MockEngine.create(dev());
    const p = e.createProfile("Ana", "#7c3aed", null);
    const paper = e.startExam(p.id, { type: "simulacro_2027", feedback: "end", timed: true, seed: 7 });
    expect(paper.title).toBe("Simulacro 2027 · experimental (no oficial)");
    expect(paper.scheme.id).toBe("tai-li-2026");
    const p1 = paper.sections[0]!;
    expect(p1.questions).toHaveLength(80);
    const exp = p1.questions.filter((q) => q.experimental);
    expect(exp.length).toBeGreaterThanOrEqual(10);
    expect(exp.length).toBeLessThanOrEqual(14);
    expect(p1.questions.filter((q) => !q.experimental).every((q) => q.source_label.startsWith("Oficial TAI-"))).toBe(true);
    const cases = paper.sections.filter((s) => s.kind === "case");
    expect(cases.map((c) => c.blocks)).toEqual([
      ["II", "III"],
      ["II", "IV"],
    ]);
    expect(cases.every((c) => c.experimental && c.questions.length === 20)).toBe(true);

    const answers: AnswerState[] = paper.sections.flatMap((s) =>
      s.questions.map((q) => ({ question_id: q.id, choice: e.registry.get(q.id)!.question.answer, flagged: false })),
    );
    const result = e.submitExam({ attempt_id: paper.attempt_id, answers, chosen_case: cases[0]!.id, elapsed_seconds: 60 });
    expect(result.grade.scheme_id).toBe("tai-li-2026");
    expect(result.grade.units.map((u) => u.cutoff_source)).toEqual(["estimated", "estimated"]);
    expect(result.grade.units[0]!.cutoff_direct).toBeCloseTo(24, 2);
    expect(result.grade.units[1]!.cutoff_direct).toBeCloseTo(9.67, 2);
    expect(result.review.filter((r) => r.experimental && r.status !== "not_counted")).toHaveLength(exp.length + 20);
  });

  it("los numerados y el Freestyle solo usan preguntas oficiales", () => {
    const e = MockEngine.create(dev());
    const p = e.createProfile("Ana", "#7c3aed", null);
    for (const spec of [
      { type: "numbered" as const, number: 1, feedback: "end" as const },
      { type: "numbered" as const, number: 2, feedback: "end" as const },
      { type: "simulacro" as const, scheme_id: "tai-li-2025", part1_questions: null, include_case: true, duration_minutes: null, prefer_unseen: false, seed: 3, feedback: "end" as const, freestyle: true },
    ]) {
      const paper = e.startExam(p.id, spec);
      expect(paper.sections.every((s) => !s.experimental && s.questions.every((q) => !q.experimental))).toBe(true);
    }
  });
});

describe("calculadora 2026 en el motor del navegador", () => {
  beforeEach(() => {
    clearDb();
    resetMemory();
  });

  it("dice «Con tu nota: plaza …» frente a 920 plazas con la referencia de 2025", () => {
    const e = MockEngine.create(dev());
    const input = (c1: number, w1: number, c2: number, w2: number) => ({
      scheme_id: "tai-li-2026",
      parts: [
        { part: 1, correct: c1, wrong: w1, blank: 80 - c1 - w1 },
        { part: 2, correct: c2, wrong: w2, blank: 20 - c2 - w2 },
      ],
      cutoff_override_ratio: null,
    });
    const high = e.calculateGrade(null, input(62, 10, 17, 2));
    expect(high.grade.units.map((u) => u.cutoff_source)).toEqual(["estimated", "estimated"]);
    const o = high.prediction.outlook!;
    expect(high.prediction.plazas).toBe(920);
    expect(o.headline).toMatch(/^Con tu nota: plaza (probable|dudosa|improbable)$/);
    expect(o.level).toBe("probable");
    expect(o.rank_text).toContain("920 plazas de acceso general");
    expect(o.reference_last_rank).toBe(844);
    expect(o.reference_last_grade).toBe(52.38);
    const low = e.calculateGrade(null, input(40, 20, 8, 8));
    expect(low.prediction.outlook!.level).toBe("improbable");
  });
});
