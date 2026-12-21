// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
/**
 * Teoría extra de EJEMPLO del modo demo: un módulo de inglés técnico con dos capítulos breves
 * (elaboración propia) para enseñar la sección. La app de escritorio usa `data/extra` del núcleo
 * y, en `pnpm dev`, el motor del navegador recibe el módulo real.
 */
import type { DevExtra } from "./devData";

export const DEMO_EXTRAS: DevExtra[] = [
  {
    id: "ingles-tecnico",
    title: "Inglés técnico de IT (AENA/ENAIRE, no oficial)",
    description:
      "Teoría de elaboración propia de OpoTAI, **no oficial** y **fuera del temario TAI**, para la parte de inglés técnico de Aena (Técnico/a de Informática TIC, IIIJ05) y el inglés B2 de las plazas de titulados de Aena y ENAIRE.",
    experimental: true,
    updated: "2026-12-21",
    practice_bank: null,
    chapters: [
      {
        id: "vocabulario",
        title: "Vocabulario técnico por áreas",
        summary: "Términos frecuentes de manuales, avisos y tickets con su traducción.",
        reading_minutes: 1,
        key_points: ["*driver* es «controlador»; *library*, «biblioteca»; *outage*, «caída del servicio»."],
        sources: [],
        words: null,
        content:
          "# Vocabulario técnico por áreas\n\n*Ejemplo del modo demo.*\n\n| Inglés | Español |\n|---|---|\n| *driver* | controlador |\n| *library* | biblioteca |\n| *outage* | caída del servicio |\n| *workaround* | solución provisional |\n",
      },
      {
        id: "false-friends",
        title: "False friends",
        summary: "Falsos amigos que más se confunden en informática.",
        reading_minutes: 1,
        key_points: ["*actual* = real; *eventually* = finalmente; *sensitive* = sensible."],
        sources: [],
        words: null,
        content:
          "# False friends\n\n*Ejemplo del modo demo.*\n\n- *actual* → real, no «actual» (*current*).\n- *eventually* → finalmente, no «eventualmente».\n- *sensitive data* → datos sensibles.\n",
      },
    ],
  },
];
