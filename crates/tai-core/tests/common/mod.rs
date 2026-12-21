// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
//! Utilidades compartidas por los tests de integración (fixtures sintéticos).
#![allow(dead_code)]

use std::borrow::Cow;
use std::path::{Path, PathBuf};
use std::sync::Arc;

use chrono::{DateTime, Utc};
use tai_core::api::{AnswerState, ExamPaper, Letter, ProgressPayload, SectionKind};
use tai_core::util::parse_iso;
use tai_core::{Catalog, Database, Engine, EngineOptions, FixedClock};

/// Instante fijo de los tests (mediodía UTC para que la fecha local no dependa de la zona).
pub const NOW: &str = "2026-10-11T12:00:00Z";

/// Directorio de fixtures (`tests/fixtures/data`).
pub fn fixtures_dir() -> PathBuf {
    PathBuf::from(env!("CARGO_MANIFEST_DIR"))
        .join("tests")
        .join("fixtures")
        .join("data")
}

/// Catálogo de fixtures.
pub fn catalog() -> Catalog {
    Catalog::load_dir(fixtures_dir()).expect("fixtures")
}

/// Instante de referencia.
pub fn now() -> DateTime<Utc> {
    parse_iso(NOW).expect("fecha")
}

/// Motor con fixtures, base de datos en memoria y reloj fijo.
pub fn engine() -> (Engine, Arc<FixedClock>) {
    engine_with(catalog())
}

/// Motor con un catálogo dado.
pub fn engine_with(catalog: Catalog) -> (Engine, Arc<FixedClock>) {
    let clock = Arc::new(FixedClock::new(now()));
    let db = Database::open_in_memory().expect("base de datos");
    let engine = Engine::with_options(catalog, db, EngineOptions::with_clock(clock.clone()));
    (engine, clock)
}

/// Motor con un perfil creado.
pub fn engine_with_profile() -> (Engine, Arc<FixedClock>, String) {
    let (mut engine, clock) = engine();
    let profile = engine
        .create_profile("Opositora", "#7c3aed", None)
        .expect("perfil");
    (engine, clock, profile.id)
}

/// Respuesta correcta (según el catálogo) de una pregunta.
pub fn correct_letter(engine: &Engine, question_id: &str) -> Option<Letter> {
    engine
        .catalog()
        .question(question_id)
        .and_then(|r| r.question.answer)
}

/// Una letra incorrecta para la pregunta.
pub fn wrong_letter(engine: &Engine, question_id: &str) -> Letter {
    let correct = correct_letter(engine, question_id);
    Letter::ALL
        .into_iter()
        .find(|l| Some(*l) != correct)
        .unwrap_or(Letter::A)
}

/// Progreso con las respuestas dadas por `choose` para cada pregunta del examen.
pub fn progress_with(
    paper: &ExamPaper,
    chosen_case: Option<&str>,
    mut choose: impl FnMut(&str, SectionKind) -> Option<Letter>,
) -> ProgressPayload {
    let mut answers = Vec::new();
    for section in &paper.sections {
        for q in &section.questions {
            answers.push(AnswerState {
                question_id: q.id.clone(),
                choice: choose(&q.id, section.kind),
                flagged: false,
            });
        }
    }
    ProgressPayload {
        attempt_id: paper.attempt_id.clone(),
        answers,
        chosen_case: chosen_case.map(str::to_string),
        elapsed_seconds: 600,
    }
}

/// Ids de todas las preguntas de un examen.
pub fn question_ids(paper: &ExamPaper) -> Vec<String> {
    paper
        .sections
        .iter()
        .flat_map(|s| s.questions.iter().map(|q| q.id.clone()))
        .collect()
}

// ───────────────────────────── Inglés técnico (fuera del temario) ─────────────────────────────

/// Banco de inglés técnico sintético de [`files_with_english`].
pub const ENGLISH_BANK: &str = "ingles-test";
const BANK: &str = ENGLISH_BANK;

fn english_question(id: &str, number: u32) -> serde_json::Value {
    serde_json::json!({
        "id": id,
        "number": number,
        "text": format!("In «{id}», what does *word {number}* mean?"),
        "options": ["uno", "dos", "tres", "cuatro"],
        "answer": "A",
        "annulled": false,
        "topic": null,
        "explanation": "Explicación.",
        "option_notes": null,
        "references": [],
        "tags": ["ingles-tecnico", "experimental", "vocabulario"],
        "media": [],
        "outdated": false,
        "outdated_note": null,
        "needs_review": false
    })
}

/// Banco de inglés técnico de prueba: 6 preguntas sueltas y un texto con 2.
fn english_bank() -> serde_json::Value {
    serde_json::json!({
        "schema_version": 1,
        "id": BANK,
        "kind": "practice",
        "experimental": true,
        "title": "Inglés técnico de prueba (no oficial)",
        "sections": [
            {
                "id": "p1", "part": 1, "kind": "theory", "title": "Vocabulario", "block": null,
                "statement": null, "media": [], "reserve": [],
                "questions": (1..=6).map(|n| english_question(&format!("{BANK}-p1-{n:03}"), n)).collect::<Vec<_>>()
            },
            {
                "id": "p2-s1", "part": 2, "kind": "case", "title": "Texto 1", "block": null,
                "statement": "> Read the text.", "media": [], "reserve": [],
                "questions": (1..=2).map(|n| english_question(&format!("{BANK}-p2-s1-{n:03}"), n)).collect::<Vec<_>>()
            }
        ]
    })
}

fn extra_index() -> serde_json::Value {
    serde_json::json!({
        "schema_version": 1,
        "id": "ingles-tecnico",
        "title": "Inglés técnico de prueba",
        "description": "Teoría **no oficial**.",
        "experimental": true,
        "updated": "2026-12-21",
        "practice_bank": BANK,
        "chapters": [
            {
                "id": "vocabulario", "file": "01-vocabulario.md", "title": "Vocabulario",
                "summary": "Términos.", "key_points": ["driver = controlador"],
                "sources": [{"title": "Fuente", "url": "https://example.org/"}],
                "reading_minutes": 2, "words": 300
            },
            {
                "id": "gramatica", "file": "02-gramatica.md", "title": "Gramática",
                "summary": "Pasiva.", "key_points": [], "sources": [],
                "reading_minutes": 0, "words": 0
            },
            {
                "id": "sin-fichero", "file": "03-no-existe.md", "title": "No existe",
                "summary": "", "key_points": [], "sources": []
            }
        ]
    })
}

/// Ficheros de los fixtures más el banco de inglés técnico y su teoría extra.
pub fn files_with_english() -> Vec<(String, Cow<'static, [u8]>)> {
    fn walk(dir: &Path, prefix: &str, out: &mut Vec<(String, Cow<'static, [u8]>)>) {
        for entry in std::fs::read_dir(dir).expect("dir") {
            let path = entry.expect("entrada").path();
            let name = path
                .file_name()
                .and_then(|n| n.to_str())
                .unwrap_or_default()
                .to_string();
            let rel = format!("{prefix}/{name}");
            if path.is_dir() {
                walk(&path, &rel, out);
            } else {
                out.push((rel, Cow::Owned(std::fs::read(&path).expect("fichero"))));
            }
        }
    }
    let root = fixtures_dir();
    let mut files = Vec::new();
    for sub in ["banks", "meta", "teoria"] {
        walk(&root.join(sub), sub, &mut files);
    }
    let bytes = |v: serde_json::Value| Cow::Owned(serde_json::to_vec(&v).expect("json"));
    files.push((format!("banks/practica/{BANK}.json"), bytes(english_bank())));
    files.push((
        "extra/ingles-tecnico/index.json".into(),
        bytes(extra_index()),
    ));
    files.push((
        "extra/ingles-tecnico/01-vocabulario.md".into(),
        Cow::Borrowed(b"# Vocabulario\n\n*driver* = controlador.\n".as_slice()),
    ));
    files.push((
        "extra/ingles-tecnico/02-gramatica.md".into(),
        Cow::Borrowed(b"# Gramatica\n\nLogs are rotated daily.\n".as_slice()),
    ));
    files
}
