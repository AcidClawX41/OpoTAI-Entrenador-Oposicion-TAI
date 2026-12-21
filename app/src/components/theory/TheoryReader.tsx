// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
/**
 * Lector de teoría: el Markdown del tema o capítulo con su columna lateral (ideas clave, índice
 * de apartados y fuentes). Lo comparten la Teoría del temario y los módulos extra (inglés técnico).
 */
import { useMemo, type ReactNode } from "react";
import { BookMarked, ExternalLink, Lightbulb, ListTree } from "lucide-react";
import { openExternal } from "@/lib/platform";
import { Card } from "@/components/ui/Card";
import { Markdown, slugify } from "@/components/ui/Markdown";

/** Títulos de nivel 2 del Markdown para el índice lateral. */
export function outline(md: string): { id: string; text: string }[] {
  const out: { id: string; text: string }[] = [];
  let fenced = false;
  for (const line of md.split("\n")) {
    if (line.startsWith("```")) fenced = !fenced;
    const m = !fenced ? /^##\s+(.+?)\s*#*$/.exec(line) : null;
    if (m?.[1]) {
      const text = m[1].replace(/[*_`]/g, "");
      out.push({ id: slugify(text), text });
    }
  }
  return out;
}

interface TheoryReaderProps {
  content: string;
  keyPoints: string[];
  sources: { title: string; url: string }[];
  /** Título del índice lateral («En este tema», «En este capítulo»). */
  outlineTitle?: string;
  /** Contenido extra al final de la columna lateral (p. ej. «Volver al índice»). */
  asideFooter?: ReactNode;
}

export function TheoryReader({ content, keyPoints, sources, outlineTitle = "En este tema", asideFooter }: TheoryReaderProps) {
  const toc = useMemo(() => outline(content), [content]);
  return (
    <div className="grid items-start gap-6 @5xl:grid-cols-[minmax(0,1fr)_19rem]">
      <article className="min-w-0 rounded-2xl border border-border bg-surface p-6 shadow-card @3xl:p-8">
        <Markdown headingIds className="max-w-none text-[15.5px] leading-7 text-fg [&_h2]:mt-8 [&_h2]:scroll-mt-6 [&_h2]:text-[1.25em]">
          {content}
        </Markdown>
      </article>
      <aside className="space-y-4 @5xl:sticky @5xl:top-6">
        {keyPoints.length > 0 ? (
          <Card className="border-warning/30 bg-warning-soft/50 p-5">
            <h2 className="flex items-center gap-2 text-sm font-semibold text-fg">
              <Lightbulb className="size-4 text-warning-text" aria-hidden /> Ideas clave
            </h2>
            <ul className="mt-3 space-y-2 text-[13.5px] leading-5 text-fg">
              {keyPoints.map((k) => (
                <li key={k} className="flex gap-2">
                  <span className="mt-2 size-1.5 shrink-0 rounded-full bg-warning" aria-hidden />
                  <Markdown inline className="text-[13.5px] leading-5">
                    {k}
                  </Markdown>
                </li>
              ))}
            </ul>
          </Card>
        ) : null}
        {toc.length > 1 ? (
          <Card className="p-5">
            <h2 className="flex items-center gap-2 text-sm font-semibold text-fg">
              <ListTree className="size-4 text-fg-subtle" aria-hidden /> {outlineTitle}
            </h2>
            <ul className="mt-3 space-y-1.5 text-[13px]">
              {toc.map((h) => (
                <li key={h.id}>
                  <button
                    type="button"
                    onClick={() => document.getElementById(h.id)?.scrollIntoView({ behavior: "smooth", block: "start" })}
                    className="text-left text-fg-muted hover:text-accent-text"
                  >
                    {h.text}
                  </button>
                </li>
              ))}
            </ul>
          </Card>
        ) : null}
        {sources.length > 0 ? (
          <Card className="p-5">
            <h2 className="flex items-center gap-2 text-sm font-semibold text-fg">
              <BookMarked className="size-4 text-fg-subtle" aria-hidden /> Fuentes
            </h2>
            <ul className="mt-3 space-y-2 text-[13px]">
              {sources.map((s) => (
                <li key={s.url}>
                  <button type="button" onClick={() => void openExternal(s.url)} className="flex items-start gap-1.5 text-left text-fg-muted hover:text-accent-text">
                    <ExternalLink className="mt-0.5 size-3.5 shrink-0" aria-hidden />
                    {s.title}
                  </button>
                </li>
              ))}
            </ul>
          </Card>
        ) : null}
        {asideFooter}
      </aside>
    </div>
  );
}
