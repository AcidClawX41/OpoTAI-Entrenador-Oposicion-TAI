// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
import { Link, useNavigate, useParams } from "react-router-dom";
import { ArrowLeft, CirclePlay, Clock, FileQuestion, Hourglass, Landmark } from "lucide-react";
import { api } from "@/api/client";
import { formatDate, formatInt } from "@/lib/format";
import { topicTitle } from "@/lib/labels";
import { practiceSpec } from "@/lib/specs";
import { useApi } from "@/hooks/useApi";
import { useExamLauncher } from "@/hooks/useExamLauncher";
import { useSession } from "@/store/session";
import { PriorityBadge } from "@/components/theory/PriorityBadge";
import { TheoryReader } from "@/components/theory/TheoryReader";
import { Badge } from "@/components/ui/Badge";
import { Button, ButtonLink } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { EmptyState, ErrorState } from "@/components/ui/display";
import { Skeleton } from "@/components/ui/misc";

export default function TheoryTopicPage() {
  const { topicId = "" } = useParams();
  const catalog = useSession((s) => s.catalog);
  const settings = useSession((s) => s.settings);
  const navigate = useNavigate();
  const { launch, busy, dialog } = useExamLauncher();
  const topic = useApi(() => api.getTheory(topicId), [topicId]);
  const t = topic.data;
  const title = t?.title ?? topicTitle(catalog?.temario, topicId) ?? `Tema ${topicId}`;
  const officialIds = (catalog?.banks ?? []).filter((b) => b.kind === "official").map((b) => b.id);
  const practice = () => void launch(practiceSpec({ topics: [topicId], count: 15, feedback: settings?.default_feedback ?? "immediate" }));

  const back = (
    <Link to="/teoria" className="mb-4 inline-flex items-center gap-1.5 text-[13px] font-medium text-fg-muted hover:text-fg">
      <ArrowLeft className="size-4" aria-hidden /> Teoría
    </Link>
  );

  if (topic.error && !t) {
    const missing = topic.error.code === "not_found";
    return (
      <div>
        {back}
        <h1 className="text-[26px] font-semibold leading-tight tracking-tight text-fg text-balance">{title}</h1>
        <Card className="mt-6">
          {missing ? (
            <EmptyState
              icon={<Hourglass />}
              title="La teoría se está preparando"
              description="Este tema todavía no tiene resumen. Puedes practicarlo ya con las preguntas del banco."
              action={
                <Button variant="primary" loading={busy} leftIcon={<CirclePlay className="size-4" />} onClick={practice}>
                  Practicar este tema
                </Button>
              }
            />
          ) : (
            <ErrorState message={topic.error.message} onRetry={topic.reload} />
          )}
        </Card>
        {dialog}
      </div>
    );
  }

  return (
    <div className="@container">
      {back}
      {!t ? (
        <div className="space-y-4">
          <Skeleton className="h-10 w-2/3" />
          <Skeleton className="h-96" />
        </div>
      ) : (
        <>
          <header className="mb-7">
            <div className="flex flex-wrap items-center gap-2">
              <Badge tone="accent">Tema {t.topic}</Badge>
              <Badge tone="neutral">Bloque {t.block}</Badge>
              <span className="inline-flex items-center gap-1 text-xs text-fg-muted">
                <Clock className="size-3.5" aria-hidden /> {formatInt(t.reading_minutes)} min de lectura
              </span>
              <span className="inline-flex items-center gap-1 text-xs text-fg-muted">
                <FileQuestion className="size-3.5" aria-hidden /> {formatInt(t.question_count)} preguntas en el banco
              </span>
              {t.updated ? <span className="text-xs text-fg-subtle">· actualizado el {formatDate(t.updated)}</span> : null}
            </div>
            <h1 className="mt-3 max-w-4xl text-[26px] font-semibold leading-tight tracking-tight text-fg text-balance">{t.title}</h1>
            <p className="mt-2 max-w-3xl text-[15px] leading-6 text-fg-muted">{t.summary}</p>
            {t.priority ? (
              <p className="mt-3 flex flex-wrap items-center gap-2 text-[13.5px] text-fg">
                <PriorityBadge priority={t.priority} />
                <span>{t.priority.frequency_text}.</span>
                {t.priority.change ? (
                  <span className="text-fg-muted">Tema {t.priority.change === "nuevo" ? "nuevo" : "ampliado"} en el programa de 2026.</span>
                ) : null}
              </p>
            ) : null}
            <div className="mt-5 flex flex-wrap gap-2">
              <Button variant="primary" loading={busy} leftIcon={<CirclePlay className="size-4" />} onClick={practice}>
                Practicar este tema
              </Button>
              {officialIds.length > 0 ? (
                <ButtonLink to={`/temas?temas=${encodeURIComponent(t.topic)}&bancos=oficiales`} leftIcon={<Landmark className="size-4" />}>
                  Ver preguntas oficiales
                </ButtonLink>
              ) : null}
            </div>
          </header>

          <TheoryReader
            content={t.content}
            keyPoints={t.key_points}
            sources={t.sources}
            asideFooter={
              <Button variant="ghost" size="sm" leftIcon={<ArrowLeft className="size-3.5" />} onClick={() => navigate("/teoria")}>
                Volver al índice
              </Button>
            }
          />
        </>
      )}
      {dialog}
    </div>
  );
}
