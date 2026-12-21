// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
/** «Inglés técnico (no oficial)»: índice de capítulos del módulo extra, fuera del temario TAI. */
import { Link } from "react-router-dom";
import { BookOpen, Clock, FileQuestion, Hourglass, Info } from "lucide-react";
import { api } from "@/api/client";
import { formatDate, formatInt } from "@/lib/format";
import { ENGLISH_BADGE_TOOLTIP, ENGLISH_MODULE, ENGLISH_PATH, ENGLISH_TITLE } from "@/lib/english";
import { useApi } from "@/hooks/useApi";
import { ExperimentalBadge } from "@/components/exam/ExperimentalBadge";
import { EnglishPracticeButtons } from "@/components/theory/EnglishPracticeButtons";
import { Card } from "@/components/ui/Card";
import { EmptyState, ErrorState, PageHeader } from "@/components/ui/display";
import { Skeleton } from "@/components/ui/misc";

export default function EnglishIndexPage() {
  const index = useApi(() => api.getExtraIndex(ENGLISH_MODULE), []);
  const m = index.data;
  const badge = <ExperimentalBadge tooltip={ENGLISH_BADGE_TOOLTIP} />;

  if (index.error && !m) {
    return (
      <>
        <PageHeader title={ENGLISH_TITLE} eyebrow={badge} />
        {index.error.code === "not_found" ? (
          <Card>
            <EmptyState icon={<Hourglass />} title="El módulo de inglés técnico no está instalado" description="Esta versión de la app no incluye la teoría de inglés técnico." />
          </Card>
        ) : (
          <ErrorState message={index.error.message} onRetry={index.reload} />
        )}
      </>
    );
  }

  return (
    <div className="@container">
      <PageHeader
        title={ENGLISH_TITLE}
        eyebrow={badge}
        description="Vocabulario, false friends, gramática y lectura de textos técnicos de informática, fuera del temario TAI."
        actions={<EnglishPracticeButtons module={m ?? null} />}
      />

      <Card className="mb-8 border-info/30 bg-info-soft p-5">
        <h2 className="flex items-center gap-2 text-sm font-semibold text-fg">
          <Info className="size-4 text-info-text" aria-hidden /> Para quién es
        </h2>
        <ul className="mt-3 space-y-2 text-[13.5px] leading-5 text-fg">
          <li>
            <strong>Aena · Técnico/a de Informática TIC (IIIJ05)</strong>: su examen trae 20 preguntas de inglés técnico sobre la traducción de un texto
            del inglés al español, eliminatorias.
          </li>
          <li>
            <strong>Titulados de Aena y ENAIRE</strong> (plazas de informática): piden inglés de nivel B2.
          </li>
          <li className="text-fg-muted">
            El formato real de Aena es de <strong className="text-fg">3 opciones</strong> (+0,5 por acierto y −0,2 por error); aquí las preguntas tienen 4.
            No cuenta en tus simulacros ni en las estadísticas del temario TAI: tiene su propia estadística, «Inglés técnico».
          </li>
        </ul>
      </Card>

      {!m ? (
        <div className="grid gap-4 @3xl:grid-cols-2 @6xl:grid-cols-3">
          {Array.from({ length: 5 }, (_, i) => (
            <Skeleton key={i} className="h-40" />
          ))}
        </div>
      ) : (
        <section aria-labelledby="capitulos">
          <div className="mb-3 flex flex-wrap items-baseline justify-between gap-2">
            <h2 id="capitulos" className="text-[15px] font-semibold text-fg">
              Capítulos
            </h2>
            <p className="text-xs text-fg-muted">
              {formatInt(m.chapters.length)} capítulos
              {m.question_count > 0 ? ` · ${formatInt(m.question_count)} preguntas de práctica` : ""}
              {m.updated ? ` · revisado el ${formatDate(m.updated)}` : ""}
            </p>
          </div>
          <ol className="grid gap-3 @3xl:grid-cols-2 @6xl:grid-cols-3">
            {m.chapters.map((c, i) => (
              <li key={c.id}>
                <Link
                  to={`${ENGLISH_PATH}/${encodeURIComponent(c.id)}`}
                  className="flex h-full min-h-36 flex-col rounded-2xl border border-border bg-surface p-4 shadow-card transition-all duration-200 hover:-translate-y-0.5 hover:border-border-strong hover:shadow-pop"
                >
                  <div className="flex items-center justify-between gap-2">
                    <span className="text-xs font-semibold tabular-nums text-accent-text">Capítulo {i + 1}</span>
                    <span className="inline-flex items-center gap-1 text-[11px] text-fg-muted">
                      <Clock className="size-3" aria-hidden /> {formatInt(c.reading_minutes)} min
                    </span>
                  </div>
                  <h3 className="mt-1.5 line-clamp-2 text-[14.5px] font-semibold leading-5 text-fg">{c.title}</h3>
                  <p className="mt-2 line-clamp-3 text-[13px] leading-5 text-fg-muted">{c.summary}</p>
                  <p className="mt-auto flex items-center gap-3 pt-3 text-[11.5px] text-fg-muted">
                    <span className="inline-flex items-center gap-1">
                      <BookOpen className="size-3" aria-hidden /> {formatInt(c.key_points.length)} ideas clave
                    </span>
                    <span className="inline-flex items-center gap-1">
                      <FileQuestion className="size-3" aria-hidden /> {formatInt(c.words)} palabras
                    </span>
                  </p>
                </Link>
              </li>
            ))}
          </ol>
        </section>
      )}
    </div>
  );
}
