// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
/**
 * Inglés técnico en el examen y en los resultados: la 2.ª parte son «Textos de comprensión» (no
 * «Supuesto práctico») y «Repasar mis fallos» lleva al repaso de inglés técnico. Los exámenes del
 * temario TAI no cambian.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { cleanup, fireEvent, render, screen, waitFor, within } from "@testing-library/react";
import { MemoryRouter, Route, Routes } from "react-router-dom";
import { setInvoker } from "@/api/client";
import { MockEngine } from "@/api/mock/engine";
import { clearDb, resetMemory } from "@/api/mock/store";
import type { AnswerState, AttemptResult, ExamPaper, ExamSpec, Profile, Settings } from "@/api/types";
import type { ExamState } from "@/lib/exam/model";
import { tabLabel, tabName } from "@/lib/exam/navigation";
import { summarize } from "@/lib/exam/summary";
import { englishBankOf, reviewSpecFor } from "@/lib/english";
import { useExam } from "@/store/exam";
import { useSession } from "@/store/session";
import { QuestionNavigator } from "@/components/exam/QuestionNavigator";
import { SubmitDialog } from "@/components/exam/ExamDialogs";
import ResultsPage from "@/pages/ResultsPage";
import { dev, ENGLISH_BANK, HAS_ENGLISH } from "@/test/realData";

const profile: Profile = { id: "p1", name: "Alex", color: "#7c3aed", avatar: null, created_at: "2026-10-01T08:00:00Z", last_active_at: null };
const settings = { default_feedback: "immediate" } as Settings;

const practice = (bank_ids: string[], seed: number): ExamSpec => ({
  type: "practice",
  blocks: [],
  topics: [],
  bank_ids,
  include_cases: true,
  source: "all",
  count: 20,
  feedback: "end",
  duration_minutes: null,
  seed,
});

const stateOf = (paper: ExamPaper): ExamState => ({
  attemptId: paper.attempt_id,
  answers: {},
  chosenCase: null,
  tab: "case",
  viewedCase: null,
  cursor: { theory: 0, case: 0 },
  elapsed: 0,
  feedback: {},
  locked: {},
  revision: 0,
});

/** Inicia y entrega un examen en el motor del navegador, con todas las respuestas mal. */
function run(e: MockEngine, spec: ExamSpec): { paper: ExamPaper; result: AttemptResult } {
  const p = e.createProfile("Ana", "#7c3aed", null);
  const paper = e.startExam(p.id, spec);
  const wrong = (id: string) => (e.registry.get(id)!.question.answer === "A" ? "B" : "A");
  const answers: AnswerState[] = paper.sections.flatMap((s) => s.questions.map((q) => ({ question_id: q.id, choice: wrong(q.id), flagged: false })));
  const result = e.submitExam({ attempt_id: paper.attempt_id, answers, chosen_case: null, elapsed_seconds: 60 });
  return { paper, result };
}

function renderResults(e: MockEngine, result: AttemptResult) {
  const invoker = vi.fn(async (cmd: string, _args?: Record<string, unknown>) => {
    if (cmd === "start_exam") throw { code: "internal", message: "fin de la prueba" };
    return null;
  });
  setInvoker(invoker);
  useSession.setState({ profile, settings, catalog: e.getCatalog() });
  useExam.setState({ results: { [result.attempt_id]: result } });
  render(
    <MemoryRouter initialEntries={[`/resultados/${result.attempt_id}`]}>
      <Routes>
        <Route path="/resultados/:attemptId" element={<ResultsPage />} />
      </Routes>
    </MemoryRouter>,
  );
  return invoker;
}

async function reviewSpecClicked(invoker: ReturnType<typeof renderResults>) {
  fireEvent.click(await screen.findByRole("button", { name: "Repasar mis fallos" }));
  await waitFor(() => expect(invoker.mock.calls.some(([c]) => c === "start_exam")).toBe(true));
  return invoker.mock.calls.find(([c]) => c === "start_exam")?.[1]?.spec as ExamSpec;
}

beforeEach(() => {
  clearDb();
  resetMemory();
});

afterEach(() => {
  cleanup();
  setInvoker(null);
  useSession.setState({ profile: null, settings: null, catalog: null });
  useExam.setState({ results: {} });
});

describe("Nombre de la 2.ª parte", () => {
  it("es «Textos de comprensión» solo si el examen es de inglés técnico", () => {
    expect(tabName({ technical_english: true }, "case")).toBe("Textos de comprensión");
    expect(tabName({ technical_english: true }, "theory")).toBe("Cuestionario");
    expect(tabName({ technical_english: false }, "case")).toBe("Supuesto práctico");
  });

  it("«Repasar mis fallos» va al repaso de inglés técnico solo en resultados de inglés", () => {
    const spec = practice([ENGLISH_BANK], 1);
    expect(englishBankOf({ technical_english: true, spec })).toBe(ENGLISH_BANK);
    expect(englishBankOf({ technical_english: false, spec })).toBeNull();
    expect(reviewSpecFor({ technical_english: true, spec }, [], 4, "end")).toMatchObject({
      type: "practice",
      bank_ids: [ENGLISH_BANK],
      source: "failed",
      include_cases: true,
    });
    expect(reviewSpecFor({ technical_english: false, spec: null }, [], 4, "end")).toEqual({ type: "review", count: 10, feedback: "end" });
  });
});

describe.runIf(HAS_ENGLISH)("Inglés técnico en el examen y en los resultados", () => {
  it("el navegador y la entrega llaman «Textos de comprensión» a la 2.ª parte", () => {
    const e = MockEngine.create(dev());
    const p = e.createProfile("Ana", "#7c3aed", null);
    const paper = e.startExam(p.id, practice([ENGLISH_BANK], 3));
    expect(paper.technical_english).toBe(true);
    expect(tabLabel(paper, "case")).toBe("2.ª parte · Textos de comprensión");
    const texts = paper.sections.filter((s) => s.kind === "case").flatMap((s) => s.questions);
    expect(texts.every((q) => !/supuesto/i.test(q.source_label))).toBe(true);
    const state = stateOf(paper);
    const summary = summarize(paper, state);
    render(<QuestionNavigator paper={paper} state={state} summary={summary} onGo={() => {}} onTab={() => {}} />);
    const parts = screen.getByRole("navigation", { name: "Partes del examen" });
    expect(within(parts).getByText("2.ª parte · Textos de comprensión")).toBeInTheDocument();
    expect(screen.getByRole("region", { name: "2.ª parte · Textos de comprensión" })).toBeInTheDocument();
    expect(screen.getAllByText(/^Texto \d+$/).length).toBeGreaterThan(0);
    expect(screen.queryByText(/Supuesto práctico/)).toBeNull();
    cleanup();
    render(<SubmitDialog open onClose={() => {}} onConfirm={() => {}} onGo={() => {}} paper={paper} summary={summary} submitting={false} />);
    expect(screen.getByText("Parte 2 · Textos de comprensión")).toBeInTheDocument();
  });

  it("los resultados nombran «Textos de comprensión» y «Repasar mis fallos» repasa el inglés técnico", async () => {
    const e = MockEngine.create(dev());
    const { result } = run(e, practice([ENGLISH_BANK], 5));
    expect(result.technical_english).toBe(true);
    const invoker = renderResults(e, result);
    expect((await screen.findAllByText(/Textos de comprensión/)).length).toBeGreaterThan(0);
    expect(screen.queryByText(/Supuesto práctico/)).toBeNull();
    expect(screen.getByRole("link", { name: "Seguir practicando" })).toHaveAttribute("href", "/ingles");
    const spec = await reviewSpecClicked(invoker);
    expect(spec).toMatchObject({ type: "practice", bank_ids: [ENGLISH_BANK], source: "failed", include_cases: true });
  });

  it("un examen del temario TAI sigue con «Supuesto práctico» y el repaso general", async () => {
    const e = MockEngine.create(dev());
    const { paper, result } = run(e, { type: "simulacro_2027", feedback: "end", timed: false, seed: 7 });
    expect(paper.technical_english).toBe(false);
    expect(tabLabel(paper, "case")).toBe("2.ª parte · Supuesto práctico");
    expect(result.technical_english).toBe(false);
    const invoker = renderResults(e, result);
    expect((await screen.findAllByText(/Supuesto práctico/)).length).toBeGreaterThan(0);
    expect(screen.queryByText(/Textos de comprensión/)).toBeNull();
    const spec = await reviewSpecClicked(invoker);
    expect(spec).toMatchObject({ type: "review" });
  });
});
