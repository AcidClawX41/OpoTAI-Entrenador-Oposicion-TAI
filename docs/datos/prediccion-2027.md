# Predicción del examen TAI 2027 (no oficial)

> Proyecto **OpoTAI** · autor: **Eric Valls Gramunt**. Fichero generado por
> `tools/qa/prediccion_2027.py` (no editar a mano; `--check` comprueba que está al día).
> Fecha de revisión: 21/12/2026. Datos por tema en
> [`data/meta/prioridad-temas.json`](../../data/meta/prioridad-temas.json).

**Nadie conoce las preguntas del examen de 2027.** Esto es una predicción estadística y
transparente: mide qué temas y conceptos ha preguntado más el tribunal, sobre todo en las
tres últimas convocatorias, y lo cruza con el programa de la convocatoria 2026
(BOE-A-2026-24839, 34 temas). Sirve para **ordenar el estudio**, no para dejar temas sin
estudiar: cualquier tema del programa puede salir.

## 1. Datos y método

- **Fuente**: los 17 bancos oficiales de `data/banks/oficiales/` (16 exámenes de 2015
  a 2025 de ingreso libre y promoción interna, 2125 preguntas con su reserva), cada una
  clasificada en un tema del programa de 2025 (`topic`). El programa de 2026 conserva todos
  los identificadores y añade el II.6.
- **Peso de cada examen**: 2015: ×1,0, 2016: ×1,0, 2018: ×1,0, 2019: ×1,0, 2021: ×1,5, 2023: ×3,0, 2024: ×3,0, 2025: ×3,0. Promoción interna cuenta la mitad (otro programa y menos preguntas). Así las tres
  últimas convocatorias (2023, 2024 y 2025, con el formato actual de 80 + 20) pesan más.
- **Cuota de cada tema**: en cada examen se calcula qué fracción de sus preguntas de la 1.ª
  parte es de cada tema; la media ponderada de esas fracciones, por 80, da las **preguntas
  esperadas en la 1.ª parte**. En el supuesto se hace igual con los supuestos del bloque III
  y del IV.
- **Supuesto de 2027**: combina el bloque II con el III o con el IV. El BOE no fija el
  reparto; la hipótesis es 5 de 20 preguntas del bloque II (repartidas como en la
  1.ª parte) y 15 del bloque dominante (como en sus supuestos
  históricos). El «ejercicio» suma la 1.ª parte y la media de los dos supuestos.
- **Temas nuevos y ampliados** (justificación en el §4): el II.6 recibe la media de los
  temas del bloque II, con un mínimo de 3,0 preguntas; los ampliados (I.7,
  I.8, II.2, III.9 y IV.3) se multiplican por 1,25. Después todo se
  reescala para que la 1.ª parte siga sumando 80.
- **Probabilidad**: la de que salga al menos una pregunta del tema en la 1.ª parte, con un
  modelo de Poisson (1 − e^−λ, siendo λ las preguntas esperadas). Nivel **alta** si λ ≥ 3,
  **media** si λ ≥ 1,5 y **baja** si es menor.
- **Conceptos recurrentes**: agrupaciones de palabras clave buscadas en el enunciado y las
  opciones de las preguntas de los temas indicados. Una pregunta puede contar en varios
  conceptos. «Presencia» = en cuántos de los 4 últimos exámenes de ingreso libre (2023,
  2024, 2025 y 2025 extraordinario) aparece.

### Límites (léelos)

- El tribunal cambia, y con él el estilo. Un tema con pocas preguntas puede tener muchas un
  año (el IV.1 pasó de 1 pregunta en 2023 a 17 en 2025).
- Las palabras clave son aproximadas: cuentan menciones, no la dificultad, y alguna pregunta
  cae en un concepto vecino. Los conteos sirven para comparar, no como cifras exactas.
- La clasificación por tema de las preguntas antiguas es de OpoTAI; en los exámenes de 2015
  y 2016 el programa y el formato eran distintos (por eso pesan menos).
- El reparto del supuesto entre el bloque II y el III/IV es una hipótesis: el BOE no lo fija.
- El esfuerzo de estudio se aproxima con los minutos de lectura del tema en OpoTAI; un tema
  normativo exige más memoria por página que uno técnico que ya se domina.

## 2. Preguntas por bloque

| Bloque | Oficiales (total) | 2023-2025 | 1.ª parte histórica (de 80) | 1.ª parte 2027 (de 80) | Ejercicio 2027 (de 100) |
|---|---:|---:|---:|---:|---:|
| I | 263 | 115 | 17,9 | 17,7 | 17,7 |
| II | 265 | 93 | 15,4 | 17,9 | 22,9 |
| III | 795 | 291 | 23,4 | 22,2 | 29,7 |
| IV | 802 | 296 | 23,3 | 22,2 | 29,7 |

## 3. Probabilidad por tema (programa 2026)

«Esperadas» son preguntas esperadas; «Prob.» es la probabilidad de al menos una en la 1.ª
parte; «Prio.» la prioridad de estudio (5 = máxima, §6).

| Tema | Cambio 2026 | Oficiales | 2023-2025 | Esperadas 1.ª parte | Supuesto II+III | Supuesto II+IV | % del ejercicio | Prob. | Nivel | Prio. |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|
| I.1 | — | 26 | 9 | 1,5 | 0,0 | 0,0 | 1,5 % | 79 % | media | 1 |
| I.2 | — | 23 | 12 | 1,7 | 0,0 | 0,0 | 1,7 % | 81 % | media | 2 |
| I.3 | — | 20 | 7 | 1,2 | 0,0 | 0,0 | 1,2 % | 70 % | baja | 1 |
| I.4 | — | 32 | 15 | 2,0 | 0,0 | 0,0 | 2,0 % | 87 % | media | 2 |
| I.5 | — | 28 | 14 | 1,8 | 0,0 | 0,0 | 1,8 % | 84 % | media | 1 |
| I.6 | — | 39 | 17 | 2,4 | 0,0 | 0,0 | 2,4 % | 91 % | media | 2 |
| I.7 | ampliado | 32 | 13 | 2,4 | 0,0 | 0,0 | 2,4 % | 91 % | media | 3 |
| I.8 | ampliado | 38 | 18 | 3,1 | 0,0 | 0,0 | 3,1 % | 96 % | alta | 3 |
| I.9 | — | 25 | 10 | 1,5 | 0,0 | 0,0 | 1,5 % | 78 % | media | 1 |
| II.1 | — | 46 | 14 | 2,3 | 0,7 | 0,7 | 3,0 % | 90 % | media | 4 |
| II.2 | ampliado | 50 | 16 | 3,5 | 1,0 | 1,0 | 4,5 % | 97 % | alta | 5 |
| II.3 | — | 61 | 24 | 3,1 | 0,9 | 0,9 | 4,0 % | 96 % | alta | 5 |
| II.4 | — | 77 | 24 | 4,1 | 1,1 | 1,1 | 5,2 % | 98 % | alta | 5 |
| II.5 | — | 30 | 15 | 2,0 | 0,5 | 0,5 | 2,5 % | 86 % | media | 2 |
| II.6 | nuevo | 1 | 0 | 2,9 | 0,8 | 0,8 | 3,7 % | 94 % | media | 5 |
| III.1 | — | 77 | 21 | 2,7 | 0,6 | 0,0 | 3,0 % | 93 % | media | 3 |
| III.2 | — | 61 | 13 | 1,9 | 0,4 | 0,0 | 2,1 % | 84 % | media | 2 |
| III.3 | — | 117 | 43 | 3,0 | 2,1 | 0,0 | 4,1 % | 95 % | alta | 5 |
| III.4 | — | 80 | 29 | 2,7 | 1,2 | 0,0 | 3,3 % | 93 % | media | 4 |
| III.5 | — | 108 | 45 | 2,5 | 2,6 | 0,0 | 3,8 % | 92 % | media | 5 |
| III.6 | — | 53 | 27 | 1,8 | 1,1 | 0,0 | 2,4 % | 83 % | media | 3 |
| III.7 | — | 161 | 43 | 2,8 | 3,5 | 0,0 | 4,6 % | 94 % | media | 5 |
| III.8 | — | 64 | 32 | 2,1 | 1,4 | 0,0 | 2,8 % | 88 % | media | 3 |
| III.9 | ampliado | 74 | 38 | 2,8 | 1,9 | 0,0 | 3,8 % | 94 % | media | 4 |
| IV.1 | — | 125 | 22 | 1,5 | 0,0 | 2,4 | 2,7 % | 78 % | media | 2 |
| IV.2 | — | 81 | 30 | 1,9 | 0,0 | 1,8 | 2,9 % | 86 % | media | 3 |
| IV.3 | ampliado | 70 | 29 | 2,6 | 0,0 | 1,3 | 3,3 % | 93 % | media | 4 |
| IV.4 | — | 95 | 47 | 1,6 | 0,0 | 3,2 | 3,2 % | 79 % | media | 4 |
| IV.5 | — | 89 | 33 | 2,9 | 0,0 | 1,3 | 3,6 % | 95 % | media | 4 |
| IV.6 | — | 60 | 21 | 2,4 | 0,0 | 0,5 | 2,6 % | 90 % | media | 3 |
| IV.7 | — | 126 | 42 | 3,4 | 0,0 | 2,0 | 4,5 % | 97 % | alta | 5 |
| IV.8 | — | 54 | 20 | 1,8 | 0,0 | 0,7 | 2,1 % | 83 % | media | 1 |
| IV.9 | — | 75 | 36 | 2,3 | 0,0 | 1,7 | 3,2 % | 90 % | media | 3 |
| IV.10 | — | 27 | 16 | 1,7 | 0,0 | 0,1 | 1,7 % | 82 % | media | 1 |

### Preguntas oficiales por tema y año

| Tema | 2015 | 2016 | 2018 | 2019 | 2021 | 2023 | 2024 | 2025 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| I.1 | 4 | 6 | 2 | 2 | 3 | 2 | 3 | 4 | 26 |
| I.2 | 1 | 2 | 3 | 3 | 2 | 3 | 4 | 5 | 23 |
| I.3 | 3 | 0 | 3 | 4 | 3 | 1 | 2 | 4 | 20 |
| I.4 | 0 | 3 | 5 | 5 | 4 | 5 | 3 | 7 | 32 |
| I.5 | 2 | 2 | 2 | 3 | 5 | 4 | 2 | 8 | 28 |
| I.6 | 4 | 4 | 4 | 4 | 6 | 4 | 5 | 8 | 39 |
| I.7 | 8 | 0 | 2 | 3 | 6 | 4 | 4 | 5 | 32 |
| I.8 | 3 | 2 | 4 | 5 | 6 | 4 | 3 | 11 | 38 |
| I.9 | 5 | 3 | 2 | 3 | 2 | 2 | 3 | 5 | 25 |
| II.1 | 9 | 7 | 7 | 5 | 4 | 4 | 6 | 4 | 46 |
| II.2 | 9 | 7 | 6 | 5 | 7 | 4 | 5 | 7 | 50 |
| II.3 | 7 | 7 | 10 | 7 | 6 | 6 | 5 | 13 | 61 |
| II.4 | 18 | 8 | 11 | 11 | 5 | 7 | 6 | 11 | 77 |
| II.5 | 4 | 2 | 4 | 3 | 2 | 6 | 3 | 6 | 30 |
| II.6 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| III.1 | 20 | 6 | 9 | 13 | 8 | 3 | 9 | 9 | 77 |
| III.2 | 19 | 8 | 9 | 5 | 7 | 4 | 4 | 5 | 61 |
| III.3 | 23 | 14 | 13 | 14 | 10 | 9 | 12 | 22 | 117 |
| III.4 | 13 | 7 | 11 | 11 | 9 | 13 | 7 | 9 | 80 |
| III.5 | 15 | 20 | 5 | 15 | 8 | 13 | 13 | 19 | 108 |
| III.6 | 9 | 3 | 4 | 7 | 3 | 6 | 9 | 12 | 53 |
| III.7 | 22 | 29 | 23 | 22 | 22 | 14 | 10 | 19 | 161 |
| III.8 | 10 | 4 | 9 | 3 | 6 | 9 | 10 | 13 | 64 |
| III.9 | 6 | 6 | 9 | 7 | 8 | 9 | 10 | 19 | 74 |
| IV.1 | 18 | 27 | 28 | 21 | 9 | 1 | 4 | 17 | 125 |
| IV.2 | 12 | 5 | 12 | 12 | 10 | 8 | 7 | 15 | 81 |
| IV.3 | 10 | 7 | 5 | 12 | 7 | 8 | 8 | 13 | 70 |
| IV.4 | 15 | 6 | 8 | 9 | 10 | 16 | 11 | 20 | 95 |
| IV.5 | 18 | 11 | 10 | 8 | 9 | 6 | 14 | 13 | 89 |
| IV.6 | 12 | 8 | 6 | 7 | 6 | 6 | 7 | 8 | 60 |
| IV.7 | 26 | 18 | 14 | 14 | 12 | 11 | 14 | 17 | 126 |
| IV.8 | 14 | 4 | 6 | 6 | 4 | 7 | 7 | 6 | 54 |
| IV.9 | 9 | 7 | 6 | 8 | 9 | 15 | 6 | 15 | 75 |
| IV.10 | 5 | 2 | 0 | 3 | 1 | 6 | 4 | 6 | 27 |

Los años agrupan ingreso libre y promoción interna (2025 incluye el ordinario y el
extraordinario de ingreso libre). El II.6 es nuevo: su única pregunta es antigua y se reclasificó en él, así que su
previsión no sale de su histórico, sino del ajuste del §1.

## 4. ¿Sale lo nuevo el primer año? El histórico dice que sí

Contenido que entró en el programa o en la normativa y preguntas oficiales que lo citan
expresamente, por año:

| Novedad | Entrada | Preguntas por año | Primer examen que lo pregunta |
|---|---|---|---|
| Igualdad LGTBI (Ley 4/2023) | Se añadió al tema I.5 en el programa de la convocatoria 2024. | 2024: 1, 2025: 2 | 2024 |
| ENS de 2022 (RD 311/2022) | Nuevo ENS publicado en mayo de 2022. | 2023: 1, 2025: 6 | 2023 |
| Reglamento de actuación electrónica (RD 203/2021) | Real Decreto de 30 de marzo de 2021. | 2024: 1, 2025: 3 | 2024 |
| Ley 6/2020 de servicios de confianza | Publicada en noviembre de 2020. | 2023: 2, 2025: 1 | 2023 |
| LOPDGDD (LO 3/2018) | Publicada en diciembre de 2018. | 2019: 1, 2021: 3, 2023: 4, 2024: 1, 2025: 5 | 2019 |
| RGPD (aplicable desde 25/05/2018) | Aplicable desde mayo de 2018. | 2018: 2, 2019: 2, 2021: 1, 2024: 3 | 2018 |
| Leyes 39/2015 y 40/2015 | Publicadas en octubre de 2015. | 2016: 2, 2019: 5, 2021: 2, 2024: 3 | 2016 |

Los años son los de la convocatoria (la de 2025 se examinó en 2026). En casi todos los casos
la novedad se preguntó en la **primera o la segunda convocatoria** posterior (el RD 203/2021,
en la tercera) y, una vez dentro, se siguió preguntando. Por eso se da más peso a los temas
ampliados y un mínimo de preguntas al II.6. Además, el formato nuevo del supuesto (bloque II
con el III o el IV) hace del II.6 (datos, IA e inteligencia de negocio) un candidato natural
para el supuesto. El banco experimental de OpoTAI (`opotai-experimental-2027`) cubre a fondo estas
novedades; el de preguntas probables (`opotai-probables-2027`) se centra en lo clásico.

## 5. Conceptos más probables

Ordenados por frecuencia ponderada (el mismo peso por año que los temas). «Presencia» es en
cuántos de los 4 últimos exámenes de ingreso libre ha salido.

| # | Concepto | Temas | Preguntas (total) | 2023-2025 | Exámenes con él (de 17) | Presencia (de 4) | Frecuencia ponderada |
|---:|---|---|---:|---:|---:|---:|---:|
| 1 | Criptografía: simétrica, asimétrica, hash y firma digital | IV.5, IV.9, I.6 | 105 | 45 | 17 | 4 | 166,2 |
| 2 | Protocolos de aplicación (DNS, HTTP y códigos, FTP, SSH) | IV.7, IV.8 | 114 | 38 | 17 | 4 | 160,5 |
| 3 | Comandos y sistema de ficheros de Linux/Unix | II.4, IV.1 | 133 | 22 | 17 | 4 | 154,2 |
| 4 | HTML, CSS y JavaScript | III.7 | 102 | 31 | 17 | 4 | 147,8 |
| 5 | Direccionamiento IP, subredes, máscaras e IPv6 | IV.7 | 86 | 27 | 17 | 4 | 123,2 |
| 6 | Windows: administración, PowerShell, NTFS, registro, Active Directory | II.4, IV.1, IV.4 | 67 | 26 | 16 | 4 | 107,0 |
| 7 | SQL: DDL, DCL, vistas, disparadores y procedimientos | III.3 | 65 | 31 | 17 | 4 | 106,2 |
| 8 | POO: herencia, polimorfismo, encapsulación, sobrecarga | III.4 | 62 | 25 | 17 | 4 | 97,0 |
| 9 | Java EE / Jakarta EE (servlets, JSP/JSF, JPA, EJB, CDI) | III.5 | 54 | 29 | 15 | 4 | 96,0 |
| 10 | TCP, UDP y puertos | IV.7, IV.8, IV.3, IV.9 | 62 | 22 | 15 | 4 | 93,8 |
| 11 | Amenazas y malware (ransomware, phishing, DoS) | IV.5, IV.9 | 49 | 29 | 15 | 4 | 90,8 |
| 12 | .NET (CLR, C#, ASP.NET, Entity Framework) | III.5 | 52 | 22 | 16 | 4 | 86,2 |
| 13 | Administración Linux: usuarios, permisos, servicios y arranque | IV.1 | 77 | 10 | 15 | 3 | 86,0 |
| 14 | Servicios web: SOAP, WSDL, REST, JSON, API | III.6, III.7 | 48 | 23 | 16 | 4 | 80,2 |
| 15 | Modelo entidad-relación: cardinalidades, claves y entidades débiles | III.1 | 65 | 18 | 16 | 4 | 79,2 |
| 16 | CCN-CERT, CCN-STIC y herramientas del CCN | I.8, IV.5, IV.9 | 42 | 21 | 16 | 4 | 70,8 |
| 17 | SQL: SELECT, JOIN, GROUP BY / HAVING y subconsultas | III.3 | 52 | 13 | 16 | 3 | 69,5 |
| 18 | TLS/SSL y HTTPS | IV.8, IV.9, IV.5 | 39 | 17 | 15 | 4 | 62,2 |
| 19 | Control de versiones (Git) y repositorios | III.9 | 34 | 18 | 14 | 4 | 62,0 |
| 20 | Redes inalámbricas y móviles (Wi-Fi 802.11, 4G/5G) | IV.6, IV.10, IV.9 | 41 | 16 | 15 | 4 | 61,5 |
| 21 | Redes locales: Ethernet 802.3, CSMA/CD, topologías y dispositivos | IV.10, IV.6 | 33 | 18 | 14 | 4 | 61,5 |
| 22 | Modelo OSI: capas y funciones | IV.7, IV.6, IV.10 | 41 | 18 | 16 | 4 | 61,0 |
| 23 | Accesibilidad: WCAG, niveles de conformidad, RD 1112/2018, UNE-EN 301549 | III.8 | 40 | 15 | 17 | 4 | 60,8 |
| 24 | Frameworks y técnicas web (AJAX, Angular, React, cookies) | III.7 | 40 | 9 | 13 | 3 | 58,2 |
| 25 | Seguridad perimetral: cortafuegos, DMZ, IDS/IPS, proxy | IV.9 | 34 | 16 | 14 | 4 | 58,0 |
| 26 | Correo electrónico: SMTP, POP3, IMAP, MIME y seguridad (SPF, DKIM, DMARC) | IV.3, IV.8 | 40 | 14 | 16 | 4 | 57,2 |
| 27 | UML: diagramas y relaciones | III.4, III.9 | 34 | 15 | 15 | 4 | 56,2 |
| 28 | Pruebas e integración continua (CI/CD, Jenkins) | III.9 | 28 | 16 | 12 | 4 | 55,2 |
| 29 | Copias de seguridad (completa, incremental, diferencial, 3-2-1) | IV.2 | 32 | 16 | 14 | 4 | 54,5 |
| 30 | Contenedores y microservicios (Docker, Kubernetes) | IV.3, III.6 | 28 | 16 | 12 | 4 | 53,8 |
| 31 | NoSQL (clave-valor, documentales, columnares, grafos) y CAP | II.5 | 26 | 14 | 11 | 4 | 52,5 |
| 32 | Programación: tipos, operadores, recursividad, paso de parámetros | III.2 | 39 | 9 | 16 | 3 | 51,8 |
| 33 | Sistemas operativos móviles (Android, iOS) | II.4 | 31 | 14 | 14 | 4 | 51,5 |
| 34 | Estructuras de datos (pilas, colas, árboles, grafos, hash) | II.3 | 30 | 13 | 16 | 4 | 46,8 |
| 35 | Gestión de red: SNMP, VLAN, DHCP, LDAP y monitorización | IV.4 | 30 | 12 | 15 | 4 | 44,8 |
| 36 | Patrones de diseño (GoF, MVC) | III.4, III.5, III.6, III.7 | 29 | 9 | 16 | 4 | 42,8 |
| 37 | XML y derivados (DTD, XSD, XSLT, XPath) | III.7 | 29 | 10 | 12 | 3 | 42,5 |
| 38 | Almacenamiento en red y virtualización (NAS, SAN, hipervisores) | IV.2 | 22 | 11 | 11 | 4 | 41,2 |
| 39 | Sistemas operativos: procesos, planificación, memoria e interbloqueo | II.4 | 25 | 10 | 14 | 4 | 39,5 |
| 40 | Firma electrónica, certificados y servicios de confianza (eIDAS, Ley 6/2020) | I.6 | 24 | 10 | 16 | 4 | 37,5 |
| 41 | ENS: categorías, dimensiones, principios y medidas | I.8, IV.5, IV.9 | 20 | 12 | 13 | 4 | 37,2 |
| 42 | CPU, memoria y arquitectura (caché, RAM, buses) | II.1 | 25 | 8 | 15 | 3 | 35,2 |
| 43 | Cortes Generales: Congreso y Senado | I.2 | 15 | 9 | 8 | 4 | 34,0 |
| 44 | Almacenamiento (SSD, discos, ópticos, cintas) | II.2 | 20 | 8 | 13 | 4 | 33,2 |
| 45 | Interfaces y conectividad de periféricos (USB, HDMI, Thunderbolt, Bluetooth) | II.2 | 20 | 6 | 12 | 3 | 31,2 |
| 46 | Igualdad (LO 3/2007) y violencia de género (LO 1/2004) | I.5 | 19 | 9 | 14 | 3 | 30,8 |
| 47 | Cliente/servidor y arquitecturas multicapa | III.6 | 18 | 9 | 12 | 3 | 30,5 |
| 48 | VPN e IPsec | IV.9 | 17 | 10 | 10 | 3 | 30,5 |
| 49 | Metodologías: Métrica v3, ciclo de vida, ágiles (Scrum, Kanban, XP) | III.9 | 16 | 8 | 10 | 4 | 29,8 |
| 50 | Medios de transmisión (fibra, par trenzado, inalámbrico) | IV.6, IV.10 | 20 | 7 | 11 | 2 | 27,5 |
| 51 | Formatos de ficheros e información (imagen, audio, documentos) | II.3 | 17 | 9 | 12 | 3 | 27,2 |
| 52 | Derechos digitales (Título X LOPDGDD) | I.7 | 14 | 10 | 9 | 3 | 26,0 |
| 53 | Sistemas de numeración y conversiones (binario, octal, hexadecimal) | II.1, II.3 | 17 | 5 | 10 | 2 | 24,2 |
| 54 | Transparencia y buen gobierno (Ley 19/2013) | I.4 | 16 | 7 | 14 | 4 | 24,2 |
| 55 | Servicios comunes: Cl@ve, PAGe, Carpeta, SIR, Notific@, @firma, Red SARA | I.9, I.8 | 14 | 5 | 8 | 3 | 23,5 |
| 56 | RAID | IV.2, II.2 | 17 | 3 | 11 | 3 | 23,0 |
| 57 | Tribunal Constitucional: composición y recursos | I.2 | 12 | 5 | 8 | 3 | 22,5 |
| 58 | Normalización y formas normales | III.1 | 18 | 4 | 9 | 1 | 22,0 |
| 59 | CE: estructura, títulos, reforma y principios | I.1 | 9 | 6 | 7 | 4 | 21,5 |
| 60 | Algoritmos de ordenación y búsqueda, complejidad | II.3 | 16 | 4 | 11 | 3 | 21,2 |
| 61 | ENI y Normas Técnicas de Interoperabilidad | I.8, I.9 | 13 | 5 | 10 | 3 | 21,2 |
| 62 | Ley 39/2015: registros, notificaciones, interesados y representación | I.8 | 12 | 7 | 9 | 3 | 21,0 |
| 63 | Gobierno: composición y Ley 50/1997 | I.3 | 10 | 5 | 7 | 4 | 20,5 |
| 64 | Seguridad en el desarrollo (OWASP, inyección, XSS) | III.8, IV.9, IV.5 | 10 | 6 | 9 | 3 | 19,2 |
| 65 | Ley 40/2015: sede, actuación automatizada, órganos y convenios | I.8, I.9 | 12 | 4 | 8 | 3 | 18,5 |
| 66 | Impresión, visualización y digitalización (ppp, resolución, tecnologías) | II.2 | 13 | 4 | 8 | 2 | 18,0 |
| 67 | Agenda digital / España Digital / sociedad de la información | I.6 | 10 | 5 | 10 | 3 | 16,8 |
| 68 | Gobierno: moción de censura, cuestión de confianza, cese | I.3 | 8 | 4 | 6 | 3 | 16,5 |
| 69 | Protección de datos: derechos del interesado y plazos | I.7 | 12 | 4 | 11 | 2 | 16,0 |
| 70 | Seguridad física y CPD (SAI, TIER) | IV.5 | 12 | 4 | 8 | 1 | 15,5 |
| 71 | Discapacidad y dependencia | I.5 | 9 | 5 | 9 | 2 | 14,2 |
| 72 | CE: la Corona, funciones del Rey y refrendo | I.1 | 7 | 3 | 7 | 3 | 13,5 |
| 73 | IA, aprendizaje automático y BI (OLAP, almacenes de datos) | II.6, II.3, II.5, III.1, IV.2 | 11 | 2 | 7 | 1 | 13,2 |
| 74 | Protección de datos: DPD, AEPD, responsable, encargado, brechas | I.7 | 13 | 3 | 10 | 1 | 13,2 |
| 75 | SGBD: ACID, transacciones, arquitectura ANSI/SPARC | II.5 | 8 | 3 | 6 | 1 | 13,2 |
| 76 | Codificación de caracteres y unidades de información | II.1, II.3 | 12 | 2 | 7 | 0 | 12,0 |
| 77 | RD 203/2021 (Reglamento de actuación por medios electrónicos) | I.8, I.9 | 4 | 4 | 3 | 3 | 12,0 |
| 78 | Protección de datos: principios, ámbito y licitud | I.7 | 7 | 4 | 6 | 2 | 11,5 |
| 79 | DNI electrónico | I.6 | 8 | 2 | 6 | 1 | 11,2 |
| 80 | Defensor del Pueblo | I.2 | 4 | 3 | 4 | 3 | 10,0 |
| 81 | Ley 39/2015: plazos, términos y silencio administrativo | I.8 | 5 | 3 | 5 | 2 | 10,0 |
| 82 | Agenda 2030 y ODS | I.4, I.5, I.6 | 7 | 3 | 7 | 1 | 9,8 |
| 83 | Usabilidad y diseño universal | III.8 | 5 | 4 | 5 | 2 | 9,5 |
| 84 | CE: derechos fundamentales, garantías y amparo | I.1 | 5 | 2 | 4 | 1 | 9,0 |
| 85 | CE: suspensión de derechos y estados de alarma, excepción y sitio | I.1 | 3 | 2 | 3 | 2 | 7,0 |
| 86 | Cloud computing (IaaS, PaaS, SaaS) | IV.3, IV.2, III.6 | 5 | 2 | 5 | 1 | 7,0 |
| 87 | TREBEP: derechos, permisos, deberes y régimen disciplinario | I.4 | 5 | 2 | 5 | 1 | 7,0 |
| 88 | Incompatibilidades del personal (Ley 53/1984) | I.4 | 3 | 2 | 3 | 2 | 6,5 |
| 89 | Igualdad LGTBI (Ley 4/2023) | I.5 | 3 | 3 | 3 | 1 | 6,0 |
| 90 | TREBEP: clases de personal y situaciones administrativas | I.4 | 4 | 1 | 4 | 1 | 6,0 |
| 91 | Gobierno abierto | I.4 | 3 | 2 | 3 | 1 | 5,5 |
| 92 | LOPDGDD: infracciones, sanciones y prescripción | I.7 | 4 | 0 | 3 | 0 | 4,2 |

**Los imprescindibles** (han salido en los 4 últimos exámenes de ingreso libre): Criptografía: simétrica, asimétrica, hash y firma digital; Protocolos de aplicación (DNS, HTTP y códigos, FTP, SSH); Comandos y sistema de ficheros de Linux/Unix; HTML, CSS y JavaScript; Direccionamiento IP, subredes, máscaras e IPv6; Windows: administración, PowerShell, NTFS, registro, Active Directory; SQL: DDL, DCL, vistas, disparadores y procedimientos; POO: herencia, polimorfismo, encapsulación, sobrecarga; Java EE / Jakarta EE (servlets, JSP/JSF, JPA, EJB, CDI); TCP, UDP y puertos; Amenazas y malware (ransomware, phishing, DoS); .NET (CLR, C#, ASP.NET, Entity Framework); Servicios web: SOAP, WSDL, REST, JSON, API; Modelo entidad-relación: cardinalidades, claves y entidades débiles; CCN-CERT, CCN-STIC y herramientas del CCN.

## 6. Plan de estudio recomendado

La prioridad (1-5) combina las preguntas esperadas en el ejercicio completo (60 %) y el
**rendimiento**: preguntas esperadas por hora de lectura del tema en OpoTAI (40 %). Se reparte
en quintiles (los 7 primeros temas, prioridad 5; los 6 últimos, 1); el tema nuevo sube un
punto y los ampliados tienen al menos prioridad 3 (lo nuevo se pregunta el primer año, §4).
La tabla ordena los temas por **rendimiento** (preguntas que rinde cada hora de estudio), de
más a menos:

| Orden | Tema | Prio. | Esperadas (ejercicio) | Lectura (min) | Preguntas por hora | Por qué |
|---:|---|---:|---:|---:|---:|---|
| 1 | IV.7 | 5 | 4,5 | 26 | 10,28 | ≈4,5 preguntas esperadas en el ejercicio (4,5 %); 10,28 por hora de lectura; 42 de sus 126 preguntas oficiales son de 2023-2025. |
| 2 | III.7 | 5 | 4,6 | 31 | 8,88 | ≈4,6 preguntas esperadas en el ejercicio (4,6 %); 8,88 por hora de lectura; 43 de sus 161 preguntas oficiales son de 2023-2025. |
| 3 | III.5 | 5 | 3,8 | 27 | 8,45 | ≈3,8 preguntas esperadas en el ejercicio (3,8 %); 8,45 por hora de lectura; 45 de sus 108 preguntas oficiales son de 2023-2025. |
| 4 | III.3 | 5 | 4,1 | 32 | 7,70 | ≈4,1 preguntas esperadas en el ejercicio (4,1 %); 7,70 por hora de lectura; 43 de sus 117 preguntas oficiales son de 2023-2025. |
| 5 | II.3 | 5 | 4,0 | 32 | 7,50 | ≈4,0 preguntas esperadas en el ejercicio (4,0 %); 7,50 por hora de lectura; 24 de sus 61 preguntas oficiales son de 2023-2025. |
| 6 | II.2 | 5 | 4,5 | 40 | 6,74 | ≈4,5 preguntas esperadas en el ejercicio (4,5 %); 6,74 por hora de lectura; ampliado en 2026: lo nuevo suele preguntarse el primer año; 16 de sus 50 preguntas oficiales son de 2023-2025. |
| 7 | III.4 | 4 | 3,3 | 30 | 6,54 | ≈3,3 preguntas esperadas en el ejercicio (3,3 %); 6,54 por hora de lectura; 29 de sus 80 preguntas oficiales son de 2023-2025. |
| 8 | IV.4 | 4 | 3,2 | 29 | 6,53 | ≈3,2 preguntas esperadas en el ejercicio (3,2 %); 6,53 por hora de lectura; 47 de sus 95 preguntas oficiales son de 2023-2025. |
| 9 | IV.6 | 3 | 2,6 | 25 | 6,25 | ≈2,6 preguntas esperadas en el ejercicio (2,6 %); 6,25 por hora de lectura; 21 de sus 60 preguntas oficiales son de 2023-2025. |
| 10 | III.9 | 4 | 3,8 | 38 | 5,93 | ≈3,8 preguntas esperadas en el ejercicio (3,8 %); 5,93 por hora de lectura; ampliado en 2026: lo nuevo suele preguntarse el primer año; 38 de sus 74 preguntas oficiales son de 2023-2025. |
| 11 | IV.5 | 4 | 3,6 | 38 | 5,61 | ≈3,6 preguntas esperadas en el ejercicio (3,6 %); 5,61 por hora de lectura; 33 de sus 89 preguntas oficiales son de 2023-2025. |
| 12 | III.6 | 3 | 2,4 | 26 | 5,42 | ≈2,4 preguntas esperadas en el ejercicio (2,4 %); 5,42 por hora de lectura; 27 de sus 53 preguntas oficiales son de 2023-2025. |
| 13 | II.1 | 4 | 3,0 | 35 | 5,15 | ≈3,0 preguntas esperadas en el ejercicio (3,0 %); 5,15 por hora de lectura; 14 de sus 46 preguntas oficiales son de 2023-2025. |
| 14 | II.4 | 5 | 5,2 | 61 | 5,10 | ≈5,2 preguntas esperadas en el ejercicio (5,2 %); 5,10 por hora de lectura; 24 de sus 77 preguntas oficiales son de 2023-2025. |
| 15 | III.8 | 3 | 2,8 | 36 | 4,70 | ≈2,8 preguntas esperadas en el ejercicio (2,8 %); 4,70 por hora de lectura; 32 de sus 64 preguntas oficiales son de 2023-2025. |
| 16 | IV.3 | 4 | 3,3 | 43 | 4,56 | ≈3,3 preguntas esperadas en el ejercicio (3,3 %); 4,56 por hora de lectura; ampliado en 2026: lo nuevo suele preguntarse el primer año; 29 de sus 70 preguntas oficiales son de 2023-2025. |
| 17 | II.6 | 5 | 3,7 | 49 | 4,48 | ≈3,7 preguntas esperadas en el ejercicio (3,7 %); 4,48 por hora de lectura; tema nuevo en 2026 (una sola pregunta antigua reclasificada): se le supone al menos la media de su bloque. |
| 18 | IV.2 | 3 | 2,9 | 39 | 4,40 | ≈2,9 preguntas esperadas en el ejercicio (2,9 %); 4,40 por hora de lectura; 30 de sus 81 preguntas oficiales son de 2023-2025. |
| 19 | III.1 | 3 | 3,0 | 41 | 4,36 | ≈3,0 preguntas esperadas en el ejercicio (3,0 %); 4,36 por hora de lectura; 21 de sus 77 preguntas oficiales son de 2023-2025. |
| 20 | III.2 | 2 | 2,1 | 35 | 3,57 | ≈2,1 preguntas esperadas en el ejercicio (2,1 %); 3,57 por hora de lectura; 13 de sus 61 preguntas oficiales son de 2023-2025. |
| 21 | IV.1 | 2 | 2,7 | 53 | 3,09 | ≈2,7 preguntas esperadas en el ejercicio (2,7 %); 3,09 por hora de lectura; 22 de sus 125 preguntas oficiales son de 2023-2025. |
| 22 | I.6 | 2 | 2,4 | 47 | 3,08 | ≈2,4 preguntas esperadas en el ejercicio (2,4 %); 3,08 por hora de lectura; 17 de sus 39 preguntas oficiales son de 2023-2025. |
| 23 | IV.9 | 3 | 3,2 | 65 | 2,92 | ≈3,2 preguntas esperadas en el ejercicio (3,2 %); 2,92 por hora de lectura; 36 de sus 75 preguntas oficiales son de 2023-2025. |
| 24 | I.2 | 2 | 1,7 | 37 | 2,71 | ≈1,7 preguntas esperadas en el ejercicio (1,7 %); 2,71 por hora de lectura; 12 de sus 23 preguntas oficiales son de 2023-2025. |
| 25 | I.4 | 2 | 2,0 | 49 | 2,50 | ≈2,0 preguntas esperadas en el ejercicio (2,0 %); 2,50 por hora de lectura; 15 de sus 32 preguntas oficiales son de 2023-2025. |
| 26 | I.3 | 1 | 1,2 | 30 | 2,43 | ≈1,2 preguntas esperadas en el ejercicio (1,2 %); 2,43 por hora de lectura; 7 de sus 20 preguntas oficiales son de 2023-2025. |
| 27 | I.7 | 3 | 2,4 | 60 | 2,37 | ≈2,4 preguntas esperadas en el ejercicio (2,4 %); 2,37 por hora de lectura; ampliado en 2026: lo nuevo suele preguntarse el primer año; 13 de sus 32 preguntas oficiales son de 2023-2025. |
| 28 | I.8 | 3 | 3,1 | 85 | 2,21 | ≈3,1 preguntas esperadas en el ejercicio (3,1 %); 2,21 por hora de lectura; ampliado en 2026: lo nuevo suele preguntarse el primer año; 18 de sus 38 preguntas oficiales son de 2023-2025. |
| 29 | I.1 | 1 | 1,5 | 42 | 2,21 | ≈1,5 preguntas esperadas en el ejercicio (1,5 %); 2,21 por hora de lectura; 9 de sus 26 preguntas oficiales son de 2023-2025. |
| 30 | IV.10 | 1 | 1,7 | 49 | 2,14 | ≈1,7 preguntas esperadas en el ejercicio (1,7 %); 2,14 por hora de lectura; 16 de sus 27 preguntas oficiales son de 2023-2025. |
| 31 | I.9 | 1 | 1,5 | 43 | 2,11 | ≈1,5 preguntas esperadas en el ejercicio (1,5 %); 2,11 por hora de lectura; 10 de sus 25 preguntas oficiales son de 2023-2025. |
| 32 | II.5 | 2 | 2,5 | 79 | 1,91 | ≈2,5 preguntas esperadas en el ejercicio (2,5 %); 1,91 por hora de lectura; 15 de sus 30 preguntas oficiales son de 2023-2025. |
| 33 | IV.8 | 1 | 2,1 | 77 | 1,66 | ≈2,1 preguntas esperadas en el ejercicio (2,1 %); 1,66 por hora de lectura; 20 de sus 54 preguntas oficiales son de 2023-2025. |
| 34 | I.5 | 1 | 1,8 | 75 | 1,48 | ≈1,8 preguntas esperadas en el ejercicio (1,8 %); 1,48 por hora de lectura; 14 de sus 28 preguntas oficiales son de 2023-2025. |

### Reglas prácticas

1. **Primero, prioridad 5** (III.7, IV.7, II.2, III.3, III.5, II.3, II.4, II.6):
   concentran el grueso de las preguntas y se aprenden rápido. Repásalos cada semana con test.
2. **Los bloques III y IV deciden el aprobado**: suman ≈59 de las 100 preguntas del
   ejercicio (1.ª parte más supuesto). Elige pronto el supuesto (II+III o II+IV) y profundiza
   en su bloque.
3. **El bloque II ya no es solo de la 1.ª parte**: con el formato de 2026 también entra en el
   supuesto. Domina el II.6 nuevo y lo clásico del II (SO, estructuras de datos, SGBD).
4. **El bloque I es memoria y rinde poco por hora** (≈18 preguntas):
   no lo abandones (un fallo del I resta lo mismo que uno del IV), pero estúdialo con
   esquemas de plazos, órganos y artículos, y deja para el final lo que menos sale.
5. **Lo nuevo o ampliado, al menos una vuelta completa**: el histórico (§4) dice que se
   pregunta el primer año. Practica con el banco experimental 2027.
6. **Prioridad 1-2** (IV.1, I.6, III.2, II.5, I.4, I.2, IV.8, IV.10, I.3, I.1, I.5, I.9):
   una lectura y test de repaso; no dejes ninguno sin ver, pero no inviertas ahí las primeras
   semanas.
7. **Repasa con el banco de preguntas probables 2027 y con los exámenes oficiales**: los
   conceptos del §5 que salen en los 4 últimos exámenes son los que más se repiten.

## 7. Reparto del banco «Preguntas probables 2027»

El banco `opotai-probables-2027` (no oficial) reparte sus preguntas en proporción a las
preguntas esperadas en el ejercicio, con más peso en los temas clásicos más preguntados;
las novedades de 2026 están sobre todo en el banco experimental.

| Tema | Esperadas (ejercicio) | Preguntas en el banco |
|---|---:|---:|
| I.1 | 1,5 | 2 |
| I.2 | 1,7 | 2 |
| I.3 | 1,2 | 1 |
| I.4 | 2,0 | 3 |
| I.5 | 1,8 | 2 |
| I.6 | 2,4 | 3 |
| I.7 | 2,4 | 4 |
| I.8 | 3,1 | 4 |
| I.9 | 1,5 | 1 |
| II.1 | 3,0 | 3 |
| II.2 | 4,5 | 5 |
| II.3 | 4,0 | 5 |
| II.4 | 5,2 | 6 |
| II.5 | 2,5 | 3 |
| II.6 | 3,7 | 5 |
| III.1 | 3,0 | 4 |
| III.2 | 2,1 | 3 |
| III.3 | 4,1 | 5 |
| III.4 | 3,3 | 4 |
| III.5 | 3,8 | 5 |
| III.6 | 2,4 | 3 |
| III.7 | 4,6 | 5 |
| III.8 | 2,8 | 3 |
| III.9 | 3,8 | 4 |
| IV.1 | 2,7 | 3 |
| IV.2 | 2,9 | 4 |
| IV.3 | 3,3 | 5 |
| IV.4 | 3,2 | 4 |
| IV.5 | 3,6 | 4 |
| IV.6 | 2,6 | 3 |
| IV.7 | 4,5 | 5 |
| IV.8 | 2,1 | 2 |
| IV.9 | 3,2 | 3 |
| IV.10 | 1,7 | 2 |
| **Total** | 100 | 120 |

