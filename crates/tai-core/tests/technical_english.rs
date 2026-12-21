// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
//! Módulo «Inglés técnico (AENA/ENAIRE)», fuera del temario TAI: teoría extra
//! (`get_extra_index`, `get_extra_chapter`) y aislamiento de su banco (no entra en la práctica
//! general, los simulacros, el repaso ni las estadísticas por bloque y tema; tiene estadística
//! propia).

mod common;

use common::*;
use tai_core::api::{ExamSpec, FeedbackMode, QuestionSource};
use tai_core::{ApiErrorCode, Catalog};

const BANK: &str = ENGLISH_BANK;

fn english_engine() -> (tai_core::Engine, String) {
    let catalog = Catalog::from_files(files_with_english());
    assert_eq!(catalog.report().parse_errors().count(), 0);
    let (mut engine, _) = engine_with(catalog);
    let profile = engine
        .create_profile("Inglés", "#7c3aed", None)
        .expect("perfil")
        .id;
    (engine, profile)
}

fn practice(bank_ids: &[&str], source: QuestionSource, include_cases: bool, seed: u64) -> ExamSpec {
    ExamSpec::Practice {
        blocks: vec![],
        topics: vec![],
        bank_ids: bank_ids.iter().map(|s| s.to_string()).collect(),
        include_cases,
        source,
        count: 200,
        feedback: FeedbackMode::End,
        duration_minutes: None,
        seed: Some(seed),
    }
}

fn is_english(id: &str) -> bool {
    id.starts_with(BANK)
}

#[test]
fn extra_index_and_chapters() {
    let (engine, _) = english_engine();
    let index = engine.get_extra_index("ingles-tecnico").expect("índice");
    assert_eq!(index.title, "Inglés técnico de prueba");
    assert!(index.experimental);
    assert_eq!(index.practice_bank.as_deref(), Some(BANK));
    assert_eq!(index.question_count, 8);
    // El capítulo sin fichero se descarta (con aviso).
    let ids: Vec<&str> = index.chapters.iter().map(|c| c.id.as_str()).collect();
    assert_eq!(ids, ["vocabulario", "gramatica"]);
    assert_eq!(index.chapters[0].reading_minutes, 2);
    // Sin minutos ni palabras en el índice: se calculan (mínimo 1).
    assert!(index.chapters[1].words > 0);
    assert_eq!(index.chapters[1].reading_minutes, 1);
    assert!(
        engine
            .catalog()
            .report()
            .warnings()
            .any(|i| i.path.ends_with("03-no-existe.md"))
    );

    let first = engine
        .get_extra_chapter("ingles-tecnico", "vocabulario")
        .expect("capítulo");
    assert!(first.content.contains("controlador"));
    assert_eq!((first.number, first.total), (1, 2));
    assert_eq!(first.previous, None);
    assert_eq!(first.next.as_deref(), Some("gramatica"));
    assert_eq!(first.sources.len(), 1);
    let second = engine
        .get_extra_chapter("ingles-tecnico", "gramatica")
        .expect("capítulo");
    assert_eq!(second.previous.as_deref(), Some("vocabulario"));
    assert_eq!(second.next, None);

    let err = engine
        .get_extra_chapter("ingles-tecnico", "no-existe")
        .expect_err("capítulo inexistente");
    assert_eq!(err.code(), ApiErrorCode::NotFound);
    let err = engine
        .get_extra_index("frances")
        .expect_err("módulo inexistente");
    assert_eq!(err.code(), ApiErrorCode::NotFound);
}

#[test]
fn catalog_without_extra_folder_has_no_modules() {
    let (engine, _) = engine();
    assert!(engine.catalog().extras().is_empty());
    assert!(engine.get_extra_index("ingles-tecnico").is_err());
}

#[test]
fn bank_summary_marks_the_technical_english_bank() {
    let (engine, _) = english_engine();
    let catalog = engine.get_catalog();
    for bank in &catalog.banks {
        assert_eq!(bank.technical_english, bank.id == BANK, "{}", bank.id);
    }
}

#[test]
fn general_practice_never_includes_technical_english() {
    let (mut engine, profile) = english_engine();
    for seed in 0..20 {
        // Sin filtros, solo con el banco de práctica TAI o por bloques: nunca inglés.
        for spec in [
            practice(&[], QuestionSource::All, true, seed),
            practice(&["practica-test"], QuestionSource::All, true, seed),
        ] {
            let paper = engine.start_exam(&profile, spec).expect("práctica");
            assert!(
                question_ids(&paper).iter().all(|id| !is_english(id)),
                "semilla {seed}"
            );
        }
    }
    // Con el banco de inglés expresamente: solo inglés (también los textos).
    let paper = engine
        .start_exam(&profile, practice(&[BANK], QuestionSource::All, true, 1))
        .expect("práctica de inglés");
    assert_eq!(paper.title, "Inglés técnico");
    let ids = question_ids(&paper);
    assert_eq!(ids.len(), 8);
    assert!(ids.iter().all(|id| is_english(id)));
    assert!(
        paper
            .sections
            .iter()
            .flat_map(|s| &s.questions)
            .all(|q| q.experimental)
    );
}

#[test]
fn simulacros_never_include_technical_english() {
    let (mut engine, profile) = english_engine();
    for (i, freestyle) in [false, true].into_iter().enumerate() {
        let paper = engine
            .start_exam(
                &profile,
                ExamSpec::Simulacro {
                    scheme_id: None,
                    part1_questions: Some(12),
                    include_case: true,
                    duration_minutes: None,
                    prefer_unseen: false,
                    seed: Some(i as u64),
                    feedback: FeedbackMode::End,
                    freestyle,
                },
            )
            .expect("simulacro");
        assert!(question_ids(&paper).iter().all(|id| !is_english(id)));
    }
    for number in 1..=3 {
        if let Ok(paper) = engine.start_exam(
            &profile,
            ExamSpec::Numbered {
                number,
                feedback: FeedbackMode::End,
                timed: false,
            },
        ) {
            assert!(question_ids(&paper).iter().all(|id| !is_english(id)));
        }
    }
}

#[test]
fn stats_keep_technical_english_apart_without_an_unclassified_group() {
    let (mut engine, profile) = english_engine();
    // Inglés: 8 preguntas, todas mal (entran en el repaso de su propio módulo, no en el general).
    let paper = engine
        .start_exam(&profile, practice(&[BANK], QuestionSource::All, true, 3))
        .expect("práctica de inglés");
    let result = engine
        .submit_exam(&progress_with(&paper, None, |id, _| {
            Some(wrong_letter(&engine, id))
        }))
        .expect("entrega");
    // El resultado no tiene desglose por bloque ni tema («Sin clasificar»).
    assert!(result.by_block.is_empty(), "{:?}", result.by_block);
    assert!(result.by_topic.is_empty());

    // Temario TAI: 5 preguntas del banco de práctica, todas bien.
    let tai = engine
        .start_exam(
            &profile,
            ExamSpec::Practice {
                blocks: vec![],
                topics: vec!["I.1".into()],
                bank_ids: vec![],
                include_cases: false,
                source: QuestionSource::All,
                count: 5,
                feedback: FeedbackMode::End,
                duration_minutes: None,
                seed: Some(5),
            },
        )
        .expect("práctica TAI");
    engine
        .submit_exam(&progress_with(&tai, None, |id, _| {
            correct_letter(&engine, id)
        }))
        .expect("entrega");

    let stats = engine.get_stats(&profile).expect("estadísticas");
    let english = stats
        .technical_english
        .as_ref()
        .expect("estadística de inglés técnico");
    assert_eq!(english.key, "ingles-tecnico");
    assert_eq!(english.label, "Inglés técnico");
    assert_eq!((english.total, english.wrong), (8, 8));
    // No se mezcla con lo experimental ni con los totales del temario.
    assert!(stats.experimental.is_none());
    assert_eq!((stats.correct, stats.wrong), (5, 0));
    assert!(
        stats
            .by_block
            .iter()
            .all(|b| b.key != "sin_clasificar" && b.block.is_some())
    );
    assert!(stats.by_topic.iter().all(|t| t.topic.is_some()));
    assert_eq!(stats.by_block.iter().map(|b| b.total).sum::<u32>(), 5);
    // Ni en el repaso general ni en su resumen.
    assert_eq!(stats.review_due, 0);
    let review = engine.get_review_summary(&profile).expect("repaso");
    assert_eq!((review.due, review.total_failed), (0, 0));
    assert!(review.by_block.is_empty());
    assert!(
        engine
            .start_exam(
                &profile,
                ExamSpec::Review {
                    count: 20,
                    feedback: FeedbackMode::End,
                },
            )
            .is_err()
    );
    // Sí se pueden repasar desde el módulo: práctica de su banco con las falladas.
    let failed = engine
        .start_exam(&profile, practice(&[BANK], QuestionSource::Failed, true, 9))
        .expect("falladas de inglés");
    assert_eq!(question_ids(&failed).len(), 8);
}

#[test]
fn papers_and_results_flag_sessions_of_only_technical_english() {
    let (mut engine, profile) = english_engine();
    // Solo inglés técnico (con sus textos): examen y resultado lo marcan.
    let paper = engine
        .start_exam(&profile, practice(&[BANK], QuestionSource::All, true, 11))
        .expect("práctica de inglés");
    assert!(paper.technical_english);
    assert!(paper.sections.iter().any(|s| s.part == 2));
    let result = engine
        .submit_exam(&progress_with(&paper, None, |id, _| {
            correct_letter(&engine, id)
        }))
        .expect("entrega");
    assert!(result.technical_english);
    let reread = engine
        .get_attempt_result(&result.attempt_id)
        .expect("resultado guardado");
    assert!(reread.technical_english);
    assert!(
        matches!(&reread.spec, Some(ExamSpec::Practice { bank_ids, .. }) if bank_ids == &[BANK.to_string()])
    );

    // Temario TAI (práctica y simulacro con supuesto): no lo marcan.
    let tai = engine
        .start_exam(&profile, practice(&[], QuestionSource::All, true, 12))
        .expect("práctica TAI");
    assert!(!tai.technical_english);
    let tai_result = engine
        .submit_exam(&progress_with(&tai, None, |_, _| None))
        .expect("entrega");
    assert!(!tai_result.technical_english);
}
