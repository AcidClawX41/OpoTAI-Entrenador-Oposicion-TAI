# Historial de versiones

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y
[versionado semántico](https://semver.org/lang/es/). La versión se gestiona con
`tools/qa/version.py` (Cargo, Tauri e interfaz siempre coinciden).

© 2026 Eric Valls Gramunt · Licencia GPL-3.0-or-later.

## [2.0.0] · 2026-12-21

### Añadido
- **Convocatoria 2026** (BOE-A-2026-24839, 26/11/2026): `li-2026` con 1.103 plazas (920 de acceso
  general y 183 de discapacidad, entre ellas las 103 del cupo que quedaron desiertas en 2025) y
  `pi-2026` con 310, convocadas y sin fecha de examen. Pasa a ser la convocatoria objetivo.
- Esquemas `tai-li-2026` y `tai-pi-2026`: mismas reglas que en 2025, pero el supuesto se elige
  entre dos que combinan el bloque II con el III o con el IV. Nuevo campo opcional `case_blocks`
  en las partes de supuesto (contrato de datos, `types.ts` y validador).
- Plantillas escaneadas sin capa de texto: la canalización admite su transcripción manual
  (`transcription`), comprueba que el PDF no tiene texto y la coteja con la provisional.
- `tools/research/extract_aptos_listado.py`: notas de los aptos (sin datos personales) a partir de
  los listados de la CPS.
- Documentación de los datos de 2025 y 2026 en `docs/datos/convocatorias-2025-2026.md`.
- **Temario 2026 y teoría nueva** (BOE-A-2026-24839, anexo V literal): 34 temas, con el **II.6** (IA, uso responsable, inteligencia de negocio, OLTP y OLAP) escrito desde cero; Reglamento europeo de IA en el I.7 con el Ómnibus 2026/1744; guías CCN-STIC 800 (I.8), videoconferencia (II.2), enfoques clásicos y ágiles e integración continua (III.9) y cloud computing (IV.3). `temario.json` guarda la convocatoria anterior, los cambios y la correspondencia con promoción interna (`pi_topic`). Diez diagramas SVG nuevos.
- **Banco experimental 2027 (no oficial)**: 80 + 5 preguntas de la 1.ª parte sobre los temas
  nuevos o ampliados y 4 supuestos de 20 + 5 con el formato nuevo (dos «II + III» y dos
  «II + IV»), con diagramas, explicaciones y notas de cada opción revisadas contra el BOE.
- **Simulacro 2027 · experimental (no oficial)** (`ExamSpec` `simulacro_2027`): formato y
  corrección de `tai-li-2026`. 1.ª parte de 80 con el reparto por bloques de los exámenes
  oficiales de libre 2023-2025 ajustado al temario de 34 temas (I 19, II 17, III 23, IV 21): 66
  oficiales, 10 experimentales de los temas nuevos o ampliados (II.6 3, I.7 2, I.8 2, II.2, III.9 e
  IV.3 1) y 4 «probables»; 2.ª parte con un supuesto «II + III» y otro «II + IV». Cortes estimados
  con la predicción 2026 (los reales de 2025). La página Simulacro explica de dónde sale cada parte.
- Modelo de datos: `blocks` en los supuestos mixtos y `experimental` en los bancos no oficiales
  (contrato, `types.ts`, esquema JSON y validador); `temario.previous.changes` lo lee el núcleo.
- Insignia **«Experimental · no oficial»** en el examen, los supuestos, la revisión y los
  resultados, y «Bloques II + III» en los supuestos mixtos. `ProfileStats.experimental`: el acierto
  en preguntas experimentales va aparte y no se mezcla con el de las oficiales.
- **«Con tu nota: plaza probable / dudosa / improbable»** (`Prediction.outlook` y
  `DestinationSimulation.outlook`): puesto estimado frente a las 920 plazas de acceso general, la
  nota del último con plaza de 2025 (52,38, puesto 844) y dónde podrías elegir destino (con los
  destinos de 2024 y el aviso de que los de 2025 no se han publicado), en el panel de
  posibilidades, la calculadora y el simulador de destinos.
- **Prioridad de estudio por tema** (`meta/prioridad-temas.json`, opcional): insignia
  «Prioridad N/5» y orden por prioridad en el índice de Teoría, y «Cae ~X preguntas por examen
  (Y % en 2023-2025)» en cada tema.
- La corrección (en el examen y en la revisión) da siempre el veredicto con la respuesta correcta,
  la explicación, por qué es incorrecta la opción marcada y las notas del resto de opciones,
  aciertes o falles.
- **Preguntas probables 2027** (`opotai-probables-2027`, no oficial): 120 preguntas de los 34
  temas repartidas según las preguntas esperadas y la **prioridad de estudio** de cada tema, con
  más peso en los clásicos que más caen. El **plan de estudio** (prioridad 1-5, preguntas por hora
  de lectura y reglas prácticas) está en `docs/datos/prediccion-2027.md` §6 y §7.
- **Inglés técnico (AENA/ENAIRE) · no oficial**, fuera del temario TAI: 5 capítulos de teoría
  (`data/extra/ingles-tecnico/`: vocabulario y siglas, *false friends* y verbos frasales,
  gramática de documentación técnica, mensajes de error y RFC, y las pruebas de Aena y ENAIRE) y
  un banco de 100 preguntas (75 sueltas y 5 textos tipo supuesto con 5 cada uno), para la prueba
  de inglés técnico de Aena Técnico/a de Informática TIC (IIIJ05, 20 preguntas eliminatorias de 3
  opciones) y el inglés B2 de los titulados de Aena y ENAIRE (`docs/datos/aena-enaire.md`).
  Sección propia en la barra lateral con índice, lector de capítulos, insignia «Experimental · no
  oficial», «Practicar» y «Repasar fallos» solo con su banco. Sus preguntas no entran en la
  práctica general, Freestyle, los simulacros, el repaso ni las estadísticas por bloque y tema:
  tienen su propia estadística, «Inglés técnico».
- Teoría extra en el contrato: `data/extra/<módulo>/` con `data/schema/extra.schema.json`, los
  comandos `get_extra_index` y `get_extra_chapter`, `BankSummary.technical_english` y
  `ProfileStats.technical_english`; el validador comprueba el índice, los capítulos y la etiqueta
  del banco.
- **Auditoría antivirus de la v1.0.1**
  ([`docs/calidad/auditoria-antivirus-v1.0.1.md`](docs/calidad/auditoria-antivirus-v1.0.1.md)):
  los avisos de la 1.0.1 son falsos positivos; se explica por qué.

### Corregido
- **Imagen de perfil en la app instalada**: en Windows, el botón «Subir imagen» no abría el
  selector de ficheros. Ahora usa el diálogo nativo del sistema (`pick_avatar_image`, plugin
  oficial `tauri-plugin-dialog`) en las tres plataformas; en el navegador sigue el `<input>`.
- **Atajos de navegador dentro de la app**: F5 / Ctrl+R recargaban la interfaz (también en mitad
  de un examen), Ctrl+P abría la impresión de la página y el clic derecho mostraba el menú del
  navegador («Atrás», «Actualizar»…). En la app de escritorio se desactivan; el menú de copiar y
  pegar sigue en los campos de texto y sobre el texto seleccionado.

### Cambiado
- **Modo oscuro revisado** con capturas de todas las pantallas nuevas en tema oscuro y claro y
  contraste AA: estados de acertada y fallada, «Opción por opción» y APTO con texto de 7-10:1;
  insignias suaves del tema claro por encima de 4,5:1; figuras de los supuestos a unos 600 px y
  «Bloques II + III» en «Leer enunciado».
- **Seguridad**: `react-router-dom` y `react-router` 7.18.7 (GHSA-qhgm-jj2j-75wj y
  GHSA-2rq8-3rm6-2w8f) y dependencias Rust actualizadas; `pnpm audit --prod` sin avisos.
- **TAI-L 2025 con la plantilla definitiva** (29/10/2026): anuladas la p1-020 (B-17), que
  sustituye la reserva 1, y la reserva 2 del supuesto I. El llamamiento extraordinario pasa a la
  definitiva sin cambios.
- **Resultados reales de 2025**: 904 + 83 aptos en ingreso libre, cortes oficiales 24,00/80 y
  9,67/20 (6,00/20 en el cupo) en lugar de la estimación de ≈ 8,3/20, y el último puesto con plaza
  (844) con 52,38. Nuevo estado `resultados_publicados` y campos `cutoff.last_rank` y
  `cutoff.last_grade`. Promoción interna 2025: 18 aptos y cortes en el suelo.
- **Predicción y simulador de plaza**: para 2026 la cohorte de referencia son las notas reales de
  los 904 aptos de 2025 con sus cortes por partes (antes, la cohorte de 2024), y los cortes de
  2026 se estiman con los reales de 2025. El simulador de destinos sigue con los de 2024 mientras
  no se publiquen los de 2025, y lo dice.
- **Freestyle, simulacro a medida y numerados**: siguen con el formato oficial de 2025
  (`default_scheme` = `tai-li-2025`) y ahora usan **solo preguntas y supuestos de exámenes
  oficiales** (antes, los numerados y el Freestyle mezclaban preguntas de práctica). Con un esquema
  de 2026 en el simulacro a medida, los supuestos son oficiales del bloque dominante (III o IV) y
  el subtítulo avisa de que aún no hay supuestos oficiales mixtos.
- La calculadora empieza con el esquema de la convocatoria objetivo (`tai-li-2026`).
- La corrección de un examen completo con el esquema de otra convocatoria sin cortes oficiales
  usa la estimación de su propia convocatoria (el Simulacro 2027 siempre se corrige con la de 2026).
- `tai-li-2021-p2-s1-010` (Keras) pasa del tema III.2 al nuevo II.6.

## [1.0.1] · 2026-10-18

### Cambiado
- Resultados: cuando no se supera la 1.ª parte, el supuesto aparece como **«Sin corregir»** (cuenta 0,
  como en el examen real) y muestra la nota orientativa que le habría correspondido, en lugar de un
  0,00 que parecía un error.
- Bloque I revisado contra el BOE consolidado (263 preguntas, ninguna respuesta oficial errónea):
  24 preguntas corregidas (explicaciones de opciones desplazadas, normas derogadas el día del
  examen, desactualizadas por la Ley 4/2026 y artículos precisados); las copias de promoción
  interna, sincronizadas con las de libre.
- Instaladores: la etiqueta crea la release con sus notas, adjunta los tres sistemas y la publica sola.

## [1.0.0] · 2026-10-12

Primera versión de **OpoTAI**, entrenador de escritorio para la oposición TAI (AGE).

### Añadido
- **Simulacro Freestyle**: el examen real completo (80 preguntas + supuesto, con o sin cronómetro y
  la corrección oficial) con una batería al azar de ingreso libre y promoción interna de cualquier
  año. En «Practicar por temas», práctica libre al azar y filtro por convocatoria.
- Exámenes oficiales del TAI de las convocatorias 2015 a 2025 (examinados de 2016 a 2026; ingreso
  libre y promoción interna, incluido el llamamiento extraordinario de 2025; 16 exámenes en 17
  cuadernillos y 2.125 preguntas) con plantilla oficial (provisional en 2015), preguntas de reserva y figuras de los
  supuestos prácticos; en 2015 y 2016, 1.ª parte con bloque III o IV a elegir; 2018 libre como
  examen completo aunque sus dos ejercicios se publicaran por separado.
- Figuras de los cuadernillos escaneados recortadas a su resolución nativa y limpiadas, con
  reconstrucción vectorial (SVG) de los diagramas borrosos y transcripción en tablas.
- Teoría de los 33 temas del programa oficial vigente.
- Diagramas explicativos en la teoría (SVG estáticos generados desde Mermaid o dibujados a mano,
  sobre hoja clara y con zoom), p. ej. capas OSI frente a TCP/IP o la conexión TCP.
- Simulacros con el formato vigente (1.ª parte de 80 preguntas + 2.ª parte con un supuesto
  práctico de 20 a elegir entre dos, 120 minutos), simulacro sorpresa al abrir la app y
  simulacros numerados de composición fija. Cada parte se califica por separado con su escala y
  su mínimo oficiales.
- Dos modos para cada examen completo: **aprendizaje** (sin límite de tiempo, corrección y
  explicación en cada pregunta) y **examen real** (cronómetro con el tiempo oficial y entrega
  automática al agotarse).
- Simulador de destinos tras el examen: número de orden estimado, plazas libres a tu turno y
  destino más probable con datos reales del BOE (2019–2024), sobre un mapa 2.5D de España con las
  capitales de provincia y de comunidad autónoma.
- Privacidad: cada persona usa su nombre o un alias; los datos se guardan solo en el equipo, sin
  cuentas, servidores ni telemetría, y se pueden borrar desde la app.
- Corrección idéntica a la oficial: penalización de un tercio, blancos sin penalización, reservas
  que sustituyen anuladas y transformación de la puntuación directa a la calificación con el corte.
- Explicaciones de los fallos, repaso espaciado, estadísticas por bloque y tema, calculadora de nota.
- Estimación de la probabilidad de aprobar, de obtener plaza y de destino (grandes ciudades,
  ciudades medias o pueblos) con datos oficiales de convocatorias anteriores.
- Perfiles para estudiar en grupo (con alias y avatar propio), efectos de sonido minimalistas.
- Sección de apoyo al proyecto (PayPal, Ko-fi, GitHub Sponsors) y tarjeta «Sobre el autor».
- Control de calidad independiente del contenido (fidelidad frente a los PDF oficiales y
  contraste con las plantillas).
- Instaladores para Windows (.msi, -setup.exe y .exe portable), Linux (.deb, .rpm, .AppImage) y
  macOS Apple Silicon (.dmg).
