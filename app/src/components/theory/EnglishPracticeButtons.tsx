// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
/** Botones «Practicar» y «Repasar fallos» del módulo de inglés técnico (solo con su banco). */
import { CirclePlay, RotateCcw } from "lucide-react";
import type { ExtraModule } from "@/api/types";
import { englishPracticeSpec, ENGLISH_PRACTICE_COUNT } from "@/lib/english";
import { useExamLauncher } from "@/hooks/useExamLauncher";
import { useSession } from "@/store/session";
import { Button } from "@/components/ui/Button";

export function EnglishPracticeButtons({ module, compact = false }: { module: ExtraModule | null; compact?: boolean }) {
  const settings = useSession((s) => s.settings);
  const { launch, busy, dialog } = useExamLauncher();
  const bank = module?.practice_bank ?? null;
  const feedback = settings?.default_feedback ?? "immediate";
  return (
    <>
      <Button
        variant="primary"
        loading={busy}
        disabled={!bank}
        leftIcon={<CirclePlay className="size-4" />}
        onClick={() => bank && void launch(englishPracticeSpec(bank, feedback))}
        title={bank ? `${ENGLISH_PRACTICE_COUNT} preguntas al azar del banco de inglés técnico` : "El banco de inglés técnico no está instalado"}
      >
        Practicar
      </Button>
      {!compact ? (
        <Button
          disabled={!bank || busy}
          leftIcon={<RotateCcw className="size-4" />}
          onClick={() => bank && void launch(englishPracticeSpec(bank, feedback, "failed"))}
        >
          Repasar fallos
        </Button>
      ) : null}
      {dialog}
    </>
  );
}
