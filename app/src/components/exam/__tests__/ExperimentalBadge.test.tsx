// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
import { afterEach, describe, expect, it } from "vitest";
import { cleanup, render, screen } from "@testing-library/react";
import type { PaperQuestion } from "@/api/types";
import { QuestionCard } from "@/components/exam/QuestionCard";
import { CaseBlockBadge } from "@/components/exam/CasePanels";

afterEach(cleanup);

const question = (experimental: boolean): PaperQuestion => ({
  id: experimental ? "opotai-experimental-2027-p1-001" : "tai-li-2025-p1-001",
  number: 1,
  display_number: "1",
  text: "En el aprendizaje automático, el aprendizaje supervisado se caracteriza por:",
  options: ["A", "B", "C", "D"],
  is_reserve: false,
  topic: "II.6",
  block: "II",
  media: [],
  source_label: experimental ? "OpoTAI · Banco experimental 2027 (no oficial) · 1.ª parte · n.º 1" : "Oficial TAI-LI 2025 · 1.ª parte · n.º 1",
  experimental,
});

function card(experimental: boolean) {
  return render(
    <QuestionCard
      question={question(experimental)}
      position={{ index: 0, total: 80 }}
      choice={null}
      flagged={false}
      onSelect={() => undefined}
      onToggleFlag={() => undefined}
      feedbackMode="end"
      feedback={null}
      locked={false}
      pending={null}
      temario={null}
      shortcuts={false}
    />,
  );
}

describe("insignia «Experimental · no oficial»", () => {
  it("marca las preguntas experimentales y no las oficiales", () => {
    card(true);
    expect(screen.getByLabelText("Experimental · no oficial")).toBeInTheDocument();
    cleanup();
    card(false);
    expect(screen.queryByLabelText("Experimental · no oficial")).toBeNull();
  });

  it("los supuestos mixtos muestran sus dos bloques", () => {
    render(<CaseBlockBadge section={{ block: "III", blocks: ["II", "III"] }} />);
    expect(screen.getByText("Bloques II + III")).toBeInTheDocument();
    cleanup();
    render(<CaseBlockBadge section={{ block: "IV", blocks: ["IV"] }} />);
    expect(screen.getByText("Bloque IV")).toBeInTheDocument();
  });
});
