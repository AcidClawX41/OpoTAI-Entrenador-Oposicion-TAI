# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""1.ª parte · Tema III.9: metodologías clásicas y ágiles, integración y entrega continuas."""

from banco.comun import q

T = "III.9"

QUESTIONS = [
    q(
        T,
        "¿Cuál de los siguientes NO es uno de los cuatro valores del Manifiesto Ágil (2001)?",
        [
            "Individuos e interacciones sobre procesos y herramientas.",
            "Software funcionando sobre documentación extensiva.",
            "Colaboración con el cliente sobre negociación contractual.",
            "Planificación detallada al inicio sobre adaptación al cambio.",
        ],
        "D",
        "El **Manifiesto Ágil** valora: **individuos e interacciones** sobre procesos y "
        "herramientas; **software funcionando** sobre documentación extensiva; **colaboración con "
        "el cliente** sobre negociación contractual; y **respuesta ante el cambio** sobre seguir un "
        "plan. La opción D invierte el cuarto valor.",
        [
            "Es el primer valor del Manifiesto.",
            "Es el segundo valor del Manifiesto.",
            "Es el tercer valor del Manifiesto.",
            None,
        ],
        refs=["Manifiesto por el Desarrollo Ágil de Software (2001)"],
        tags=["agil", "manifiesto-agil", "pregunta-negativa"],
    ),
    q(
        T,
        "Según la Guía de Scrum (2020), ¿quién es responsable de ordenar los elementos de la pila del producto (Product Backlog) para maximizar el valor?",
        ["El Scrum Master.", "El Product Owner.", "Los Developers, por votación.", "El cliente, directamente."],
        "B",
        "La Guía de Scrum define tres responsabilidades: **Product Owner**, **Scrum Master** y "
        "**Developers**. El **Product Owner** maximiza el valor del producto y es quien gestiona y "
        "**ordena la pila del producto**; puede delegar trabajo, pero sigue siendo el responsable. "
        "El Scrum Master vela por la eficacia del equipo y por que se entienda Scrum.",
        [
            "El Scrum Master facilita y elimina impedimentos, pero no ordena la pila del producto.",
            None,
            "Los Developers deciden cómo convertir los elementos en incremento, no su orden de valor.",
            "Las partes interesadas influyen a través del Product Owner, que es una sola persona.",
        ],
        refs=["Guía de Scrum (noviembre de 2020)"],
        tags=["scrum", "agil"],
    ),
    q(
        T,
        "En Scrum, el Daily Scrum es un evento:",
        [
            "De hasta una hora, en el que el Product Owner presenta el incremento a las partes interesadas.",
            "Que solo se celebra el último día del sprint.",
            "De 15 minutos para los Developers, en el que inspeccionan el progreso hacia el objetivo del sprint y adaptan la pila del sprint.",
            "En el que el Scrum Master asigna las tareas del día a cada desarrollador.",
        ],
        "C",
        "El **Daily Scrum** es un evento de **15 minutos** para los **Developers**, cada día del "
        "sprint, para **inspeccionar el progreso** hacia el **objetivo del sprint** y adaptar la "
        "**pila del sprint**. Los equipos Scrum son autogestionados: nadie asigna tareas desde "
        "fuera. La presentación del incremento a las partes interesadas es la **Sprint Review**.",
        [
            "Describe la Sprint Review, que se celebra al final del sprint.",
            "Se celebra todos los días del sprint.",
            None,
            "En Scrum los Developers se autogestionan; el Scrum Master no reparte tareas.",
        ],
        refs=["Guía de Scrum (noviembre de 2020)"],
        tags=["scrum", "eventos"],
    ),
    q(
        T,
        "Según la Guía de Scrum, la duración de un sprint es:",
        [
            "Fija, de un mes o menos, para crear coherencia.",
            "Variable: el sprint termina cuando se completan todos los elementos planificados.",
            "De seis semanas como mínimo.",
            "Libre, siempre que no supere un trimestre.",
        ],
        "A",
        "Los sprints son **eventos de duración fija de un mes o menos**; uno nuevo empieza nada "
        "más terminar el anterior. Contienen la **Sprint Planning**, los **Daily Scrums**, la "
        "**Sprint Review** y la **Sprint Retrospective**. Solo el Product Owner puede cancelar un "
        "sprint, si su objetivo queda obsoleto.",
        [
            None,
            "La duración no se alarga para terminar el trabajo: el sprint es de duración fija.",
            "El máximo es un mes; no hay un mínimo de seis semanas.",
            "Un trimestre supera el máximo de un mes.",
        ],
        refs=["Guía de Scrum (noviembre de 2020)"],
        tags=["scrum", "sprint"],
    ),
    q(
        T,
        "¿Cuál es una práctica fundamental del método Kanban aplicado al desarrollo de software?",
        [
            "Trabajar en iteraciones de duración fija con una planificación al inicio de cada una.",
            "Programar siempre en parejas.",
            "Redactar toda la especificación de requisitos antes de empezar.",
            "Visualizar el flujo de trabajo en un tablero y limitar el trabajo en curso (WIP) en cada columna.",
        ],
        "D",
        "**Kanban** gestiona el trabajo como un **flujo continuo**: lo **visualiza** en un tablero, "
        "**limita el trabajo en curso (WIP)** por estado para detectar cuellos de botella y mide el "
        "**tiempo de ciclo** y el de entrega (lead time). No prescribe iteraciones de duración "
        "fija ni roles concretos.",
        [
            "Las iteraciones de duración fija son propias de Scrum, no de Kanban.",
            "La programación en parejas es una práctica de Extreme Programming (XP).",
            "La especificación completa al inicio es propia de los enfoques clásicos, como la cascada.",
            None,
        ],
        tags=["kanban", "agil"],
    ),
    q(
        T,
        "¿Cuál es el principal inconveniente del modelo de ciclo de vida en cascada?",
        [
            "Que no genera documentación.",
            "Que el cliente no ve el producto en funcionamiento hasta fases avanzadas y los cambios tardíos en los requisitos resultan muy costosos.",
            "Que obliga a entregar software cada dos semanas.",
            "Que exige automatizar todas las pruebas.",
        ],
        "B",
        "En la **cascada** las fases (requisitos, análisis, diseño, codificación, pruebas, "
        "implantación) se suceden **secuencialmente** y cada una parte del resultado de la "
        "anterior. Es fácil de planificar y documentar, pero el producto funcionando llega **tarde** "
        "y un **cambio de requisitos** detectado en pruebas obliga a rehacer fases ya cerradas.",
        [
            "Es justo al revés: es un modelo muy documentado, con entregables al final de cada fase.",
            None,
            "Las entregas frecuentes son propias de los métodos ágiles.",
            "La cascada no exige automatizar las pruebas.",
        ],
        tags=["cascada", "metodologias-clasicas"],
    ),
    q(
        T,
        "El modelo de ciclo de vida en espiral, propuesto por Barry Boehm, se caracteriza por:",
        [
            "Incluir un análisis de riesgos explícito en cada vuelta de la espiral.",
            "Prescindir de la planificación.",
            "Desarrollar todo el sistema en una única iteración.",
            "No admitir prototipos.",
        ],
        "A",
        "El **modelo en espiral** (Boehm, 1986) es **iterativo** y está **dirigido por el riesgo**: "
        "cada vuelta pasa por la determinación de objetivos, el **análisis y la reducción de "
        "riesgos** (a menudo con **prototipos**), el desarrollo y la planificación de la vuelta "
        "siguiente.",
        [
            None,
            "Cada vuelta termina precisamente con la planificación de la siguiente.",
            "Es iterativo: el sistema crece en sucesivas vueltas.",
            "Usa prototipos con frecuencia para reducir riesgos.",
        ],
        tags=["espiral", "metodologias-clasicas"],
    ),
    q(
        T,
        "En la metodología Métrica versión 3, ¿en qué proceso se genera el código, se realizan las pruebas unitarias, de integración y del sistema y se elaboran los manuales de usuario?",
        [
            "Análisis del Sistema de Información (ASI).",
            "Diseño del Sistema de Información (DSI).",
            "Construcción del Sistema de Información (CSI).",
            "Implantación y Aceptación del Sistema (IAS).",
        ],
        "C",
        "Los procesos principales de **Métrica v3** son: Planificación de Sistemas de Información "
        "(**PSI**), Estudio de Viabilidad (**EVS**), Análisis (**ASI**), Diseño (**DSI**), "
        "**Construcción (CSI)**, Implantación y Aceptación (**IAS**) y Mantenimiento (**MSI**). En "
        "la **CSI** se genera el código, se ejecutan las pruebas unitarias, de integración y del "
        "sistema y se elaboran los manuales de usuario.",
        [
            "En el ASI se especifican los requisitos y los modelos de análisis.",
            "En el DSI se define la arquitectura y el diseño detallado, incluida la especificación de las pruebas.",
            None,
            "En la IAS se realizan las pruebas de implantación y de aceptación y el paso a producción.",
        ],
        refs=["Métrica versión 3 (Consejo Superior de Administración Electrónica)"],
        tags=["metrica-v3", "metodologias-clasicas"],
    ),
    q(
        T,
        "La integración continua (continuous integration) es una práctica en la que:",
        [
            "Cada desarrollador trabaja meses en su rama y lo integra todo al final del proyecto.",
            "El código se despliega en producción sin ningún tipo de prueba.",
            "Un equipo de operaciones integra manualmente el código una vez al mes.",
            "Los desarrolladores integran sus cambios en el repositorio común con frecuencia y cada integración se verifica con una compilación y pruebas automáticas.",
        ],
        "D",
        "En la **integración continua** los cambios se **integran a menudo** (al menos a diario) en "
        "la rama común y cada integración dispara una **canalización (pipeline)** automática que "
        "compila, ejecuta las **pruebas** y analiza el código, para detectar errores pronto. "
        "Herramientas habituales: **Jenkins**, **GitLab CI/CD** y **GitHub Actions**.",
        [
            "Es justo lo que la integración continua evita: las integraciones tardías y masivas.",
            "La integración continua se basa precisamente en verificar cada cambio con pruebas automáticas.",
            "La integración continua es frecuente y automatizada, no manual y mensual.",
            None,
        ],
        tags=["integracion-continua", "ci-cd"],
    ),
    q(
        T,
        "¿Qué diferencia la entrega continua (continuous delivery) del despliegue continuo (continuous deployment)?",
        [
            "En la entrega continua no se ejecutan pruebas automáticas.",
            "En la entrega continua cada cambio queda listo para producción, pero el paso a producción requiere una aprobación manual; en el despliegue continuo se despliega automáticamente.",
            "El despliegue continuo solo se aplica a aplicaciones móviles.",
            "Son sinónimos.",
        ],
        "B",
        "Ambas parten de la integración continua. En la **entrega continua** todo cambio que supera "
        "la canalización queda en un estado **desplegable**, pero alguien decide **cuándo** pasa a "
        "producción (aprobación manual). En el **despliegue continuo** ese paso también es "
        "**automático**: cada cambio que supera las pruebas llega a producción sin intervención "
        "humana.",
        [
            "Las dos se apoyan en pruebas automáticas.",
            None,
            "El despliegue continuo se aplica a cualquier tipo de aplicación.",
            "No son sinónimos: difieren en si el paso a producción es manual o automático.",
        ],
        tags=["entrega-continua", "despliegue-continuo", "ci-cd"],
    ),
]

RESERVE = [
    q(
        T,
        "En GitLab, la canalización de integración y despliegue continuos de un proyecto se define, por defecto, en el fichero:",
        ["Jenkinsfile.", ".gitlab-ci.yml", "pom.xml", ".github/workflows/ci.yml"],
        "B",
        "**GitLab CI/CD** lee por defecto el fichero **`.gitlab-ci.yml`** de la raíz del "
        "repositorio, en YAML, con las **etapas (stages)** y los **trabajos (jobs)** de la "
        "canalización. **Jenkins** usa un **Jenkinsfile** (Groovy) y **GitHub Actions**, ficheros "
        "YAML en **`.github/workflows/`**.",
        [
            "El Jenkinsfile define las canalizaciones de Jenkins.",
            None,
            "pom.xml es el descriptor de proyecto de Maven.",
            "Es la ubicación de los flujos de trabajo de GitHub Actions.",
        ],
        tags=["gitlab-ci", "ci-cd"],
    ),
]
