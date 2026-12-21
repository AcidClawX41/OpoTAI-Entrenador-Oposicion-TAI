# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Supuesto 1 (bloques II y III): almacén de datos y cuadro de mando de BI con desarrollo ágil y CI/CD."""

from banco.comun import q

A = "assets/opotai-experimental-2027"

STATEMENT = f"""*Supuesto de elaboración propia, no oficial. Combina los bloques II (tema II.6, inteligencia de negocio, y II.5) y III (modelado, SQL, Java y metodologías). El organismo es ficticio.*

El Organismo Autónomo de Ayudas al Estudio (OAAE) tramita cada curso varias convocatorias de becas a través de su sede electrónica. La Subdirección de Becas quiere un **cuadro de mando** para seguir la ejecución de las convocatorias: solicitudes, concesiones e importes por comunidad autónoma, centro, tipo de beca y perfil del solicitante.

Para ello se pone en marcha el proyecto **OBSERVA-BECAS**, que incluye:

- Un **almacén de datos** en PostgreSQL 16 con un modelo dimensional. Cada fila de la tabla de hechos corresponde a **una solicitud de beca resuelta**; la medida `concedida` vale 1 si la solicitud se concedió y 0 si se denegó, y `importe_concedido` vale 0 en las denegadas.
- Un proceso **ETL nocturno** con Apache Hop que extrae los datos de la base de datos de la sede electrónica (PostgreSQL), del registro de centros (Oracle 19c) y de los ficheros CSV de tramos de renta, los deja en un área de preparación (*staging*) y los carga en el almacén.
- Una capa **OLAP** y un **cuadro de mando** en Apache Superset con indicadores (KPI) y semáforos.
- Una pequeña **aplicación web** de administración de catálogos en Java 21 con Spring Boot, Maven y JUnit 5.

El equipo trabaja con **Scrum** en sprints de dos semanas. La jefa de servicio de la Subdirección de Becas ejerce de *Product Owner*. El código está en GitLab y cada cambio pasa por una canalización de **GitLab CI/CD** con análisis de SonarQube, publicación de la imagen de contenedor en el registro Harbor, despliegue automático en preproducción y despliegue en producción con aprobación manual.

Modelo del almacén:

![Esquema en estrella del almacén OBSERVA-BECAS: tabla de hechos HECHOS_SOLICITUD rodeada de las dimensiones DIM_TIEMPO, DIM_CONVOCATORIA, DIM_CENTRO y DIM_SOLICITANTE, con relaciones 1 a N.]({A}/s1-estrella.svg)

*Transcripción del modelo:*

| Tabla | Columnas |
|---|---|
| HECHOS_SOLICITUD | FK sk_tiempo · FK sk_centro · FK sk_convocatoria · FK sk_solicitante · num_expediente (dimensión degenerada) · importe_solicitado · importe_concedido · concedida |
| DIM_TIEMPO | PK sk_tiempo · fecha · mes · trimestre · anio |
| DIM_CONVOCATORIA | PK sk_convocatoria · curso · tipo_beca · nivel_estudios |
| DIM_CENTRO | PK sk_centro · cod_centro · nombre · municipio · provincia · ccaa · vigente_desde · vigente_hasta |
| DIM_SOLICITANTE | PK sk_solicitante · tramo_renta · sexo · tramo_edad |

Cada dimensión se relaciona con la tabla de hechos en una relación 1 a N. Las claves `sk_*` son claves subrogadas generadas en el almacén.

Arquitectura y canalización de integración continua:

![Arquitectura de OBSERVA-BECAS: tres orígenes de datos, ETL nocturno con Apache Hop, área de preparación, almacén en PostgreSQL 16, capa OLAP y cuadro de mando en Superset; debajo, la canalización de GitLab CI/CD con las etapas push, build, test, análisis con SonarQube y umbral de calidad, package, despliegue en preproducción automático y en producción con aprobación manual.]({A}/s1-arquitectura.svg)

Para algunas preguntas se usa este **extracto de datos** (solicitudes resueltas unidas a sus dimensiones). Suponga que la tabla de hechos solo contiene estas seis filas:

| num_expediente | ccaa | anio | importe_concedido | concedida |
|---|---|---|---|---|
| B-001 | Galicia | 2026 | 1500 | 1 |
| B-002 | Galicia | 2026 | 0 | 0 |
| B-003 | Aragón | 2026 | 2000 | 1 |
| B-004 | Galicia | 2025 | 1000 | 1 |
| B-005 | Aragón | 2026 | 2500 | 1 |
| B-006 | Aragón | 2026 | 0 | 0 |

Usted forma parte del equipo técnico del proyecto. Responda a las cuestiones que se plantean a continuación."""

SQL_OK = """```sql
SELECT c.ccaa, t.anio, SUM(h.importe_concedido) AS total
FROM hechos_solicitud h
JOIN dim_centro c ON c.sk_centro = h.sk_centro
JOIN dim_tiempo t ON t.sk_tiempo = h.sk_tiempo
GROUP BY c.ccaa, t.anio;
```"""

SQL_BAD_GROUP = """```sql
SELECT c.ccaa, t.anio, SUM(h.importe_concedido) AS total
FROM hechos_solicitud h
JOIN dim_centro c ON c.sk_centro = h.sk_centro
JOIN dim_tiempo t ON t.sk_tiempo = h.sk_tiempo
GROUP BY c.ccaa;
```"""

SQL_BAD_WHERE = """```sql
SELECT c.ccaa, t.anio, SUM(h.importe_concedido) AS total
FROM hechos_solicitud h
JOIN dim_centro c ON c.sk_centro = h.sk_centro
JOIN dim_tiempo t ON t.sk_tiempo = h.sk_tiempo
WHERE SUM(h.importe_concedido) > 0
GROUP BY c.ccaa, t.anio;
```"""

SQL_BAD_JOIN = """```sql
SELECT c.ccaa, t.anio, SUM(h.importe_concedido) AS total
FROM hechos_solicitud h
JOIN dim_centro c ON c.sk_centro = h.sk_tiempo
JOIN dim_tiempo t ON t.sk_tiempo = h.sk_centro
GROUP BY c.ccaa, t.anio;
```"""

CASE = {
    "title": "Segunda parte · Supuesto 1 (bloques II y III) · OBSERVA-BECAS",
    "block": "III",
    "statement": STATEMENT,
    "media": [],
    "questions": [
        q(
            "II.6",
            "En la tabla de hechos HECHOS_SOLICITUD, la columna `num_expediente` identifica cada solicitud, pero no tiene ninguna tabla de dimensión asociada. En el modelado dimensional se denomina:",
            [
                "Dimensión degenerada.",
                "Dimensión lentamente cambiante.",
                "Medida semiaditiva.",
                "Clave subrogada.",
            ],
            "A",
            "Una **dimensión degenerada** es un atributo de dimensión que se guarda **directamente en "
            "la tabla de hechos** porque no tiene más atributos que justifiquen una tabla propia: "
            "números de expediente, de factura o de pedido. Sirve para agrupar o localizar las filas "
            "de un mismo documento.",
            [
                None,
                "Las dimensiones lentamente cambiantes gestionan los cambios de los atributos de una dimensión a lo largo del tiempo.",
                "Una medida semiaditiva se puede sumar por unas dimensiones y no por otras (p. ej., un saldo); un número de expediente no es una medida.",
                "Las claves subrogadas son las sk_* generadas en el almacén; num_expediente es una clave natural del sistema de origen.",
            ],
            tags=["supuesto", "bloque-ii", "dimension-degenerada"],
        ),
        q(
            "II.6",
            "Con el extracto de datos del enunciado, ¿cuál es la tasa de concesión del año 2026 para el conjunto de las dos comunidades (solicitudes concedidas / solicitudes resueltas)?",
            ["58,3 %.", "60 %.", "66,7 %.", "50 %."],
            "B",
            "En 2026 hay **5 solicitudes resueltas** (B-001, B-002, B-003, B-005 y B-006), de las que "
            "se conceden **3**: 3 / 5 = **60 %**. Una **ratio no es aditiva**: el total se calcula "
            "como SUM(concedida) / COUNT(*) sobre todas las filas, no promediando las tasas de cada "
            "comunidad (Galicia 1/2 = 50 % y Aragón 2/3 ≈ 66,7 %, cuya media simple daría 58,3 %).",
            [
                "Es la media simple de las tasas de Galicia (50 %) y Aragón (66,7 %): promediar ratios es un error clásico de agregación.",
                None,
                "Es solo la tasa de Aragón en 2026.",
                "Es solo la tasa de Galicia en 2026.",
            ],
            tags=["supuesto", "bloque-ii", "kpi", "aditividad"],
        ),
        q(
            "III.1",
            "¿Por qué las dimensiones del almacén usan claves subrogadas (`sk_*`) en lugar de las claves naturales de los sistemas de origen, como `cod_centro`?",
            [
                "Porque PostgreSQL no admite claves primarias de tipo texto.",
                "Porque aíslan el almacén de los cambios y solapes de las claves de origen y permiten guardar varias versiones históricas de un mismo elemento.",
                "Porque así se cumple la tercera forma normal en la tabla de hechos.",
                "Porque las claves naturales no pueden indexarse.",
            ],
            "B",
            "Las **claves subrogadas** son enteros sin significado generados por el almacén. "
            "**Independizan** el modelo de los sistemas de origen (códigos que cambian, se reutilizan o "
            "coinciden entre sistemas), **ocupan poco** en la tabla de hechos y permiten tener **varias "
            "filas por un mismo centro** cuando se guarda su historia (dimensión lentamente cambiante "
            "de tipo 2).",
            [
                "PostgreSQL admite claves primarias de texto sin problema.",
                None,
                "La normalización no es el objetivo del modelo dimensional y no depende del tipo de clave.",
                "Las claves naturales pueden indexarse como cualquier otra columna.",
            ],
            tags=["supuesto", "bloque-iii", "claves-subrogadas"],
        ),
        q(
            "II.6",
            "DIM_CENTRO tiene las columnas `vigente_desde` y `vigente_hasta`. Si un centro cambia de municipio y se quiere conservar en qué municipio estaba cuando se resolvió cada solicitud antigua, ¿cómo se gestiona el cambio?",
            [
                "Se sobrescribe el municipio en la fila existente (tipo 1).",
                "Se borra el centro y se vuelve a cargar toda la tabla de hechos.",
                "Se añade una columna `municipio_anterior` en la misma fila (tipo 3).",
                "Se cierra la fila vigente con su fecha de fin y se inserta una nueva fila con una nueva clave subrogada y el municipio nuevo (tipo 2).",
            ],
            "D",
            "Es una **dimensión lentamente cambiante de tipo 2**: cada cambio relevante genera una "
            "**nueva fila** con su propia **clave subrogada** y su periodo de vigencia, y la anterior "
            "se cierra. Los hechos antiguos siguen apuntando a la versión antigua y los nuevos, a la "
            "nueva, de modo que se conserva la historia completa.",
            [
                "El tipo 1 sobrescribe y pierde la historia: las solicitudes antiguas aparecerían en el municipio nuevo.",
                "Recargar la tabla de hechos no conserva la historia y es innecesario.",
                "El tipo 3 solo guarda un valor anterior en columnas; además, las columnas de vigencia indican que el modelo usa el tipo 2.",
                None,
            ],
            tags=["supuesto", "bloque-ii", "scd"],
        ),
        q(
            "II.6",
            "Un analista propone separar DIM_CENTRO en tres tablas, CENTRO, MUNICIPIO y PROVINCIA (esta última con la comunidad autónoma), relacionadas entre sí. El modelo resultante sería:",
            [
                "Un esquema en copo de nieve.",
                "Un esquema en constelación de hechos.",
                "Un modelo OLTP en tercera forma normal.",
                "Un cubo MOLAP.",
            ],
            "A",
            "**Normalizar una dimensión** en varias tablas jerárquicas convierte la estrella en un "
            "**copo de nieve**. Se ahorra algo de espacio y se evitan redundancias, a cambio de más "
            "combinaciones (JOIN) en las consultas. En los almacenes se suele preferir la **estrella**, "
            "más sencilla y rápida de consultar.",
            [
                None,
                "Una constelación tiene varias tablas de hechos que comparten dimensiones; aquí solo se normaliza una dimensión.",
                "Sigue siendo un modelo dimensional con tabla de hechos, no un modelo transaccional.",
                "MOLAP es una forma de almacenamiento OLAP, no un esquema relacional.",
            ],
            tags=["supuesto", "bloque-ii", "copo-de-nieve"],
        ),
        q(
            "III.3",
            "¿Qué consulta obtiene correctamente el importe total concedido por comunidad autónoma y año?",
            [SQL_BAD_GROUP, SQL_BAD_WHERE, SQL_OK, SQL_BAD_JOIN],
            "C",
            "La consulta correcta une la tabla de hechos con cada dimensión por su **clave "
            "subrogada** y agrupa por **todas las columnas no agregadas** de la SELECT "
            "(`c.ccaa, t.anio`). Es el patrón típico de una consulta sobre un esquema en estrella: "
            "JOIN de los hechos con sus dimensiones, filtros sobre atributos de las dimensiones y "
            "agregación de las medidas.",
            [
                "t.anio aparece en la SELECT sin estar en el GROUP BY ni agregado: el SGBD da error.",
                "WHERE no admite funciones de agregación; un filtro sobre SUM() iría en HAVING.",
                None,
                "Combina cada dimensión con una clave foránea equivocada: el resultado no tendría sentido.",
            ],
            tags=["supuesto", "bloque-iii", "sql", "group-by"],
        ),
        q(
            "III.3",
            "Con el extracto de datos del enunciado, ¿qué devuelve la siguiente consulta?\n\n```sql\nSELECT c.ccaa, SUM(h.importe_concedido) AS total\nFROM hechos_solicitud h\nJOIN dim_centro c ON c.sk_centro = h.sk_centro\nJOIN dim_tiempo t ON t.sk_tiempo = h.sk_tiempo\nWHERE t.anio = 2026\nGROUP BY c.ccaa\nHAVING COUNT(*) > 2;\n```",
            [
                "Dos filas: Aragón con 4500 y Galicia con 1500.",
                "Dos filas: Aragón con 4500 y Galicia con 2500.",
                "Una fila: Aragón con 4500.",
                "Una fila: Galicia con 1500.",
            ],
            "C",
            "WHERE deja las filas de **2026**: Galicia tiene 2 (B-001 y B-002) y Aragón 3 (B-003, "
            "B-005 y B-006). Tras agrupar, **HAVING COUNT(*) > 2** solo conserva **Aragón**, con "
            "2000 + 2500 + 0 = **4500**. Galicia queda fuera porque solo tiene 2 filas en 2026.",
            [
                "Galicia solo tiene 2 solicitudes en 2026 y no supera el HAVING COUNT(*) > 2.",
                "Sería el resultado sin el filtro WHERE del año 2026 (Galicia sumaría 2500 con 3 filas).",
                None,
                "Galicia tiene 2 filas en 2026 y no supera el HAVING; además, Aragón sí lo supera.",
            ],
            tags=["supuesto", "bloque-iii", "sql", "having"],
        ),
        q(
            "III.3",
            "Con el extracto de datos del enunciado, ¿cuántas filas devuelve una consulta que agrupa la suma de `importe_concedido` con `GROUP BY ROLLUP (ccaa, anio)`?",
            ["3 filas.", "5 filas.", "8 filas.", "6 filas."],
            "D",
            "**ROLLUP (ccaa, anio)** genera los niveles (ccaa, anio), (ccaa) y el **total general** (). "
            "Combinaciones existentes: (Aragón, 2026), (Galicia, 2025) y (Galicia, 2026) = 3 filas; "
            "subtotales por comunidad: Aragón y Galicia = 2 filas; y 1 fila de total general: "
            "**6 filas**. CUBE añadiría además los subtotales por año.",
            [
                "Solo cuenta las combinaciones (ccaa, anio), sin los subtotales ni el total.",
                "Olvida la fila del total general.",
                "Es lo que devolvería CUBE (ccaa, anio), que añade los subtotales por año (2025 y 2026).",
                None,
            ],
            tags=["supuesto", "bloque-iii", "sql", "rollup"],
        ),
        q(
            "II.6",
            "En el cuadro de mando, un usuario fija el tipo de beca «Matrícula» y analiza todas las demás dimensiones solo para ese valor. ¿Qué operación OLAP ha realizado?",
            ["Slice (corte).", "Drill-down.", "Roll-up.", "Drill-through."],
            "A",
            "El **slice** fija **un valor de una dimensión** y obtiene un subcubo con una dimensión "
            "menos. Si se ponen condiciones sobre **varias dimensiones** (p. ej., dos comunidades, "
            "dos años y un tipo de beca) se habla de **dice**.",
            [
                None,
                "El drill-down baja a un nivel de detalle mayor dentro de una jerarquía.",
                "El roll-up agrega subiendo en la jerarquía.",
                "El drill-through salta desde un dato agregado a las filas de detalle que lo forman.",
            ],
            tags=["supuesto", "bloque-ii", "olap", "slice"],
        ),
        q(
            "II.6",
            "Desde la casilla del importe concedido en Galicia en 2026, el usuario pulsa para ver la lista de expedientes concretos que componen esa cifra. Esta operación se denomina:",
            ["Pivot.", "Drill-through.", "Slice.", "Roll-up."],
            "B",
            "El **drill-through** (o *drill to detail*) navega desde un valor **agregado** del cubo hasta "
            "las **filas de detalle** que lo forman, aquí las solicitudes identificadas por "
            "`num_expediente`. Es una de las razones para guardar la dimensión degenerada en la tabla "
            "de hechos.",
            [
                "Pivot rota los ejes de la vista sin cambiar el nivel de detalle.",
                None,
                "Slice fija un valor de una dimensión; no lleva al detalle de las filas.",
                "Roll-up agrega hacia un nivel superior, justo lo contrario.",
            ],
            tags=["supuesto", "bloque-ii", "olap", "drill-through"],
        ),
        q(
            "II.6",
            "La comprobación de la letra de los NIF, la eliminación de solicitudes duplicadas y la conversión de los códigos de centro de Oracle al formato común se realizan en el proceso ETL durante la fase de:",
            [
                "Extracción, directamente sobre la base de datos de la sede.",
                "Carga, una vez los datos están en las tablas del almacén.",
                "Transformación, en el área de preparación (staging).",
                "Visualización, en el cuadro de mando de Superset.",
            ],
            "C",
            "En **ETL** la **extracción** obtiene los datos de los orígenes, la **transformación** los "
            "limpia, valida, deduplica, homogeneiza y calcula (normalmente en un **área de "
            "preparación**) y la **carga** los inserta en el almacén. Hacer la limpieza antes de "
            "cargar garantiza la **calidad** de los datos que verán los usuarios.",
            [
                "La extracción no debe modificar ni cargar de trabajo el sistema operacional de origen.",
                "Si se limpiara después de cargar, los usuarios podrían ver datos erróneos en el almacén.",
                None,
                "El cuadro de mando solo presenta los datos; la calidad se asegura antes, en el ETL.",
            ],
            tags=["supuesto", "bloque-ii", "etl"],
        ),
        q(
            "II.6",
            "¿Por qué no se construye el cuadro de mando consultando directamente la base de datos PostgreSQL de la sede electrónica?",
            [
                "Porque PostgreSQL no permite consultas de agregación.",
                "Porque Superset solo puede conectarse a bases de datos Oracle.",
                "Porque los datos de la sede son más fiables que los del almacén.",
                "Porque es un sistema OLTP: las consultas analíticas pesadas penalizarían la tramitación y además le faltan la historia y la integración con los demás orígenes.",
            ],
            "D",
            "La base de datos de la sede es **OLTP**: está optimizada para muchas transacciones "
            "cortas y su esquema está normalizado. Lanzar contra ella consultas analíticas pesadas "
            "**degradaría el servicio** a la ciudadanía y, además, no tiene la **historia** ni los "
            "datos **integrados** de los otros orígenes. Por eso se separa un sistema **OLAP** "
            "alimentado por ETL.",
            [
                "PostgreSQL admite perfectamente GROUP BY, ROLLUP, CUBE o funciones de ventana.",
                "Superset se conecta a muchos SGBD mediante SQLAlchemy, PostgreSQL incluido.",
                "Los datos del almacén proceden de la sede; tras el ETL están además validados e integrados.",
                None,
            ],
            tags=["supuesto", "bloque-ii", "oltp", "olap"],
        ),
        q(
            "II.5",
            "Para que el cuadro de mando responda rápido, se crea en PostgreSQL una vista materializada con los importes agregados por comunidad y mes. ¿Qué sentencia actualiza su contenido tras la carga nocturna?",
            [
                "REFRESH MATERIALIZED VIEW mv_importes_ccaa_mes;",
                "UPDATE VIEW mv_importes_ccaa_mes;",
                "COMMIT MATERIALIZED VIEW mv_importes_ccaa_mes;",
                "ALTER VIEW mv_importes_ccaa_mes RECOMPILE;",
            ],
            "A",
            "Una **vista materializada** guarda físicamente el resultado de su consulta y no se "
            "actualiza sola: en PostgreSQL se recalcula con **`REFRESH MATERIALIZED VIEW`**. Con la "
            "opción **CONCURRENTLY** se refresca sin bloquear las lecturas, siempre que la vista "
            "tenga un índice único.",
            [
                None,
                "UPDATE VIEW no existe; UPDATE modifica filas de una tabla.",
                "COMMIT confirma una transacción; no refresca vistas.",
                "No existe esa sintaxis en PostgreSQL.",
            ],
            refs=["Documentación de PostgreSQL 16: REFRESH MATERIALIZED VIEW"],
            tags=["supuesto", "bloque-ii", "vista-materializada", "postgresql"],
        ),
        q(
            "II.6",
            "¿Cuál de las siguientes está mejor definida como indicador clave (KPI) para el cuadro de mando de la Subdirección?",
            [
                "El número de columnas de la tabla HECHOS_SOLICITUD.",
                "El porcentaje de solicitudes resueltas en un plazo de tres meses, medido mensualmente, con objetivo igual o superior al 90 % y semáforo verde, ámbar o rojo.",
                "El color corporativo del cuadro de mando.",
                "La lista completa de solicitudes del último año.",
            ],
            "B",
            "Un **KPI** es una medida **cuantificable**, ligada a un **objetivo** de la organización, "
            "con una **periodicidad** y unos **umbrales** que permiten valorar si se cumple (por "
            "ejemplo, con un semáforo). Una lista de datos o un atributo técnico no son "
            "indicadores.",
            [
                "Es un dato técnico del modelo, no mide el desempeño de la organización.",
                None,
                "Es un aspecto de diseño, no un indicador.",
                "Es un listado de detalle sin objetivo ni umbral.",
            ],
            tags=["supuesto", "bloque-ii", "kpi", "cuadro-de-mando"],
        ),
        q(
            "III.9",
            "Al final de cada sprint, el equipo muestra el incremento a la Product Owner y a otras personas de la Subdirección, que opinan, y se ajusta la pila del producto. Según la Guía de Scrum, este evento es:",
            ["La Sprint Planning.", "La Sprint Retrospective.", "La Sprint Review.", "El Daily Scrum."],
            "C",
            "En la **Sprint Review** el equipo Scrum y las **partes interesadas** inspeccionan el "
            "**resultado del sprint** y deciden las adaptaciones futuras; la **pila del producto** "
            "puede ajustarse para aprovechar las nuevas oportunidades. La **retrospectiva**, en "
            "cambio, mejora la forma de trabajar del propio equipo.",
            [
                "La Sprint Planning abre el sprint y define su objetivo y su trabajo.",
                "La retrospectiva analiza personas, interacciones, procesos y herramientas del equipo, no el producto con las partes interesadas.",
                None,
                "El Daily Scrum es una reunión diaria de 15 minutos de los Developers.",
            ],
            refs=["Guía de Scrum (noviembre de 2020)"],
            tags=["supuesto", "bloque-iii", "scrum", "sprint-review"],
        ),
        q(
            "III.9",
            "El equipo acuerda que una historia de usuario solo está terminada si tiene pruebas unitarias, supera el umbral de calidad de SonarQube, está desplegada en preproducción y está documentada. En Scrum este acuerdo es:",
            [
                "El objetivo del sprint (Sprint Goal).",
                "La pila del sprint (Sprint Backlog).",
                "El objetivo del producto (Product Goal).",
                "La definición de terminado (Definition of Done).",
            ],
            "D",
            "La **definición de terminado** describe formalmente el estado de **calidad** que debe "
            "cumplir el incremento. Un elemento que no la cumple **no puede presentarse** en la "
            "Sprint Review y vuelve a la pila del producto. Es el compromiso asociado al incremento.",
            [
                "El objetivo del sprint es el propósito único del sprint, no un criterio de calidad.",
                "La pila del sprint es el plan de trabajo del sprint.",
                "El objetivo del producto es el estado futuro del producto a largo plazo.",
                None,
            ],
            refs=["Guía de Scrum (noviembre de 2020)"],
            tags=["supuesto", "bloque-iii", "scrum", "definition-of-done"],
        ),
        q(
            "III.9",
            "En la canalización de GitLab CI/CD del proyecto, el análisis de SonarQube detecta que la cobertura de pruebas del código nuevo es inferior a la exigida por el umbral de calidad (quality gate). ¿Qué sucede?",
            [
                "La canalización se detiene y no se generan ni publican la imagen ni los despliegues de las etapas siguientes.",
                "La imagen se despliega directamente en producción para corregirla allí.",
                "SonarQube corrige automáticamente el código y continúa.",
                "Se ignora el aviso porque el análisis estático no influye en la canalización.",
            ],
            "A",
            "El **umbral de calidad** (quality gate) es un conjunto de condiciones (cobertura, "
            "errores, vulnerabilidades, duplicación…) que el código debe cumplir. Configurado como "
            "bloqueante, si falla, la etapa de análisis falla y **la canalización se detiene**: no se "
            "empaqueta ni se despliega nada. Así no llega a preproducción código que no cumple el "
            "nivel acordado.",
            [
                None,
                "Ninguna canalización bien diseñada envía a producción un cambio que ha fallado sus controles.",
                "SonarQube analiza y señala problemas; no corrige el código.",
                "Precisamente se configura como umbral para que el resultado del análisis bloquee la canalización.",
            ],
            tags=["supuesto", "bloque-iii", "ci-cd", "sonarqube"],
        ),
        q(
            "III.9",
            "Según el diagrama, el paso a producción requiere una aprobación manual. ¿Qué práctica aplica el proyecto?",
            [
                "Despliegue continuo (continuous deployment).",
                "Entrega continua (continuous delivery).",
                "Modelo en cascada.",
                "Integración manual mensual.",
            ],
            "B",
            "En la **entrega continua** cada cambio que supera la canalización queda **listo para "
            "producción**, pero el despliegue final lo decide una persona. En el **despliegue "
            "continuo** también ese paso sería automático. Ambas se apoyan en la **integración "
            "continua** (build y pruebas automáticas en cada cambio).",
            [
                "En el despliegue continuo no hay aprobación manual: todo cambio que pasa las pruebas llega a producción.",
                None,
                "La cascada es un modelo de ciclo de vida, no una práctica de despliegue.",
                "La canalización se ejecuta en cada cambio, no una vez al mes.",
            ],
            tags=["supuesto", "bloque-iii", "entrega-continua"],
        ),
        q(
            "III.9",
            "Para comprobar que la transformación de Apache Hop carga bien los datos, se ejecuta en la canalización una prueba que levanta un PostgreSQL real en un contenedor, ejecuta la transformación y consulta las tablas resultantes. Es una prueba:",
            ["Unitaria.", "De aceptación del usuario.", "De integración.", "De carga o estrés."],
            "C",
            "Las **pruebas de integración** comprueban que varios componentes funcionan juntos (aquí, "
            "el proceso ETL con una **base de datos real**). Las **unitarias** prueban una unidad "
            "aislada, normalmente con dobles de prueba en lugar de sus dependencias. Herramientas "
            "como Testcontainers facilitan levantar dependencias reales en contenedores.",
            [
                "Una prueba unitaria aísla una unidad de código y sustituye la base de datos por dobles de prueba.",
                "Las de aceptación las validan los usuarios con los requisitos de negocio.",
                None,
                "Las de carga o estrés miden el rendimiento con volúmenes o concurrencia altos.",
            ],
            tags=["supuesto", "bloque-iii", "pruebas"],
        ),
        q(
            "III.5",
            "En la aplicación de administración, ¿qué fragmento es una prueba válida con JUnit 5 del método `tasa(int concedidas, int resueltas)`, que devuelve un `double`?",
            [
                "```java\n@Before\nvoid tasa() { assert tasa(3, 5) == 60; }\n```",
                "```java\n@TestCase\npublic void tasa() { check(0.6, calc.tasa(3, 5)); }\n```",
                "```java\n@Test\nvoid tasa() { calc.tasa(3, 5); }\n```",
                "```java\n@Test\nvoid calculaLaTasa() {\n    assertEquals(0.6, calc.tasa(3, 5), 1e-9);\n}\n```",
            ],
            "D",
            "En **JUnit 5 (Jupiter)** los métodos de prueba se marcan con **`@Test`** y el resultado "
            "se comprueba con las aserciones de `Assertions`, como **`assertEquals(esperado, real, "
            "delta)`**; con `double` conviene indicar una tolerancia. Una prueba sin aserción no "
            "comprueba nada.",
            [
                "@Before es de JUnit 4 (en JUnit 5 es @BeforeEach) y prepara las pruebas; además, 3/5 da 0,6, no 60.",
                "@TestCase y check() no existen en JUnit 5.",
                "Ejecuta el método pero no comprueba el resultado: la prueba pasaría aunque el cálculo fuese erróneo.",
                None,
            ],
            refs=["JUnit 5 User Guide"],
            tags=["supuesto", "bloque-iii", "junit", "java"],
        ),
    ],
    "reserve": [
        q(
            "III.3",
            "Se quiere numerar las comunidades autónomas según su importe concedido dentro de cada año (1 = mayor importe). ¿Qué expresión de ventana es adecuada?",
            [
                "RANK() OVER (PARTITION BY t.anio ORDER BY SUM(h.importe_concedido) DESC)",
                "RANK() OVER (ORDER BY t.anio)",
                "COUNT(*) OVER (PARTITION BY c.ccaa)",
                "ROW_NUMBER() GROUP BY t.anio",
            ],
            "A",
            "Las **funciones de ventana** calculan sobre un conjunto de filas relacionadas sin "
            "colapsarlas. **PARTITION BY t.anio** reinicia la numeración en cada año y **ORDER BY "
            "SUM(...) DESC** ordena de mayor a menor importe; RANK() da el mismo puesto a los "
            "empates. En una consulta con GROUP BY ccaa, anio, la ventana se evalúa tras agrupar.",
            [
                None,
                "Ordena por año y no por importe, y no reinicia el ranking en cada año.",
                "Cuenta filas por comunidad; no establece ningún orden.",
                "ROW_NUMBER() exige una cláusula OVER; GROUP BY no sirve para definir la ventana.",
            ],
            tags=["supuesto", "bloque-iii", "sql", "funciones-ventana"],
        ),
        q(
            "III.9",
            "El equipo trabaja con ramas de funcionalidad en GitLab. Para incorporar una rama a `main`, que está protegida, lo habitual es:",
            [
                "Hacer `git push --force` directamente sobre main.",
                "Abrir una solicitud de fusión (merge request) que ejecuta la canalización y debe revisar otra persona antes de fusionar.",
                "Enviar el código por correo a la Product Owner.",
                "Borrar main y renombrar la rama de funcionalidad.",
            ],
            "B",
            "En GitLab, una **merge request** propone fusionar una rama en otra: ejecuta la "
            "**canalización** sobre los cambios y permite la **revisión de código** y las aprobaciones "
            "antes de fusionar. Una **rama protegida** impide los push directos y los forzados.",
            [
                "Una rama protegida impide los push forzados, que además reescribirían la historia común.",
                None,
                "El código se integra mediante el control de versiones, no por correo.",
                "Borrar la rama principal destruiría la historia del proyecto.",
            ],
            tags=["supuesto", "bloque-iii", "git", "merge-request"],
        ),
        q(
            "II.6",
            "Si Superset lanza consultas SQL directamente contra las tablas relacionales del almacén en PostgreSQL, sin cubos precalculados en un motor multidimensional, la arquitectura OLAP es:",
            ["MOLAP.", "HOLAP.", "ROLAP.", "DOLAP."],
            "C",
            "En **ROLAP** el análisis multidimensional se resuelve con **SQL sobre tablas "
            "relacionales** (normalmente en estrella), apoyándose en índices, agregados y vistas "
            "materializadas. **MOLAP** guarda cubos en estructuras propias y **HOLAP** combina "
            "ambos.",
            [
                "MOLAP necesitaría cubos almacenados en estructuras multidimensionales propias.",
                "HOLAP combina el detalle relacional con agregados en cubos.",
                None,
                "DOLAP se refiere a pequeños cubos descargados en el puesto de usuario.",
            ],
            tags=["supuesto", "bloque-ii", "rolap"],
        ),
        q(
            "III.9",
            "¿Cuál es el propósito de la Sprint Retrospective en Scrum?",
            [
                "Presentar el incremento a las partes interesadas.",
                "Estimar todas las historias de la pila del producto.",
                "Decidir qué elementos entran en el siguiente sprint.",
                "Planificar formas de aumentar la calidad y la eficacia del equipo, analizando cómo fue el último sprint en cuanto a personas, interacciones, procesos, herramientas y su definición de terminado.",
            ],
            "D",
            "La **retrospectiva** cierra el sprint: el equipo Scrum analiza qué fue bien, qué "
            "problemas tuvo y cómo los resolvió, e identifica **mejoras** de su forma de trabajar, "
            "que pueden incorporarse incluso al sprint siguiente.",
            [
                "Es la finalidad de la Sprint Review.",
                "Estimar la pila es parte del refinamiento, una actividad continua, no un evento.",
                "Se decide en la Sprint Planning.",
                None,
            ],
            refs=["Guía de Scrum (noviembre de 2020)"],
            tags=["supuesto", "bloque-iii", "scrum", "retrospectiva"],
        ),
        q(
            "III.1",
            "En la relación 1 a N entre DIM_CENTRO y HECHOS_SOLICITUD, ¿dónde se sitúa la clave foránea?",
            [
                "En HECHOS_SOLICITUD, que guarda `sk_centro` como clave foránea hacia DIM_CENTRO.",
                "En DIM_CENTRO, que guarda la lista de expedientes de cada centro.",
                "En una tabla intermedia, porque toda relación 1 a N la necesita.",
                "En ninguna tabla: en los almacenes no hay relaciones.",
            ],
            "A",
            "En el paso a tablas de una relación **1 a N**, la **clave foránea** va en la tabla del lado "
            "**N** (muchos), que referencia la clave primaria del lado 1: cada solicitud pertenece a "
            "un centro y un centro tiene muchas solicitudes. Solo las relaciones **N a M** necesitan "
            "tabla intermedia.",
            [
                None,
                "Guardar una lista de expedientes en el centro violaría la primera forma normal.",
                "La tabla intermedia es propia de las relaciones N a M.",
                "El esquema en estrella se basa precisamente en relaciones 1 a N entre dimensiones y hechos.",
            ],
            tags=["supuesto", "bloque-iii", "modelo-relacional"],
        ),
    ],
}
