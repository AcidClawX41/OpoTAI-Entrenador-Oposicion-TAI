# Convocatorias 2025 y 2026: resultados reales y nueva convocatoria

> Proyecto **OpoTAI** · autor: **Eric Valls Gramunt**. Datos en
> [`data/meta/convocatorias.json`](../../data/meta/convocatorias.json) y
> [`data/meta/scoring.json`](../../data/meta/scoring.json); formato en
> [`docs/CONTRATO-DATOS.md`](../CONTRATO-DATOS.md) (secciones 2 y 3). Revisado el 21/12/2026.

## TAI-L 2025 (`li-2025`): resultados publicados el 29/10/2026

| Dato | Valor | Fuente |
|---|---|---|
| Superan el ejercicio único | 904 de acceso general + 83 del cupo (987) | [Listado general](https://sede.inap.gob.es/sites/sede/files/public/2026-10/1-TAI-L-DM-SUP_GEN_L7J51UGQT0_154AB89SD658.pdf) · [Listado cupo](https://sede.inap.gob.es/sites/sede/files/public/2026-10/1-TAI-L-DM-SUP_CRD_QD3UDYL412_154AB89SD658.pdf) |
| Corte 1.ª parte | 24,00/80 en ambos turnos (el suelo del 30 %) | [Puntuaciones mínimas](https://sede.inap.gob.es/sites/sede/files/public/2026-10/PUNTUACIONESMINIMASEJERUNICOTAIL_9YTKWZN8GR_154AB89SD658.pdf) |
| Corte 2.ª parte | **9,67/20** en acceso general; 6,00/20 en el cupo | ídem |
| Último puesto con plaza | 844 con **52,38**/100 (841–844 empatan; el 845 tiene 52,35) | listado general |
| Plazas del cupo desiertas | 103 (186 − 83), que pasan a la convocatoria 2026 | [BOE-A-2026-24839](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839) |
| Estado | `resultados_publicados`: falta la relación definitiva de aprobados, los destinos y el nombramiento | sede del INAP |

- **Plantillas definitivas** (A, B y extraordinario): escaneos sin capa de texto, transcritos en
  `tools/opotai/exam_configs/` (`transcription`) y cotejados con las provisionales. Se anulan la
  p1-020 (B-17) y la reserva 2 del supuesto I; el extraordinario no cambia. Detalle en
  [`examenes-oficiales.md`](examenes-oficiales.md).
- **Notas de los aptos** (`grades_of_aptos`): las 904 del turno general, ordenadas, sin datos
  personales. Se regeneran con
  `uv run python research/extract_aptos_listado.py <listado.pdf> --expected 904 --write li-2025`
  (desde `tools/`). El listado no publica las directas por parte, así que no hay `part_directs`:
  con la nota total no se pueden recuperar (varias combinaciones de directas dan la misma nota).
- La estimación previa de OpoTAI para la 2.ª parte (≈ 8,3/20) se quedó corta en 1,37 puntos.

## TAI-P 2025 (`pi-2025`)

18 aptos (17 + 1) para 340 plazas, cortes en el suelo (15/50 y 3,60/12, penalización 1/4). La
plantilla definitiva cambia la A-7 de «a» a «d» y anula la reserva 1 del supuesto I (ya estaba
aplicado en v1.0.1). La fase de concurso sigue abierta: `aprobados` queda en `null`.

## Convocatoria 2026 (BOE-A-2026-24839, 26/11/2026)

| | `li-2026` | `pi-2026` |
|---|---|---|
| Plazas | 1.103 = 920 + 183 (1.000 de la OEP 2026 y 103 de discapacidad desiertas en 2025) | 310 = 285 + 25 |
| Esquema | `tai-li-2026` | `tai-pi-2026` |
| Estado | `convocada`, sin fecha de examen (solicitudes del 27/11 al 29/12/2026) | `convocada`, sin fecha |

Los esquemas de 2026 repiten las reglas de 2025 salvo el supuesto, que se elige entre dos que
combinan el **bloque II con el III o con el IV**. Se representa con el campo opcional
`case_blocks` de la parte de supuesto: `[["II", "III"], ["II", "IV"]]` (en 2025,
`[["III"], ["IV"]]`). El BOE no dice cuántas preguntas de cada supuesto serán del bloque II. La
convocatoria objetivo de las predicciones pasa a ser `li-2026`.

## Predicción para 2026

- **Cohorte de referencia**: los 904 aptos reales de 2025 (turno general). Como 2025 y 2026 se
  califican igual (dos partes de 0 a 50), la nota del aspirante se calcula con los cortes reales de
  2025 y se compara con esas notas: con 52,38 sale el puesto 841.
- **Cortes de 2026**: sin cortes oficiales, se estiman con los reales de 2025 (24/80 y 9,67/20),
  con el ruido habitual; con 920 plazas generales en vez de 844 podrían bajar algo.
- **Plazas**: 920 (las del cupo desiertas no se acumulan al turno general).
- **Destinos**: siguen siendo los adjudicados en 2024 hasta que se publiquen los de 2025; la
  predicción y el simulador de destinos lo indican en sus supuestos.
