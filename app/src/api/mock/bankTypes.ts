// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
/**
 * Tipos internos del backend simulado. Reproducen el formato de los bancos de
 * `docs/CONTRATO-DATOS.md` (§1) para que los bancos reales de
 * `data/banks/oficiales/*.json` se puedan cargar tal cual en desarrollo.
 */
import type { Access, BankKind, BlockId, Letter, SectionKind } from "../types";

export interface BankMedia {
  path: string;
  alt: string;
  /** Solo en el mock: imagen embebida (data URI). */
  data_url?: string | null;
}

export interface BankQuestion {
  id: string;
  number: number;
  text: string;
  options: string[];
  answer: Letter | null;
  annulled: boolean;
  topic: string | null;
  explanation: string | null;
  option_notes: (string | null)[] | null;
  references: string[];
  tags?: string[];
  media: BankMedia[];
  outdated: boolean;
  outdated_note: string | null;
  needs_review?: boolean;
}

export interface BankSection {
  id: string;
  part: number;
  kind: SectionKind;
  title: string;
  block: BlockId | null;
  /** Bloques que combina un supuesto mixto (p. ej. ["II", "III"]); ausente = solo `block`. */
  blocks?: BlockId[];
  statement: string | null;
  media: BankMedia[];
  questions: BankQuestion[];
  reserve: BankQuestion[];
}

export interface BankDocument {
  kind: string;
  title: string;
  url: string;
  sha256?: string | null;
}

export interface BankFile {
  schema_version?: number;
  id: string;
  kind: BankKind;
  /** Banco experimental y no oficial (ver CONTRATO-DATOS §1). */
  experimental?: boolean;
  title: string;
  description: string | null;
  access: Access | null;
  year: number | null;
  convocatoria: string | null;
  exam_date: string | null;
  model?: string | null;
  duration_minutes: number | null;
  scoring_scheme: string | null;
  source: {
    publisher?: string;
    documents: BankDocument[];
    answer_key: "definitiva" | "provisional" | "propia";
    retrieved?: string;
    notes?: string | null;
  };
  sections: BankSection[];
}

/** Etiqueta de las preguntas del módulo «Inglés técnico» (como `defaults::TECHNICAL_ENGLISH_TAG`). */
export const TECHNICAL_ENGLISH_TAG = "ingles-tecnico";

/** Pregunta de inglés técnico (fuera del temario TAI), como `Question::is_technical_english`. */
export function isTechnicalEnglish(q: Pick<BankQuestion, "tags">): boolean {
  return (q.tags ?? []).includes(TECHNICAL_ENGLISH_TAG);
}

/** Banco de inglés técnico: alguna pregunta lleva la etiqueta (como `Bank::is_technical_english`). */
export function isTechnicalEnglishBank(bank: Pick<BankFile, "sections">): boolean {
  return bank.sections.some((s) => s.questions.some(isTechnicalEnglish) || s.reserve.some(isTechnicalEnglish));
}

/** Bloques que cubre una sección: `blocks` (ordenados, sin repetir) o `[block]` (como `Section::case_blocks`). */
const BLOCK_ORDER: BlockId[] = ["I", "II", "III", "IV"];
export function sectionBlocks(s: Pick<BankSection, "block" | "blocks">): BlockId[] {
  const list = s.blocks && s.blocks.length > 0 ? s.blocks : s.block ? [s.block] : [];
  return BLOCK_ORDER.filter((b) => list.includes(b));
}

/** ¿La sección cubre exactamente estos bloques? (como `Section::covers_exactly`). */
export function coversExactly(s: Pick<BankSection, "block" | "blocks">, blocks: BlockId[]): boolean {
  const want = BLOCK_ORDER.filter((b) => blocks.includes(b));
  const have = sectionBlocks(s);
  return want.length > 0 && want.length === have.length && want.every((b, i) => have[i] === b);
}

/** Disponibilidad sintética de cada localidad en los destinos de referencia. */
export interface DestinationAvailability {
  locality: string;
  /** Último número de orden relativo (0–1) con el que aún se eligió esta localidad. */
  last_order_ratio: number;
}
