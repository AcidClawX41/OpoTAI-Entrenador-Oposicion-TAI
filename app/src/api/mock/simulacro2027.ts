// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
/**
 * «Simulacro 2027 · experimental (no oficial)» en el backend simulado: mismo plan que
 * `tai-core::builder::plan_2027` (ver docs/CONTRATO-API.md, «simulacro_2027»).
 *
 * 1. Cuota por bloque: media de la 1.ª parte de los 3 exámenes oficiales de ingreso libre más
 *    recientes (uno por año), con el peso de un bloque con temas nuevos × temas actuales/anteriores.
 * 2. 12,5 % de preguntas experimentales de los temas nuevos (peso 2) o ampliados (peso 1).
 * 3. 5 % de «probables» no oficiales de temas sin cambios.
 * 4. El resto, oficiales de cada bloque.
 */
import type { BlockId, Temario } from "../types";
import type { BankFile } from "./bankTypes";
import type { DevTopicChange } from "./devData";

export const SIMULACRO_2027_SCHEME = "tai-li-2026";
export const SIMULACRO_2027_NEW_TOPICS_SHARE = 0.125;
export const SIMULACRO_2027_PROBABLE_SHARE = 0.05;
export const SIMULACRO_2027_REFERENCE_EXAMS = 3;
export const SIMULACRO_2027_TITLE = "Simulacro 2027 · experimental (no oficial)";

const BLOCKS: BlockId[] = ["I", "II", "III", "IV"];

export interface Plan2027 {
  questions: number;
  reference_banks: string[];
  block_quotas: [BlockId, number][];
  new_topic_quotas: [string, number][];
  probable: number;
}

/** Banco oficial (examen del tribunal) y no experimental, como `Bank::is_official`. */
export function isOfficialBank(bank: Pick<BankFile, "kind" | "experimental">): boolean {
  return bank.kind === "official" && !bank.experimental;
}

/** Reparto entero de `n` proporcional a `weights` por el método del resto mayor (empates por orden). */
export function largestRemainder(n: number, weights: number[]): number[] {
  const total = weights.reduce((s, w) => s + w, 0);
  if (total <= 0 || n <= 0) return weights.map(() => 0);
  const raw = weights.map((w) => (n * w) / total);
  const out = raw.map((x) => Math.floor(x));
  const missing = n - out.reduce((s, x) => s + x, 0);
  const order = raw.map((x, i) => ({ i, r: x - Math.floor(x) })).sort((a, b) => b.r - a.r || a.i - b.i);
  for (const { i } of order.slice(0, Math.max(0, missing))) out[i] = (out[i] ?? 0) + 1;
  return out;
}

const blockOfTopic = (topic: string | null | undefined): BlockId | null => {
  const b = topic?.split(".")[0];
  return b === "I" || b === "II" || b === "III" || b === "IV" ? b : null;
};

/** Temas nuevos o ampliados que existen en el temario vigente (en el orden de `changes`). */
export function changedTopics(temario: Temario, changes: DevTopicChange[]): DevTopicChange[] {
  const ids = new Set(temario.blocks.flatMap((b) => b.topics.map((t) => t.id)));
  return changes.filter((c) => (c.kind === "nuevo" || c.kind === "ampliado") && ids.has(c.topic));
}

export function plan2027(banks: BankFile[], temario: Temario, changes: DevTopicChange[], n: number, fallback: Record<BlockId, number>): Plan2027 {
  const official = banks
    .filter((b) => isOfficialBank(b) && b.access === "libre" && b.year !== null)
    .sort((a, b) => (b.year ?? 0) - (a.year ?? 0) || a.id.localeCompare(b.id));
  const years = new Set<number>();
  const counts: Record<BlockId, number> = { I: 0, II: 0, III: 0, IV: 0 };
  const used: string[] = [];
  for (const bank of official) {
    if (used.length >= SIMULACRO_2027_REFERENCE_EXAMS) break;
    if (years.has(bank.year ?? 0)) continue;
    const local: Record<BlockId, number> = { I: 0, II: 0, III: 0, IV: 0 };
    let total = 0;
    for (const s of bank.sections.filter((x) => x.kind === "theory" && x.part === 1)) {
      for (const q of s.questions) {
        total++;
        const b = blockOfTopic(q.topic);
        if (b) local[b]++;
      }
    }
    const classified = BLOCKS.reduce((s, b) => s + local[b], 0);
    if (classified === 0 || classified * 2 < total) continue;
    years.add(bank.year ?? 0);
    used.push(bank.id);
    for (const b of BLOCKS) counts[b] += local[b];
  }
  const sum = BLOCKS.reduce((s, b) => s + counts[b], 0);
  const changed = changedTopics(temario, changes);
  const present = sum > 0 ? BLOCKS.filter((b) => counts[b] > 0) : BLOCKS.filter((b) => fallback[b] > 0);
  const shares = present.map((b) => {
    let share = sum > 0 ? counts[b] / sum : fallback[b];
    const now = temario.blocks.find((x) => x.id === b)?.topics.length ?? 0;
    const added = changed.filter((c) => c.kind === "nuevo" && blockOfTopic(c.topic) === b).length;
    if (added > 0 && now > added) share *= now / (now - added);
    return share;
  });
  const quotas = largestRemainder(n, shares);
  const eNew = Math.round(n * SIMULACRO_2027_NEW_TOPICS_SHARE);
  const topicQuotas = largestRemainder(
    eNew,
    changed.map((c) => (c.kind === "nuevo" ? 2 : 1)),
  );
  return {
    questions: n,
    reference_banks: used,
    block_quotas: present.map((b, i) => [b, quotas[i] ?? 0]),
    new_topic_quotas: changed.map((c, i): [string, number] => [c.topic, topicQuotas[i] ?? 0]).filter(([, q]) => q > 0),
    probable: Math.round(n * SIMULACRO_2027_PROBABLE_SHARE),
  };
}

/** Bloque que sustituye a una combinación sin supuestos: el último distinto del II (o el último). */
export function dominantBlock(set: BlockId[]): BlockId | null {
  return [...set].reverse().find((b) => b !== "II") ?? set[set.length - 1] ?? null;
}
