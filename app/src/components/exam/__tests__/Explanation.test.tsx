// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
import { afterEach, describe, expect, it } from "vitest";
import { cleanup, render, screen, within } from "@testing-library/react";
import { Explanation } from "@/components/exam/Explanation";

afterEach(cleanup);

/** Pregunta experimental de ejemplo: la correcta es la C y cada distractor tiene su nota. */
const base = {
  correct: "C" as const,
  explanation: "En el **aprendizaje supervisado** cada ejemplo lleva su etiqueta.",
  optionNotes: ["Eso es aprendizaje por refuerzo.", "Eso es clustering (no supervisado).", null, "Eso es reducción de dimensionalidad (PCA)."],
  references: ["Temario II.6"],
};

describe("Explanation: aciertes o falles, la respuesta correcta y el porqué", () => {
  it("al acertar muestra la correcta, la explicación y las notas de los distractores", () => {
    render(<Explanation {...base} chosen="C" showVerdict />);
    expect(screen.getByRole("status")).toHaveTextContent("¡Correcto! · la respuesta correcta es la C");
    expect(screen.getByText(/aprendizaje supervisado/)).toBeInTheDocument();
    const notes = screen.getByRole("list", { name: "Notas de las opciones" });
    expect(within(notes).getAllByRole("listitem")).toHaveLength(3);
    expect(within(notes).getByText("Eso es clustering (no supervisado).")).toBeInTheDocument();
  });

  it("al fallar muestra la correcta, por qué es incorrecta la marcada y las demás opciones", () => {
    render(<Explanation {...base} chosen="A" showVerdict />);
    expect(screen.getByRole("status")).toHaveTextContent("Incorrecto · la respuesta correcta es la C");
    expect(screen.getByText(/Has marcado A/)).toBeInTheDocument();
    expect(screen.getByText("Eso es aprendizaje por refuerzo.")).toBeInTheDocument();
    const notes = screen.getByRole("list", { name: "Notas de las opciones" });
    // La marcada va aparte: quedan B y D.
    expect(within(notes).getAllByRole("listitem")).toHaveLength(2);
    expect(within(notes).queryByText("Eso es aprendizaje por refuerzo.")).toBeNull();
  });

  it("en la revisión (tono neutro) también da el veredicto, sin región viva", () => {
    render(<Explanation {...base} chosen="B" showVerdict tone="neutral" />);
    expect(screen.queryByRole("status")).toBeNull();
    expect(screen.getByText(/Incorrecto · la respuesta correcta es la C/)).toBeInTheDocument();
    expect(screen.getByText(/Has marcado B/)).toBeInTheDocument();
  });
});
