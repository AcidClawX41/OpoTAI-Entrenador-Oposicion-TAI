// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
/**
 * SOLO EN DESARROLLO (`pnpm dev`): pide al servidor de Vite los datos reales del
 * repositorio (bancos de `data/banks/oficiales`, `data/meta/*`, `data/teoria` y `data/extra`)
 * para que el modo demo sea realista. El plugin `opotai-dev-data` de
 * `vite.config.ts` solo existe en el servidor de desarrollo: el build de
 * producción no contiene ningún `import` de esos ficheros.
 *
 * Añade `?datos=ejemplo` a la URL para forzar los datos de ejemplo.
 */
import type {
  BlockId,
  ConvocatoriaSummary,
  LocalityInfo,
  ScoringScheme,
  Temario,
  TierId,
  TierInfo,
} from "../types";
import { rewriteDiagramRefs } from "./assets";
import type { BankFile, DestinationAvailability } from "./bankTypes";

export const DEV_DATA_ENDPOINT = "/__opotai/dev-data";

export interface DevDestinations {
  availability: DestinationAvailability[];
  /** Cuota de plazas por localidad (nombre → 0–1). */
  share: Record<string, number>;
}

export interface DevAssignment {
  order: number;
  province: string;
  locality: string;
  organism: string | null;
  unit: string | null;
}

export interface DevTheory {
  topic: string;
  block: BlockId;
  title: string | null;
  summary: string;
  reading_minutes: number | null;
  key_points: string[];
  sources: { title: string; url: string }[];
  updated: string | null;
  content: string;
}

/** Capítulo de un módulo de teoría extra (`data/extra/<módulo>/index.json` + Markdown). */
export interface DevExtraChapter {
  id: string;
  title: string;
  summary: string;
  reading_minutes: number | null;
  key_points: string[];
  sources: { title: string; url: string }[];
  words: number | null;
  content: string;
}

/** Módulo de teoría extra, fuera del temario TAI (p. ej. inglés técnico). */
export interface DevExtra {
  id: string;
  title: string;
  description: string;
  experimental: boolean;
  updated: string | null;
  practice_bank: string | null;
  chapters: DevExtraChapter[];
}

/** Índice y Markdown de un módulo extra tal y como los sirve el plugin de Vite. */
interface RawExtra {
  index?: Json | null;
  contents?: Record<string, string>;
}

/** Convierte un módulo extra crudo (índice + Markdown por fichero); null si no es válido. */
export function toDevExtra(raw: RawExtra): DevExtra | null {
  const index = raw.index;
  if (!index || typeof index.id !== "string" || !Array.isArray(index.chapters)) return null;
  const chapters = (index.chapters as Json[])
    .map((c): DevExtraChapter | null => {
      const content = typeof c.file === "string" ? raw.contents?.[c.file] : undefined;
      if (typeof c.id !== "string" || !content) return null;
      return {
        id: c.id,
        title: String(c.title ?? c.id),
        summary: String(c.summary ?? ""),
        reading_minutes: typeof c.reading_minutes === "number" ? c.reading_minutes : null,
        key_points: Array.isArray(c.key_points) ? (c.key_points as string[]) : [],
        sources: Array.isArray(c.sources) ? (c.sources as { title: string; url: string }[]) : [],
        words: typeof c.words === "number" ? c.words : null,
        content,
      };
    })
    .filter((c): c is DevExtraChapter => c !== null);
  return {
    id: index.id,
    title: String(index.title ?? index.id),
    description: String(index.description ?? ""),
    experimental: Boolean(index.experimental),
    updated: (index.updated as string | null) ?? null,
    practice_bank: typeof index.practice_bank === "string" ? index.practice_bank : null,
    chapters,
  };
}

/** Cambio de un tema respecto al programa anterior (`temario.json` → `previous.changes`). */
export interface DevTopicChange {
  topic: string;
  kind: "nuevo" | "ampliado" | "redaccion" | string;
}

/** Corte publicado por partes y último puesto con plaza (`convocatorias.json` → `cutoff`). */
export interface DevCutoff {
  per_part: { part: number; direct: number | null; max_direct: number | null }[];
  last_rank: number | null;
  last_grade: number | null;
}

/** Entrada de `meta/prioridad-temas.json` (opcional, estimación no oficial). */
export interface DevPriority {
  topic: string;
  official_questions?: { total?: number; recent_2023_2025?: number };
  expected_questions_2027?: { exercise?: number };
  probability_2027?: { level?: string; value?: number };
  change_2026?: string | null;
  study_priority?: number;
  justification?: string | null;
}

export interface DevData {
  banks: BankFile[];
  temario: Temario | null;
  /** Temas nuevos, ampliados o con otra redacción respecto al programa anterior. */
  temario_changes: DevTopicChange[];
  /** Cortes por partes y último con plaza de cada convocatoria que los publica. */
  cutoffs: Record<string, DevCutoff>;
  /** Plazas de acceso general por convocatoria (en libre, las del cupo desiertas no se acumulan). */
  general_plazas: Record<string, number>;
  schemes: ScoringScheme[];
  default_scheme: string | null;
  convocatorias: ConvocatoriaSummary[];
  target_convocatoria: string | null;
  updated: string | null;
  /** Notas finales (0–100) de los aptos por convocatoria. */
  grades: Record<string, number[]>;
  destinations: Record<string, DevDestinations>;
  /** Adjudicaciones por número de orden (anonimizadas) por convocatoria. */
  assignments: Record<string, DevAssignment[]>;
  tiers: TierInfo[];
  localities: LocalityInfo[];
  theory: DevTheory[];
  /** Módulos de teoría extra, fuera del temario TAI (opcional: vacío si no hay). */
  extras?: DevExtra[];
  /** Prioridad de estudio por tema (vacío si no existe el fichero). */
  priorities: DevPriority[];
  /** Texto del fichero LICENSE del repositorio. */
  license: string | null;
}

type Json = Record<string, unknown>;

function looksLikeBank(value: unknown): value is BankFile {
  if (!value || typeof value !== "object") return false;
  const v = value as Partial<BankFile>;
  return typeof v.id === "string" && Array.isArray(v.sections) && typeof v.title === "string";
}

export function toTemario(raw: unknown): Temario | null {
  if (!raw || typeof raw !== "object") return null;
  const r = raw as { convocatoria?: string; source?: { title?: string; url?: string }; blocks?: Temario["blocks"] };
  if (!Array.isArray(r.blocks)) return null;
  return {
    convocatoria: r.convocatoria ?? "",
    source_title: r.source?.title ?? "Temario oficial",
    source_url: r.source?.url ?? "",
    blocks: r.blocks.map((b) => ({
      ...b,
      topics: (b.topics ?? []).map((tp) => ({ ...tp, block: b.id, keywords: tp.keywords ?? [] })),
    })),
  };
}

export function toConvocatoria(raw: Json): ConvocatoriaSummary {
  const plazas = raw.plazas as { total?: number } | null;
  const cutoff = raw.cutoff as { direct?: number | null; max_direct?: number | null; basis?: ConvocatoriaSummary["cutoff_basis"] } | null;
  return {
    id: String(raw.id),
    access: raw.access as ConvocatoriaSummary["access"],
    year: Number(raw.year),
    title: String(raw.title ?? raw.id),
    exam_date: (raw.exam_date as string | null) ?? null,
    status: raw.status as ConvocatoriaSummary["status"],
    scoring_scheme: (raw.scoring_scheme as string | null) ?? null,
    plazas_total: plazas?.total ?? null,
    presentados: (raw.presentados as number | null) ?? null,
    aptos: (raw.aptos as number | null) ?? null,
    cutoff_direct: cutoff?.direct ?? null,
    cutoff_max_direct: cutoff?.max_direct ?? null,
    cutoff_basis: cutoff?.basis ?? null,
    has_grades: Boolean(raw.grades_of_aptos),
    has_destinations: Boolean(raw.destinations_dataset),
    sources: Array.isArray(raw.sources) ? (raw.sources as { title: string; url: string }[]) : [],
  };
}

function toDestinations(raw: Json | undefined): DevDestinations | null {
  const list = raw?.assignments as { order: number; locality: string }[] | undefined;
  if (!Array.isArray(list) || list.length === 0) return null;
  const maxOrder = list.reduce((m, a) => Math.max(m, a.order), 1);
  const last = new Map<string, number>();
  const count = new Map<string, number>();
  for (const a of list) {
    last.set(a.locality, Math.max(last.get(a.locality) ?? 0, a.order));
    count.set(a.locality, (count.get(a.locality) ?? 0) + 1);
  }
  return {
    availability: [...last.entries()].map(([locality, order]) => ({ locality, last_order_ratio: order / maxOrder })),
    share: Object.fromEntries([...count.entries()].map(([k, n]) => [k, n / list.length])),
  };
}

export function wantsExampleData(): boolean {
  try {
    return new URLSearchParams(window.location.search).get("datos") === "ejemplo";
  } catch {
    return false;
  }
}

export async function loadDevData(): Promise<DevData | null> {
  if (!import.meta.env.DEV || import.meta.env.MODE === "test" || wantsExampleData()) return null;
  try {
    const res = await fetch(`${DEV_DATA_ENDPOINT}/index.json`);
    if (!res.ok) return null;
    const json = (await res.json()) as {
      banks?: unknown[];
      temario?: unknown;
      prioridad?: { topics?: DevPriority[] } | null;
      scoring?: { schemes?: ScoringScheme[]; default_scheme?: string } | null;
      convocatorias?: { convocatorias?: Json[]; target_convocatoria?: string; updated?: string } | null;
      localidades?: { tiers?: TierInfo[]; localities?: Omit<LocalityInfo, "share_of_plazas">[] } | null;
      destinos?: Record<string, Json>;
      teoria?: { index?: { topics?: Json[] } | null; contents?: Record<string, string> } | null;
      extra?: RawExtra[] | null;
      license?: string | null;
    };
    const rawConvs = json.convocatorias?.convocatorias ?? [];
    const cutoffs: Record<string, DevCutoff> = {};
    const generalPlazas: Record<string, number> = {};
    for (const c of rawConvs) {
      const general = (c.plazas as { general?: number | null } | null)?.general;
      if (typeof general === "number" && general > 0) generalPlazas[String(c.id)] = general;
      const cut = c.cutoff as Partial<DevCutoff> | null;
      if (cut) cutoffs[String(c.id)] = { per_part: cut.per_part ?? [], last_rank: cut.last_rank ?? null, last_grade: cut.last_grade ?? null };
    }
    const prev = (json.temario as { previous?: { changes?: DevTopicChange[] } } | null)?.previous;
    const grades: Record<string, number[]> = {};
    const destinations: Record<string, DevDestinations> = {};
    const assignments: Record<string, DevAssignment[]> = {};
    for (const c of rawConvs) {
      const g = (c.grades_of_aptos as { values?: number[] } | null)?.values;
      if (Array.isArray(g) && g.length) grades[String(c.id)] = g;
      const ds = c.destinations_dataset as string | null;
      const parsed = ds ? toDestinations(json.destinos?.[ds]) : null;
      if (parsed) destinations[String(c.id)] = parsed;
      const raw = ds ? (json.destinos?.[ds]?.assignments as DevAssignment[] | undefined) : undefined;
      if (Array.isArray(raw) && raw.length) assignments[String(c.id)] = raw;
    }
    const theory: DevTheory[] = (json.teoria?.index?.topics ?? [])
      .map((t) => {
        const topic = String(t.topic ?? "");
        const content = json.teoria?.contents?.[topic];
        if (!topic || !content) return null;
        return {
          topic,
          block: topic.split(".")[0] as BlockId,
          title: (t.title as string | null) ?? null,
          summary: String(t.summary ?? ""),
          reading_minutes: (t.reading_minutes as number | null) ?? null,
          key_points: Array.isArray(t.key_points) ? (t.key_points as string[]) : [],
          sources: Array.isArray(t.sources) ? (t.sources as { title: string; url: string }[]) : [],
          updated: (t.updated as string | null) ?? null,
          // Diagramas `![alt](diagramas/…)`: el servidor de desarrollo sirve data/teoria/diagramas/.
          content: rewriteDiagramRefs(content, (p) => `${DEV_DATA_ENDPOINT}/teoria/${p}`),
        };
      })
      .filter((t): t is DevTheory => t !== null);
    return {
      banks: (json.banks ?? []).filter(looksLikeBank),
      temario: toTemario(json.temario),
      temario_changes: Array.isArray(prev?.changes) ? prev.changes.filter((c) => typeof c.topic === "string") : [],
      cutoffs,
      general_plazas: generalPlazas,
      schemes: (json.scoring?.schemes ?? []).filter((s) => s && typeof s.id === "string"),
      default_scheme: json.scoring?.default_scheme ?? null,
      convocatorias: rawConvs.map(toConvocatoria),
      target_convocatoria: json.convocatorias?.target_convocatoria ?? null,
      updated: json.convocatorias?.updated ?? null,
      grades,
      destinations,
      assignments,
      tiers: json.localidades?.tiers ?? [],
      localities: (json.localidades?.localities ?? []).map((l) => ({ ...l, tier: l.tier as TierId, share_of_plazas: null })),
      theory,
      extras: (json.extra ?? []).map(toDevExtra).filter((x): x is DevExtra => x !== null),
      priorities: Array.isArray(json.prioridad?.topics) ? json.prioridad.topics.filter((p) => typeof p.topic === "string") : [],
      license: typeof json.license === "string" ? json.license : null,
    };
  } catch {
    return null;
  }
}
