// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
/**
 * «Con tu nota: plaza probable / dudosa / improbable» en lenguaje claro: puesto estimado frente a las
 * plazas, la nota del último con plaza de la referencia (2025: 52,38, puesto 844) y dónde podrías
 * elegir destino. Todo lo calcula el núcleo (`Prediction.outlook`).
 */
import { CircleAlert, CircleCheck, CircleHelp, ListOrdered, MapPin, Milestone } from "lucide-react";
import type { PlazaLevel, PlazaOutlook } from "@/api/types";
import { cn } from "@/lib/cn";

const STYLE: Record<PlazaLevel, { box: string; icon: typeof CircleCheck; iconClass: string }> = {
  probable: { box: "border-success/35 bg-success-soft", icon: CircleCheck, iconClass: "text-success-text" },
  dudosa: { box: "border-warning/35 bg-warning-soft", icon: CircleHelp, iconClass: "text-warning-text" },
  improbable: { box: "border-danger/30 bg-danger-soft", icon: CircleAlert, iconClass: "text-danger-text" },
};

export function OutlookBanner({ outlook, className }: { outlook: PlazaOutlook; className?: string }) {
  const style = STYLE[outlook.level];
  const Icon = style.icon;
  return (
    <div className={cn("rounded-2xl border p-4", style.box, className)} role="status" aria-live="polite">
      <p className="flex items-center gap-2 text-[17px] font-semibold tracking-tight text-fg">
        <Icon className={cn("size-5 shrink-0", style.iconClass)} aria-hidden />
        {outlook.headline}
      </p>
      <ul className="mt-2.5 space-y-1.5 text-[13.5px] leading-6 text-fg">
        <li className="flex gap-2">
          <ListOrdered className="mt-1 size-3.5 shrink-0 text-fg-subtle" aria-hidden />
          <span>{outlook.rank_text}</span>
        </li>
        {outlook.reference_text ? (
          <li className="flex gap-2">
            <Milestone className="mt-1 size-3.5 shrink-0 text-fg-subtle" aria-hidden />
            <span>{outlook.reference_text}</span>
          </li>
        ) : null}
        {outlook.destinations_text ? (
          <li className="flex gap-2">
            <MapPin className="mt-1 size-3.5 shrink-0 text-fg-subtle" aria-hidden />
            <span>{outlook.destinations_text}</span>
          </li>
        ) : null}
      </ul>
    </div>
  );
}
