// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
/** Lector de un capítulo de «Inglés técnico (no oficial)», con el mismo lector que la Teoría. */
import { Link, useParams } from "react-router-dom";
import { ArrowLeft, ArrowRight, Clock, FileQuestion } from "lucide-react";
import { api } from "@/api/client";
import { formatInt } from "@/lib/format";
import { ENGLISH_BADGE_TOOLTIP, ENGLISH_MODULE, ENGLISH_PATH, ENGLISH_TITLE } from "@/lib/english";
import { useApi } from "@/hooks/useApi";
import { ExperimentalBadge } from "@/components/exam/ExperimentalBadge";
import { EnglishPracticeButtons } from "@/components/theory/EnglishPracticeButtons";
import { TheoryReader } from "@/components/theory/TheoryReader";
import { Badge } from "@/components/ui/Badge";
import { ButtonLink } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { EmptyState, ErrorState } from "@/components/ui/display";
import { Skeleton } from "@/components/ui/misc";

export default function EnglishChapterPage() {
  const { chapterId = "" } = useParams();
  const chapter = useApi(() => api.getExtraChapter(ENGLISH_MODULE, chapterId), [chapterId]);
  const index = useApi(() => api.getExtraIndex(ENGLISH_MODULE), []);
  const c = chapter.data;
  const titleOf = (id: string | null) => (id ? (index.data?.chapters.find((x) => x.id === id)?.title ?? id) : null);

  const back = (
    <Link to={ENGLISH_PATH} className="mb-4 inline-flex items-center gap-1.5 text-[13px] font-medium text-fg-muted hover:text-fg">
      <ArrowLeft className="size-4" aria-hidden /> {ENGLISH_TITLE}
    </Link>
  );

  if (chapter.error && !c) {
    return (
      <div>
        {back}
        <Card className="mt-2">
          {chapter.error.code === "not_found" ? (
            <EmptyState icon={<FileQuestion />} title="Capítulo no encontrado" description={chapter.error.message} action={<ButtonLink to={ENGLISH_PATH}>Ver los capítulos</ButtonLink>} />
          ) : (
            <ErrorState message={chapter.error.message} onRetry={chapter.reload} />
          )}
        </Card>
      </div>
    );
  }

  return (
    <div className="@container">
      {back}
      {!c ? (
        <div className="space-y-4">
          <Skeleton className="h-10 w-2/3" />
          <Skeleton className="h-96" />
        </div>
      ) : (
        <>
          <header className="mb-7">
            <div className="flex flex-wrap items-center gap-2">
              <Badge tone="accent">
                Capítulo {c.number} de {c.total}
              </Badge>
              <ExperimentalBadge tooltip={ENGLISH_BADGE_TOOLTIP} />
              <span className="inline-flex items-center gap-1 text-xs text-fg-muted">
                <Clock className="size-3.5" aria-hidden /> {formatInt(c.reading_minutes)} min de lectura
              </span>
            </div>
            <h1 className="mt-3 max-w-4xl text-[26px] font-semibold leading-tight tracking-tight text-fg text-balance">{c.title}</h1>
            <p className="mt-2 max-w-3xl text-[15px] leading-6 text-fg-muted">{c.summary}</p>
            <div className="mt-5 flex flex-wrap gap-2">
              <EnglishPracticeButtons module={index.data ?? null} compact />
            </div>
          </header>

          <TheoryReader
            content={c.content}
            keyPoints={c.key_points}
            sources={c.sources}
            outlineTitle="En este capítulo"
            asideFooter={
              <nav aria-label="Otros capítulos" className="flex flex-col gap-2">
                {c.previous ? (
                  <ButtonLink to={`${ENGLISH_PATH}/${encodeURIComponent(c.previous)}`} variant="ghost" size="sm" leftIcon={<ArrowLeft className="size-3.5" />}>
                    <span className="truncate">{titleOf(c.previous)}</span>
                  </ButtonLink>
                ) : null}
                {c.next ? (
                  <ButtonLink to={`${ENGLISH_PATH}/${encodeURIComponent(c.next)}`} variant="ghost" size="sm" rightIcon={<ArrowRight className="size-3.5" />}>
                    <span className="truncate">{titleOf(c.next)}</span>
                  </ButtonLink>
                ) : null}
                <ButtonLink to={ENGLISH_PATH} variant="ghost" size="sm" leftIcon={<ArrowLeft className="size-3.5" />}>
                  Volver al índice
                </ButtonLink>
              </nav>
            }
          />
        </>
      )}
    </div>
  );
}
