// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
/** Prioridad de estudio de un tema (1–5, estimación no oficial de `meta/prioridad-temas.json`). */
import { Flame } from "lucide-react";
import type { TopicPriority } from "@/api/types";
import { Badge, type BadgeTone } from "@/components/ui/Badge";
import { Tooltip } from "@/components/ui/overlays";

const TONE: Record<number, BadgeTone> = { 5: "danger", 4: "warning", 3: "accent", 2: "info", 1: "neutral" };

export function PriorityBadge({ priority }: { priority: TopicPriority }) {
  const level = Math.min(5, Math.max(1, priority.study_priority));
  return (
    <Tooltip
      content={`${priority.frequency_text}. Prioridad de estudio ${level} de 5 (estimación no oficial de OpoTAI)${priority.justification ? `: ${priority.justification}` : "."}`}
      className="flex"
    >
      <Badge tone={TONE[level] ?? "neutral"} icon={<Flame aria-hidden />} aria-label={`Prioridad ${level} de 5`} tabIndex={0}>
        Prioridad {level}/5
      </Badge>
    </Tooltip>
  );
}
