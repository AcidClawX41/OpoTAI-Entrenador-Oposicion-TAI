// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
import { afterEach, describe, expect, it, vi } from "vitest";
import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { setInvoker } from "@/api/client";
import type { ExtraModule, Profile, Settings } from "@/api/types";
import { useSession } from "@/store/session";
import EnglishIndexPage from "@/pages/EnglishIndexPage";

const profile: Profile = { id: "p1", name: "Alex", color: "#7c3aed", avatar: null, created_at: "2026-10-01T08:00:00Z", last_active_at: null };
const settings = { default_feedback: "immediate" } as Settings;
const module: ExtraModule = {
  id: "ingles-tecnico",
  title: "Inglés técnico de IT (AENA/ENAIRE, no oficial)",
  description: "Teoría no oficial.",
  experimental: true,
  updated: "2026-12-21",
  practice_bank: "opotai-ingles-tecnico",
  question_count: 100,
  chapters: [
    { module: "ingles-tecnico", id: "vocabulario", title: "Vocabulario técnico", summary: "Términos.", reading_minutes: 11, key_points: ["a"], words: 1717 },
    { module: "ingles-tecnico", id: "gramatica", title: "Gramática", summary: "Pasiva.", reading_minutes: 7, key_points: [], words: 1171 },
  ],
};

afterEach(() => {
  cleanup();
  setInvoker(null);
  useSession.setState({ profile: null, settings: null });
});

describe("Inglés técnico (no oficial)", () => {
  it("presenta el módulo fuera del temario, para quién es y el formato de 3 opciones", async () => {
    setInvoker(vi.fn(async (cmd: string) => (cmd === "get_extra_index" ? module : null)));
    useSession.setState({ profile, settings });
    render(
      <MemoryRouter>
        <EnglishIndexPage />
      </MemoryRouter>,
    );
    expect(await screen.findByRole("heading", { level: 1, name: "Inglés técnico (no oficial)" })).toBeInTheDocument();
    expect(screen.getByText("Experimental · no oficial")).toBeInTheDocument();
    expect(screen.getByText(/Técnico\/a de Informática TIC \(IIIJ05\)/)).toBeInTheDocument();
    expect(screen.getByText(/Titulados de Aena y ENAIRE/)).toBeInTheDocument();
    expect(screen.getByText("3 opciones")).toBeInTheDocument();
    expect(await screen.findByRole("link", { name: /Vocabulario técnico/ })).toHaveAttribute("href", "/ingles/vocabulario");
    expect(screen.getByRole("link", { name: /Gramática/ })).toHaveAttribute("href", "/ingles/gramatica");
  });

  it("«Practicar» lanza una práctica solo con el banco de inglés técnico", async () => {
    const invoker = vi.fn(async (cmd: string, _args?: Record<string, unknown>) => {
      if (cmd === "get_extra_index") return module;
      if (cmd === "start_exam") throw { code: "internal", message: "fin de la prueba" };
      return null;
    });
    setInvoker(invoker);
    useSession.setState({ profile, settings });
    render(
      <MemoryRouter>
        <EnglishIndexPage />
      </MemoryRouter>,
    );
    const button = await screen.findByRole("button", { name: "Practicar" });
    await waitFor(() => expect(button).toBeEnabled());
    fireEvent.click(button);
    await waitFor(() => expect(invoker.mock.calls.some(([c]) => c === "start_exam")).toBe(true));
    const spec = invoker.mock.calls.find(([c]) => c === "start_exam")?.[1]?.spec as { type: string; bank_ids: string[]; include_cases: boolean; count: number };
    expect(spec).toMatchObject({ type: "practice", bank_ids: ["opotai-ingles-tecnico"], include_cases: true, count: 20 });
  });

  it("sin banco instalado, «Practicar» queda desactivado", async () => {
    setInvoker(vi.fn(async (cmd: string) => (cmd === "get_extra_index" ? { ...module, practice_bank: null, question_count: 0 } : null)));
    useSession.setState({ profile, settings });
    render(
      <MemoryRouter>
        <EnglishIndexPage />
      </MemoryRouter>,
    );
    await screen.findByRole("link", { name: /Vocabulario técnico/ });
    expect(screen.getByRole("button", { name: "Practicar" })).toBeDisabled();
  });
});
