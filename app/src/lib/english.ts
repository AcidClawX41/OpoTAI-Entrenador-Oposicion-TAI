// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
/** Módulo «Inglés técnico (AENA/ENAIRE)»: fuera del temario TAI y no oficial. */
import {
  TECHNICAL_ENGLISH_MODULE,
  type AttemptResult,
  type BankSummary,
  type ExamSpec,
  type FeedbackMode,
  type QuestionSource,
} from "@/api/types";
import { practiceSpec } from "./specs";

export const ENGLISH_MODULE = TECHNICAL_ENGLISH_MODULE;
export const ENGLISH_PATH = "/ingles";
export const ENGLISH_TITLE = "Inglés técnico (no oficial)";
/** Preguntas de una práctica: las 20 de la prueba de inglés técnico de Aena. */
export const ENGLISH_PRACTICE_COUNT = 20;
export const ENGLISH_BADGE_TOOLTIP =
  "Contenido de elaboración propia de OpoTAI, fuera del temario TAI: no procede de Aena, ENAIRE ni de ningún tribunal.";

/** Práctica solo con el banco de inglés técnico (preguntas sueltas y de los textos). */
export function englishPracticeSpec(bankId: string, feedback: FeedbackMode, source: QuestionSource = "all"): ExamSpec {
  return practiceSpec({ bankIds: [bankId], includeCases: true, count: ENGLISH_PRACTICE_COUNT, feedback, source });
}

/**
 * Banco de inglés técnico de un resultado solo de inglés (`technical_english`): el de su
 * especificación o, si no la tiene, el banco del catálogo marcado como inglés técnico.
 */
export function englishBankOf(result: Pick<AttemptResult, "spec" | "technical_english">, banks: BankSummary[] = []): string | null {
  if (!result.technical_english) return null;
  const spec = result.spec;
  if (spec?.type === "practice" && spec.bank_ids.length === 1 && spec.bank_ids[0]) return spec.bank_ids[0];
  return banks.find((b) => b.technical_english)?.id ?? null;
}

/** «Repasar mis fallos» de un resultado: el repaso de inglés técnico o el repaso general. */
export function reviewSpecFor(
  result: Pick<AttemptResult, "spec" | "technical_english">,
  banks: BankSummary[],
  wrong: number,
  feedback: FeedbackMode,
): ExamSpec {
  const bank = englishBankOf(result, banks);
  if (bank) return englishPracticeSpec(bank, feedback, "failed");
  return { type: "review", count: Math.min(30, Math.max(10, wrong)), feedback };
}
