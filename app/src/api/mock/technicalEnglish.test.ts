// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
/**
 * Módulo «Inglés técnico (AENA/ENAIRE)» en el motor del navegador con los datos reales (paridad
 * con el núcleo): teoría extra y aislamiento del banco respecto del temario TAI.
 */
import { beforeEach, describe, expect, it } from "vitest";
import { MockEngine } from "./engine";
import { clearDb, resetMemory } from "./store";
import type { AnswerState, ExamPaper, ExamSpec } from "../types";
import { dev, HAS_ENGLISH } from "@/test/realData";

const BANK = "opotai-ingles-tecnico";
const english = (paper: ExamPaper) => paper.sections.flatMap((s) => s.questions).filter((q) => q.id.startsWith(BANK)).length;
const practice = (bank_ids: string[], source: "all" | "failed" = "all", seed = 1): ExamSpec => ({
  type: "practice",
  blocks: [],
  topics: [],
  bank_ids,
  include_cases: true,
  source,
  count: 200,
  feedback: "end",
  duration_minutes: null,
  seed,
});

describe.runIf(HAS_ENGLISH)("Inglés técnico en el motor del navegador", () => {
  beforeEach(() => {
    clearDb();
    resetMemory();
  });

  it("sirve el índice y los capítulos con el banco de práctica asociado", () => {
    const e = MockEngine.create(dev());
    const index = e.getExtraIndex("ingles-tecnico");
    expect(index.experimental).toBe(true);
    expect(index.chapters).toHaveLength(5);
    expect(index.practice_bank).toBe(BANK);
    expect(index.question_count).toBe(100);
    const first = e.getExtraChapter("ingles-tecnico", index.chapters[0]!.id);
    expect(first.number).toBe(1);
    expect(first.previous).toBeNull();
    expect(first.next).toBe(index.chapters[1]!.id);
    expect(first.content.length).toBeGreaterThan(1000);
    expect(() => e.getExtraChapter("ingles-tecnico", "no-existe")).toThrow();
    expect(() => e.getExtraIndex("frances")).toThrow();
    // Solo el banco de inglés va marcado.
    const flagged = e.getCatalog().banks.filter((b) => b.technical_english).map((b) => b.id);
    expect(flagged).toEqual([BANK]);
  });

  it("sin datos de desarrollo enseña el módulo de ejemplo, sin banco", () => {
    const e = MockEngine.create(null);
    const index = e.getExtraIndex("ingles-tecnico");
    expect(index.chapters.length).toBeGreaterThan(0);
    expect(index.practice_bank).toBeNull();
  });

  it("no entra en la práctica general, Freestyle ni simulacros", () => {
    const e = MockEngine.create(dev());
    const p = e.createProfile("Ana", "#7c3aed", null);
    const experimentalBanks = e.getCatalog().banks.filter((b) => b.kind === "practice" && !b.technical_english).map((b) => b.id);
    for (const seed of [1, 2, 3]) {
      expect(english(e.startExam(p.id, practice([], "all", seed)))).toBe(0);
      expect(english(e.startExam(p.id, practice(experimentalBanks, "all", seed)))).toBe(0);
    }
    const specs: ExamSpec[] = [
      { type: "simulacro_2027", feedback: "end", timed: false, seed: 7 },
      { type: "simulacro", scheme_id: null, part1_questions: null, include_case: true, duration_minutes: null, prefer_unseen: false, seed: 3, feedback: "end", freestyle: true },
      { type: "numbered", number: 1, feedback: "end" },
    ];
    for (const spec of specs) expect(english(e.startExam(p.id, spec))).toBe(0);
    // Con su banco expresamente: las 100 y solo de inglés.
    const own = e.startExam(p.id, practice([BANK]));
    expect(own.title).toBe("Inglés técnico");
    expect(own.technical_english).toBe(true);
    expect(e.startExam(p.id, practice([])).technical_english).toBe(false);
    expect(e.startExam(p.id, specs[0]!).technical_english).toBe(false);
    expect(english(own)).toBe(100);
    expect(own.sections.flatMap((s) => s.questions)).toHaveLength(100);
  });

  it("tiene estadística propia, sin grupo «sin clasificar» ni repaso general", () => {
    const e = MockEngine.create(dev());
    const p = e.createProfile("Ana", "#7c3aed", null);
    const paper = e.startExam(p.id, practice([BANK]));
    const wrong = (id: string) => {
      const answer = e.registry.get(id)!.question.answer;
      return answer === "A" ? "B" : "A";
    };
    const answers: AnswerState[] = paper.sections.flatMap((s) => s.questions.map((q) => ({ question_id: q.id, choice: wrong(q.id), flagged: false })));
    const result = e.submitExam({ attempt_id: paper.attempt_id, answers, chosen_case: null, elapsed_seconds: 60 });
    expect(result.technical_english).toBe(true);
    expect(e.getAttemptResult(paper.attempt_id).technical_english).toBe(true);
    expect(result.by_block).toEqual([]);
    expect(result.by_topic).toEqual([]);

    const stats = e.getStats(p.id);
    expect(stats.technical_english).toMatchObject({ key: "ingles-tecnico", label: "Inglés técnico", total: 100, wrong: 100 });
    expect(stats.experimental).toBeNull();
    expect(stats.correct + stats.wrong + stats.blank).toBe(0);
    expect(stats.by_block.some((b) => b.block === null || b.key === "sin_clasificar")).toBe(false);
    expect(stats.by_topic.every((t) => t.topic !== null)).toBe(true);
    expect(stats.review_due).toBe(0);
    const review = e.getReviewSummary(p.id);
    expect(review.due + review.learning + review.total_failed).toBe(0);
    expect(review.by_block).toEqual([]);
    expect(() => e.startExam(p.id, { type: "review", count: 20, feedback: "end" })).toThrow();
    // Desde el módulo sí se repasan las falladas.
    expect(english(e.startExam(p.id, practice([BANK], "failed")))).toBe(100);
  });
});
