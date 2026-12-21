// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
//! Teoría extra, **fuera del temario TAI** (`data/extra/<módulo>/index.json` +
//! `data/extra/<módulo>/<capítulo>.md`, ver `docs/CONTRATO-DATOS.md` §9). Hoy, el módulo
//! «Inglés técnico (AENA/ENAIRE)», no oficial.

use serde::{Deserialize, Serialize};

use super::common::Link;

fn one() -> u32 {
    1
}

/// Capítulo del índice de un módulo extra.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct ExtraChapterEntry {
    /// Identificador estable del capítulo, p. ej. `"vocabulario"`.
    pub id: String,
    /// Fichero Markdown relativo a la carpeta del módulo, p. ej. `"01-vocabulario.md"`.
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
    pub words: u32,
}

/// Fichero `extra/<módulo>/index.json`.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct ExtraIndexFile {
    #[serde(default = "one")]
    pub schema_version: u32,
    /// Identificador del módulo (= nombre de la carpeta), p. ej. `"ingles-tecnico"`.
    pub id: String,
    pub title: String,
    #[serde(default)]
    pub description: String,
    /// Contenido de elaboración propia y no oficial.
    #[serde(default)]
    pub experimental: bool,
    #[serde(default)]
    pub updated: Option<String>,
    /// Banco de práctica asociado (`data/banks/**`), si lo hay.
    #[serde(default)]
    pub practice_bank: Option<String>,
    #[serde(default)]
    pub chapters: Vec<ExtraChapterEntry>,
}
