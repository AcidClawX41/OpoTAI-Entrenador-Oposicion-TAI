// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
//! «Simulacro 2027 · experimental (no oficial)»: el examen de la convocatoria 2026 (examen
//! previsto en 2027) con su formato y sus reglas (`tai-li-2026`).
//!
//! **1.ª parte** ([`plan_2027`]):
//!
//! 1. Reparto por bloques: la media de la 1.ª parte de los
//!    [`SIMULACRO_2027_REFERENCE_EXAMS`] exámenes oficiales de ingreso libre más recientes (uno
//!    por año), ajustada al programa vigente: el peso de un bloque con temas nuevos se multiplica
//!    por `temas actuales / temas anteriores` (bloque II: 6/5 por el II.6).
//! 2. Temas nuevos o ampliados (`temario.json` → `previous.changes`): el
//!    [`SIMULACRO_2027_NEW_TOPICS_SHARE`] de las preguntas (10 de 80) sale de los bancos
//!    experimentales, repartido con peso 2 para un tema nuevo y 1 para uno ampliado (resto mayor;
//!    los empates, por el orden de `changes`). Cuentan dentro de la cuota de su bloque.
//! 3. «Probables»: el [`SIMULACRO_2027_PROBABLE_SHARE`] (4 de 80) son preguntas no oficiales de
//!    temas sin cambios (bancos experimentales), si las hay y caben en la cuota de su bloque.
//! 4. El resto, preguntas de exámenes oficiales de cada bloque, al azar entre las no vistas (si se
//!    pide) y vigentes: el azar ya reproduce la frecuencia histórica de cada tema.
//!
//! **2.ª parte**: un supuesto por cada combinación de `case_blocks` del esquema (II + III y
//! II + IV), de cualquier banco (hoy solo los hay en el banco experimental); si falta alguna, uno
//! oficial de su bloque dominante.
//!
//! Se corrige con `tai-li-2026`: sin cortes oficiales, la corrección usa los estimados por la
//! predicción de la convocatoria 2026 (los reales de 2025 como referencia).

use std::collections::{BTreeMap, HashSet};

use super::simulacro::{block_shares, case_sections, quotas, select_cases_for_sets};
use super::{BuildContext, Candidate, block_rank, candidates, rng_from};
use crate::api::{ExamMode, FeedbackMode};
use crate::catalog::Catalog;
use crate::defaults::{
    SIMULACRO_2027_NEW_TOPICS_SHARE, SIMULACRO_2027_PROBABLE_SHARE, SIMULACRO_2027_REFERENCE_EXAMS,
    SIMULACRO_2027_SCHEME,
};
use crate::error::{CoreError, CoreResult};
use crate::model::{Access, BlockId, SectionKind, TopicChangeKind};
use crate::paper::{PAPER_FORMAT_VERSION, StoredPaper, StoredQuestion, StoredSection};

/// Opciones del Simulacro 2027.
#[derive(Debug, Clone, Copy)]
pub(super) struct Options {
    pub feedback: FeedbackMode,
    pub timed: bool,
    pub prefer_unseen: bool,
    pub seed: u64,
}

/// Composición prevista de la 1.ª parte del Simulacro 2027.
#[derive(Debug, Clone, PartialEq)]
pub struct Plan2027 {
    /// Preguntas de la 1.ª parte.
    pub questions: usize,
    /// Exámenes oficiales cuyo reparto se promedia (ids de banco).
    pub reference_banks: Vec<String>,
    /// Preguntas por bloque (suman `questions`).
    pub block_quotas: Vec<(BlockId, usize)>,
    /// Preguntas experimentales por tema nuevo o ampliado.
    pub new_topic_quotas: Vec<(String, usize)>,
    /// Preguntas no oficiales «probables» de temas sin cambios.
    pub probable: usize,
}

impl Plan2027 {
    /// Preguntas reservadas a temas nuevos o ampliados.
    pub fn new_topics(&self) -> usize {
        self.new_topic_quotas.iter().map(|(_, n)| n).sum()
    }
}

/// Reparto por bloques de los exámenes oficiales de ingreso libre más recientes (uno por año).
fn reference_shares(catalog: &Catalog) -> (Vec<(BlockId, f64)>, Vec<String>) {
    let mut banks: Vec<&crate::model::Bank> = catalog
        .banks()
        .iter()
        .filter(|b| b.is_official() && b.access == Some(Access::Libre) && b.year.is_some())
        .collect();
    banks.sort_by(|a, b| b.year.cmp(&a.year).then(a.id.cmp(&b.id)));
    let mut years = HashSet::new();
    let mut counts: BTreeMap<BlockId, usize> = BTreeMap::new();
    let mut used = Vec::new();
    for bank in banks {
        if used.len() >= SIMULACRO_2027_REFERENCE_EXAMS {
            break;
        }
        if years.contains(&bank.year) {
            continue;
        }
        let mut local: BTreeMap<BlockId, usize> = BTreeMap::new();
        let mut total = 0usize;
        for section in bank
            .sections
            .iter()
            .filter(|s| s.kind == SectionKind::Theory && s.part == 1)
        {
            for q in &section.questions {
                total += 1;
                if let Some(b) = q.topic.as_deref().and_then(BlockId::from_topic) {
                    *local.entry(b).or_default() += 1;
                }
            }
        }
        let classified: usize = local.values().sum();
        if classified == 0 || classified * 2 < total {
            continue;
        }
        years.insert(bank.year);
        used.push(bank.id.clone());
        for (b, c) in local {
            *counts.entry(b).or_default() += c;
        }
    }
    let total: usize = counts.values().sum();
    if total == 0 {
        let shares = block_shares(catalog, Access::Libre).unwrap_or_default();
        return (shares, used);
    }
    (
        counts
            .into_iter()
            .map(|(b, c)| (b, c as f64 / total as f64))
            .collect(),
        used,
    )
}

/// Composición de la 1.ª parte del Simulacro 2027 con `n` preguntas.
pub fn plan_2027(catalog: &Catalog, n: usize) -> Plan2027 {
    let (mut shares, reference_banks) = reference_shares(catalog);
    let changes: Vec<(String, TopicChangeKind)> = catalog
        .temario()
        .map(|t| {
            t.changed_topics()
                .into_iter()
                .map(|c| (c.topic.clone(), c.kind))
                .collect()
        })
        .unwrap_or_default();
    // Bloques que crecen con temas nuevos: peso × temas actuales / temas anteriores.
    if let Some(temario) = catalog.temario() {
        for (block, share) in &mut shares {
            let now = temario.block(*block).map(|b| b.topics.len()).unwrap_or(0);
            let new = changes
                .iter()
                .filter(|(t, k)| {
                    *k == TopicChangeKind::Nuevo && BlockId::from_topic(t) == Some(*block)
                })
                .count();
            if new > 0 && now > new {
                *share *= now as f64 / (now - new) as f64;
            }
        }
    }
    let block_quotas = quotas(n, &shares);

    // Temas nuevos (peso 2) y ampliados (peso 1), por el método del resto mayor.
    let e_new = (n as f64 * SIMULACRO_2027_NEW_TOPICS_SHARE).round() as usize;
    let weights: Vec<f64> = changes
        .iter()
        .map(|(_, k)| {
            if *k == TopicChangeKind::Nuevo {
                2.0
            } else {
                1.0
            }
        })
        .collect();
    let wsum: f64 = weights.iter().sum();
    let mut new_topic_quotas: Vec<(String, usize)> = Vec::new();
    if wsum > 0.0 && e_new > 0 {
        let raw: Vec<f64> = weights.iter().map(|w| e_new as f64 * w / wsum).collect();
        let mut q: Vec<usize> = raw.iter().map(|x| x.floor() as usize).collect();
        let mut order: Vec<usize> = (0..raw.len()).collect();
        order.sort_by(|a, b| {
            (raw[*b] - raw[*b].floor())
                .total_cmp(&(raw[*a] - raw[*a].floor()))
                .then(a.cmp(b))
        });
        let missing = e_new.saturating_sub(q.iter().sum());
        for i in order.into_iter().take(missing) {
            q[i] += 1;
        }
        new_topic_quotas = changes
            .iter()
            .zip(q)
            .filter(|(_, n)| *n > 0)
            .map(|((t, _), n)| (t.clone(), n))
            .collect();
    }
    Plan2027 {
        questions: n,
        reference_banks,
        block_quotas,
        new_topic_quotas,
        probable: (n as f64 * SIMULACRO_2027_PROBABLE_SHARE).round() as usize,
    }
}

/// Prioridad de una candidata: vigente, no vista (si se pide) y azar.
fn priority(ctx: &BuildContext<'_>, c: &Candidate<'_>, prefer_unseen: bool) -> (bool, bool, u64) {
    (
        c.r.question.outdated,
        prefer_unseen && ctx.seen(&c.r.question.id),
        c.key,
    )
}

/// Genera el Simulacro 2027.
pub(super) fn build<'a>(ctx: &BuildContext<'a>, opts: &Options) -> CoreResult<StoredPaper> {
    let scheme = ctx
        .catalog
        .scheme(SIMULACRO_2027_SCHEME)
        .cloned()
        .ok_or_else(|| {
            CoreError::not_found(format!(
                "No existe el esquema de puntuación «{SIMULACRO_2027_SCHEME}» del Simulacro 2027."
            ))
        })?;
    if !ctx.catalog.banks().iter().any(|b| b.experimental) {
        return Err(CoreError::invalid(
            "El Simulacro 2027 necesita el banco experimental (no oficial), que no está instalado.",
        ));
    }
    let theory = scheme.theory_part().cloned();
    let n = theory.as_ref().map(|p| p.questions).unwrap_or(80).max(1) as usize;
    let plan = plan_2027(ctx.catalog, n);
    let mut rng = rng_from(opts.seed);

    let refs = ctx.catalog.all_questions().filter(|r| {
        r.section.kind == SectionKind::Theory
            && r.question.is_gradable()
            && (r.bank.is_official() || r.bank.experimental)
            // El inglés técnico no es del temario TAI.
            && !r.question.is_technical_english()
    });
    let mut pool = candidates(refs, &mut rng);
    if pool.is_empty() {
        return Err(CoreError::invalid(
            "No hay preguntas disponibles para generar el simulacro: faltan bancos de preguntas.",
        ));
    }
    pool.sort_by_key(|c| priority(ctx, c, opts.prefer_unseen));
    let mut taken = vec![false; pool.len()];
    let mut left: BTreeMap<BlockId, usize> = plan.block_quotas.iter().copied().collect();
    let mut chosen: Vec<Candidate<'a>> = Vec::with_capacity(n);
    let changed: HashSet<&str> = ctx
        .catalog
        .temario()
        .map(|t| {
            t.changed_topics()
                .into_iter()
                .map(|c| c.topic.as_str())
                .collect()
        })
        .unwrap_or_default();

    let mut take = |pred: &dyn Fn(&Candidate<'_>) -> bool,
                    limit: usize,
                    chosen: &mut Vec<Candidate<'a>>,
                    left: &mut BTreeMap<BlockId, usize>,
                    respect_quota: bool|
     -> usize {
        let mut got = 0;
        for (i, c) in pool.iter().enumerate() {
            if got >= limit || chosen.len() >= n {
                break;
            }
            if taken[i] || !pred(c) {
                continue;
            }
            let block = c.r.block();
            if respect_quota {
                match block.and_then(|b| left.get(&b)) {
                    Some(l) if *l > 0 => {}
                    _ => continue,
                }
            }
            if let Some(l) = block.and_then(|b| left.get_mut(&b)) {
                *l = l.saturating_sub(1);
            }
            taken[i] = true;
            chosen.push(*c);
            got += 1;
        }
        got
    };

    // 1. Temas nuevos o ampliados: preguntas experimentales de cada tema.
    for (topic, quota) in &plan.new_topic_quotas {
        let topic = topic.as_str();
        take(
            &|c| c.r.bank.experimental && c.r.question.topic.as_deref() == Some(topic),
            *quota,
            &mut chosen,
            &mut left,
            true,
        );
    }
    // 2. «Probables» no oficiales de temas sin cambios.
    take(
        &|c| {
            c.r.bank.experimental
                && c.r
                    .question
                    .topic
                    .as_deref()
                    .is_some_and(|t| !changed.contains(t))
        },
        plan.probable,
        &mut chosen,
        &mut left,
        true,
    );
    // 3. Oficiales de cada bloque hasta su cuota.
    for (block, _) in &plan.block_quotas {
        let quota = left.get(block).copied().unwrap_or(0);
        let block = *block;
        take(
            &|c| c.r.bank.is_official() && c.r.block() == Some(block),
            quota,
            &mut chosen,
            &mut left,
            true,
        );
    }
    // 4. Si algún bloque se queda corto: oficiales y, por último, cualquiera.
    take(
        &|c| c.r.bank.is_official(),
        n,
        &mut chosen,
        &mut left,
        false,
    );
    take(&|_| true, n, &mut chosen, &mut left, false);
    chosen.sort_by_key(|c| (block_rank(c.r.block()), c.key));

    let experimental_count = chosen.iter().filter(|c| c.r.bank.experimental).count();
    let mut sections = vec![StoredSection {
        id: "p1".to_string(),
        part: theory.as_ref().map(|p| p.part).unwrap_or(1),
        kind: SectionKind::Theory,
        title: format!(
            "1.ª parte · {}",
            theory
                .as_ref()
                .map(|p| p.title.clone())
                .unwrap_or_else(|| "Cuestionario".to_string())
        ),
        block: None,
        source_bank: None,
        source_section: None,
        questions: chosen
            .iter()
            .enumerate()
            .map(|(i, c)| StoredQuestion {
                id: c.r.question.id.clone(),
                display_number: (i + 1).to_string(),
                is_reserve: false,
            })
            .collect(),
    }];

    let mut cases_to_choose = 0;
    let mut requires_case_choice = false;
    let mut case_text = "sin supuestos disponibles".to_string();
    if let Some(part) = scheme.case_part() {
        let offered = part.cases_offered.unwrap_or(2).max(1) as usize;
        let sets = part.case_block_sets();
        let picked = select_cases_for_sets(
            ctx,
            &sets,
            offered,
            part.questions,
            opts.prefer_unseen,
            &mut rng,
            &|b| b.is_official() || (b.experimental && !b.is_technical_english()),
        );
        sections.extend(case_sections(part, &picked.cases));
        if !picked.cases.is_empty() {
            cases_to_choose = part.cases_to_choose.unwrap_or(1).max(1);
            requires_case_choice = picked.cases.len() as u32 > cases_to_choose;
            let labels: Vec<String> = picked
                .cases
                .iter()
                .map(|r| {
                    r.section
                        .case_blocks()
                        .iter()
                        .map(|b| b.as_str())
                        .collect::<Vec<_>>()
                        .join(" + ")
                })
                .collect();
            case_text = if requires_case_choice {
                format!("supuesto a elegir: {}", labels.join(" o "))
            } else {
                format!("supuesto {}", labels.join(", "))
            };
        }
    }
    let has_cases = sections.iter().any(|s| s.kind == SectionKind::Case);
    let paper_scheme = if has_cases {
        scheme.clone()
    } else {
        let theory_parts: Vec<u32> = scheme
            .parts
            .iter()
            .filter(|p| p.kind == SectionKind::Theory)
            .map(|p| p.part)
            .collect();
        scheme.restricted_to_parts(&theory_parts)
    };
    let duration_minutes = opts.timed.then_some(scheme.duration_minutes);
    let mut subtitle = vec![
        format!(
            "{} preguntas ({} oficiales y {} experimentales)",
            sections[0].questions.len(),
            sections[0].questions.len() - experimental_count,
            experimental_count
        ),
        case_text,
    ];
    subtitle.push(match duration_minutes {
        Some(m) => format!("{m} min"),
        None => "sin límite de tiempo".to_string(),
    });
    if opts.feedback == FeedbackMode::Immediate {
        subtitle.push("modo estudio".to_string());
    }

    Ok(StoredPaper {
        version: PAPER_FORMAT_VERSION,
        mode: ExamMode::Simulacro,
        title: "Simulacro 2027 · experimental (no oficial)".to_string(),
        subtitle: Some(subtitle.join(" · ")),
        scheme: paper_scheme,
        duration_minutes,
        feedback: opts.feedback,
        requires_case_choice,
        cases_to_choose,
        replace_annulled: false,
        drawn: false,
        sections,
    })
}
