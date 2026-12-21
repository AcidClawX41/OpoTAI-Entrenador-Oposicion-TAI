// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
/** Insignia discreta para lo que procede de un banco experimental (elaboración propia, no oficial). */
import { FlaskConical } from "lucide-react";
import { Badge } from "@/components/ui/Badge";
import { Tooltip } from "@/components/ui/overlays";

export const EXPERIMENTAL_LABEL = "Experimental · no oficial";

export function ExperimentalBadge({ className, what = "Pregunta", tooltip }: { className?: string; what?: string; tooltip?: string }) {
  return (
    <Tooltip
      content={
        tooltip ??
        `${what} de elaboración propia de OpoTAI que anticipa el temario o el formato de 2027: no procede de ningún examen del INAP ni de un tribunal.`
      }
      className="flex"
    >
      <Badge tone="neutral" variant="outline" icon={<FlaskConical aria-hidden />} className={className} aria-label={EXPERIMENTAL_LABEL}>
        {EXPERIMENTAL_LABEL}
      </Badge>
    </Tooltip>
  );
}
