// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
//! Teoría por tema (`data/teoria/index.json` + `data/teoria/<topic>.md`,
//! ver `docs/CONTRATO-DATOS.md` §7).

use serde::{Deserialize, Serialize};

use super::common::Link;

fn one() -> u32 {
    1
}

/// Entrada del índice de teoría.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct TheoryEntry {
    /// Tema del temario, p. ej. `"IV.7"`.
    pub topic: String,
    /// Fichero Markdown relativo a `data/teoria/`, p. ej. `"IV.7.md"`.
    pub file: String,
    pub title: String,
    #[serde(default)]
    pub summary: String,
    #[serde(default)]
    pub reading_minutes: u32,
    #[serde(default)]
    pub key_points: Vec<String>,
    #[serde(default)]
    pub sources: Vec<Link>,
    #[serde(default)]
    pub updated: Option<String>,
}

/// Fichero `teoria/index.json`.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct TheoryIndexFile {
    #[serde(default = "one")]
    pub schema_version: u32,
    #[serde(default)]
    pub updated: Option<String>,
    #[serde(default)]
    pub topics: Vec<TheoryEntry>,
}

// ───────────────────────────── Prioridad de estudio ─────────────────────────────

/// Preguntas oficiales de un tema (`prioridad-temas.json` → `official_questions`).
#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
pub struct PriorityQuestions {
    #[serde(default)]
    pub total: u32,
    #[serde(default)]
    pub recent_2023_2025: u32,
}

/// Preguntas esperadas en 2027 (`expected_questions_2027`).
#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
pub struct PriorityExpected {
    /// Ejercicio completo (1.ª parte + parte esperada del supuesto).
    #[serde(default)]
    pub exercise: f64,
}

/// Probabilidad de que salga el tema en 2027 (`probability_2027`).
#[derive(Debug, Clone, PartialEq, Default, Serialize, Deserialize)]
pub struct PriorityProbability {
    #[serde(default)]
    pub level: String,
    #[serde(default)]
    pub value: f64,
}

/// Entrada de `meta/prioridad-temas.json` (estimación no oficial; campos tolerantes).
#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct TopicPriorityEntry {
    pub topic: String,
    #[serde(default)]
    pub official_questions: PriorityQuestions,
    #[serde(default)]
    pub exam_share_pct: f64,
    #[serde(default)]
    pub expected_questions_2027: PriorityExpected,
    #[serde(default)]
    pub probability_2027: PriorityProbability,
    #[serde(default)]
    pub change_2026: Option<String>,
    #[serde(default)]
    pub study_priority: u32,
    #[serde(default)]
    pub justification: Option<String>,
}

/// Fichero opcional `meta/prioridad-temas.json`.
#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct TopicPriorityFile {
    #[serde(default = "one")]
    pub schema_version: u32,
    #[serde(default)]
    pub reviewed: Option<String>,
    #[serde(default)]
    pub topics: Vec<TopicPriorityEntry>,
}
