// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
import { afterEach, describe, expect, it } from "vitest";
import { cleanup, render, screen } from "@testing-library/react";
import { PriorityBadge } from "@/components/theory/PriorityBadge";

afterEach(cleanup);

describe("prioridad de estudio por tema", () => {
  it("muestra el nivel de 1 a 5", () => {
    render(
      <PriorityBadge
        priority={{
          study_priority: 7,
          expected_questions: 3.66,
          recent_questions: 0,
          recent_share: 0,
          probability: 0.97,
          probability_level: "alta",
          change: "nuevo",
          frequency_text: "Cae ~3,7 preguntas por examen (0,0 % en 2023-2025)",
          justification: null,
        }}
      />,
    );
    expect(screen.getByLabelText("Prioridad 5 de 5")).toHaveTextContent("Prioridad 5/5");
  });
});
