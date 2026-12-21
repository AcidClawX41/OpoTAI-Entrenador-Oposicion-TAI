# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""1.ª parte · Tema I.7: Reglamento europeo de IA (RIA) y AESIA.

Texto verificado en boe.es a 21/12/2026: Reglamento (UE) 2024/1689 (DOUE-L-2024-81079), modificado
por el Reglamento (UE) 2026/1744 «Ómnibus digital sobre IA» (DOUE-L-2026-81147), y Real Decreto
729/2023 (BOE-A-2023-18911). Las preguntas con fechas llevan la etiqueta «caducable».
"""

from banco.comun import q

T = "I.7"
RIA = "Reglamento (UE) 2024/1689"
OMNIBUS = "Reglamento (UE) 2026/1744 (Ómnibus digital sobre IA)"

QUESTIONS = [
    q(
        T,
        "Según el artículo 3 del Reglamento (UE) 2024/1689 de inteligencia artificial, un «sistema de IA» es:",
        [
            "Un sistema basado en una máquina, diseñado para funcionar con distintos niveles de autonomía, que infiere de la información de entrada que recibe la manera de generar resultados de salida, como predicciones, contenidos, recomendaciones o decisiones.",
            "Cualquier programa informático que automatice una tarea administrativa siguiendo reglas definidas por personas.",
            "Un modelo entrenado con un gran volumen de datos mediante autosupervisión, capaz de realizar una gran variedad de tareas.",
            "Un sistema que supera el umbral de 10^25 operaciones de coma flotante en su entrenamiento.",
        ],
        "A",
        "El **art. 3.1** define el sistema de IA como un sistema **basado en una máquina**, con "
        "**distintos niveles de autonomía**, que puede mostrar **capacidad de adaptación** tras el "
        "despliegue y que **infiere** de la información de entrada cómo generar resultados de "
        "salida (predicciones, contenidos, recomendaciones o decisiones) que pueden influir en "
        "entornos físicos o virtuales. La clave es la **inferencia**: un programa que solo aplica "
        "reglas fijas escritas por personas no encaja en la definición.",
        [
            None,
            "La automatización con reglas definidas por personas no «infiere»; queda fuera de la definición.",
            "Es la definición de «modelo de IA de uso general» (art. 3.63), no la de sistema de IA.",
            "Ese umbral (art. 51.2) sirve para presumir que un modelo de uso general tiene riesgo sistémico.",
        ],
        refs=[f"{RIA}, art. 3.1"],
        tags=["ria", "definiciones"],
    ),
    q(
        T,
        "Un ministerio utiliza bajo su propia autoridad un sistema de IA desarrollado por una empresa para clasificar los escritos que recibe su registro. Según el Reglamento de IA, el ministerio es:",
        [
            "Proveedor del sistema de IA.",
            "Responsable del despliegue del sistema de IA.",
            "Importador del sistema de IA.",
            "Distribuidor del sistema de IA.",
        ],
        "B",
        "El **responsable del despliegue** (art. 3.4) es la persona física o jurídica, autoridad "
        "pública, órgano u organismo que **utiliza un sistema de IA bajo su propia autoridad**, "
        "salvo que se trate de una actividad personal no profesional. El **proveedor** (art. 3.3) "
        "es quien lo **desarrolla** (o encarga desarrollar) y lo introduce en el mercado o lo pone "
        "en servicio con su propio nombre o marca: aquí, la empresa.",
        [
            "El proveedor es quien desarrolla el sistema y lo comercializa o pone en servicio con su nombre: la empresa.",
            None,
            "El importador introduce en el mercado de la UE un sistema de un proveedor de fuera de la Unión.",
            "El distribuidor comercializa el sistema en la cadena de suministro sin ser proveedor ni importador.",
        ],
        refs=[f"{RIA}, art. 3.3 y 3.4"],
        tags=["ria", "definiciones", "responsable-del-despliegue"],
    ),
    q(
        T,
        "¿Cuál de los siguientes usos NO figura entre las prácticas de IA prohibidas por el artículo 5 del Reglamento de IA?",
        [
            "Evaluar o clasificar a las personas por su comportamiento social de forma que la puntuación resultante provoque un trato perjudicial injustificado.",
            "Crear o ampliar bases de datos de reconocimiento facial mediante la extracción no selectiva de imágenes faciales de internet o de circuitos cerrados de televisión.",
            "Inferir las emociones de una persona en el lugar de trabajo, salvo por motivos médicos o de seguridad.",
            "Evaluar la solvencia de las personas físicas o establecer su calificación crediticia.",
        ],
        "D",
        "La **evaluación de la solvencia** o calificación crediticia de personas físicas no está "
        "prohibida: es un sistema de **alto riesgo** del **anexo III, punto 5.b)** (salvo la "
        "detección de fraude financiero). Las otras tres son **prácticas prohibidas** del "
        "**art. 5.1**: la puntuación social (letra c), la extracción no selectiva de imágenes "
        "faciales (letra e) y la inferencia de emociones en el trabajo y en centros educativos "
        "(letra f).",
        [
            "Es la «puntuación ciudadana», prohibida por el art. 5.1.c).",
            "Está prohibida por el art. 5.1.e).",
            "Está prohibida por el art. 5.1.f), con la excepción de los motivos médicos o de seguridad.",
            None,
        ],
        refs=[f"{RIA}, art. 5.1 y anexo III, punto 5"],
        tags=["ria", "practicas-prohibidas", "pregunta-negativa"],
    ),
    q(
        T,
        "Según el Reglamento de IA, un sistema que infiere las emociones del alumnado en un centro educativo para medir su atención en clase:",
        [
            "Es de riesgo mínimo, sin obligaciones específicas.",
            "Solo exige informar al alumnado de que interactúa con un sistema de IA.",
            "Está prohibido, salvo que se instale por motivos médicos o de seguridad.",
            "Es de alto riesgo y puede usarse si supera una evaluación de la conformidad.",
        ],
        "C",
        "El **art. 5.1.f)** prohíbe introducir en el mercado, poner en servicio o usar sistemas de IA "
        "para **inferir las emociones** de una persona en los **lugares de trabajo** y en los "
        "**centros educativos**, excepto cuando el sistema se instale por **motivos médicos o de "
        "seguridad**. Fuera de esos dos entornos, el reconocimiento de emociones es de alto riesgo "
        "(anexo III, punto 1.c).",
        [
            "No es de riesgo mínimo: en centros educativos es una práctica prohibida.",
            "La transparencia del art. 50 no basta; el uso descrito está prohibido.",
            None,
            "El reconocimiento de emociones es de alto riesgo fuera del trabajo y de la educación; en estos dos entornos está prohibido.",
        ],
        refs=[f"{RIA}, art. 5.1.f) y anexo III, punto 1.c)"],
        tags=["ria", "practicas-prohibidas"],
    ),
    q(
        T,
        "¿Cuál de los siguientes sistemas de IA usados por una Administración pública es de alto riesgo según el anexo III del Reglamento de IA?",
        [
            "Un asistente que resume la normativa publicada en el BOE para el personal.",
            "Un filtro antispam del correo electrónico corporativo.",
            "Un traductor automático de las páginas informativas de la sede electrónica.",
            "Un sistema para evaluar si una persona tiene derecho a una prestación de asistencia pública, o para concederla, reducirla o retirarla.",
        ],
        "D",
        "El **anexo III, punto 5.a)** considera de alto riesgo los sistemas destinados a ser usados "
        "por las **autoridades públicas** (o en su nombre) para **evaluar la admisibilidad** de las "
        "personas a **prestaciones y servicios esenciales de asistencia pública**, incluida la "
        "sanitaria, y para **conceder, reducir, retirar o reclamar** esas prestaciones. Los otros "
        "tres usos son herramientas de apoyo sin efectos directos sobre derechos.",
        [
            "Un resumen de normativa para el personal no figura en el anexo III.",
            "Un filtro antispam es el ejemplo clásico de riesgo mínimo.",
            "La traducción automática de páginas informativas no está en el anexo III.",
            None,
        ],
        refs=[f"{RIA}, art. 6.2 y anexo III, punto 5.a)"],
        tags=["ria", "alto-riesgo", "anexo-iii"],
    ),
    q(
        T,
        "Según el artículo 50 del Reglamento de IA, los proveedores de un sistema de IA destinado a interactuar directamente con personas físicas, como un chatbot de atención a la ciudadanía, deben garantizar que:",
        [
            "El sistema se registre en la base de datos de la UE antes de su puesta en servicio.",
            "Las personas estén informadas de que interactúan con un sistema de IA, salvo que resulte evidente por el contexto.",
            "Una persona revise cada respuesta antes de enviarla.",
            "El sistema supere una evaluación de la conformidad por un organismo notificado.",
        ],
        "B",
        "El **art. 50.1** impone una **obligación de transparencia**: los sistemas que interactúan "
        "directamente con personas se diseñan de modo que estas **sepan que hablan con una IA**, "
        "salvo que resulte evidente para una persona razonablemente informada, atenta y "
        "perspicaz. Un chatbot informativo no es por sí mismo de alto riesgo, por lo que no le "
        "afectan el registro ni la evaluación de la conformidad.",
        [
            "El registro en la base de datos de la UE (arts. 49 y 71) es para los sistemas de alto riesgo del anexo III.",
            None,
            "El Reglamento no exige revisar cada respuesta de un chatbot; la supervisión humana del art. 14 es un requisito de los sistemas de alto riesgo.",
            "La evaluación de la conformidad es propia de los sistemas de alto riesgo, no de las obligaciones de transparencia.",
        ],
        refs=[f"{RIA}, art. 50.1"],
        tags=["ria", "transparencia", "chatbot"],
    ),
    q(
        T,
        "Los proveedores de sistemas de IA que generan contenido sintético de audio, imagen, vídeo o texto deben velar, según el artículo 50.2 del Reglamento de IA, por que:",
        [
            "Los resultados de salida estén marcados en un formato legible por máquina que permita detectar que han sido generados o manipulados artificialmente.",
            "El contenido generado se borre en un plazo máximo de 30 días.",
            "Ningún contenido generado pueda publicarse en internet.",
            "Cada resultado lo firme electrónicamente un empleado público.",
        ],
        "A",
        "El **art. 50.2** obliga a los proveedores de sistemas que generan contenido sintético a "
        "**marcar** los resultados **en un formato legible por máquina** para que pueda detectarse "
        "su origen artificial, con soluciones técnicas eficaces, interoperables, sólidas y "
        "fiables. Además, el art. 50.4 obliga a los responsables del despliegue a hacer público que "
        "una **ultrasuplantación** (deepfake) ha sido generada o manipulada artificialmente.",
        [
            None,
            "El Reglamento no fija ningún plazo de borrado del contenido generado.",
            "El Reglamento no prohíbe publicar contenido sintético; exige marcarlo y, en los deepfakes, informar de ello.",
            "La firma electrónica de empleados públicos no tiene relación con esta obligación.",
        ],
        refs=[f"{RIA}, art. 50.2 y 50.4"],
        tags=["ria", "transparencia", "contenido-sintetico"],
    ),
    q(
        T,
        "Según el artículo 51 del Reglamento de IA, se presume que un modelo de IA de uso general tiene capacidades de gran impacto, y por tanto riesgo sistémico, cuando la cantidad acumulada de cálculo usada para entrenarlo supera:",
        [
            "10^15 operaciones de coma flotante.",
            "10^20 operaciones de coma flotante.",
            "10^25 operaciones de coma flotante.",
            "10^30 operaciones de coma flotante.",
        ],
        "C",
        "El **art. 51.2** presume las **capacidades de gran impacto** cuando el cálculo acumulado de "
        "entrenamiento supera **10^25 FLOP** (operaciones de coma flotante). Esos modelos son de "
        "**riesgo sistémico** y tienen obligaciones adicionales (art. 55): evaluaciones, pruebas "
        "adversarias, notificación de incidentes graves y ciberseguridad. La Comisión puede "
        "modificar el umbral mediante actos delegados (art. 51.3).",
        [
            "Es una cifra inventada, muy inferior al umbral legal.",
            "Es una cifra inventada, inferior al umbral legal.",
            None,
            "Es una cifra inventada, superior al umbral legal.",
        ],
        refs=[f"{RIA}, arts. 51 y 55"],
        tags=["ria", "modelos-uso-general", "caducable"],
    ),
    q(
        T,
        "El incumplimiento de la prohibición de las prácticas de IA del artículo 5 puede sancionarse, según el artículo 99 del Reglamento de IA, con multas administrativas de hasta:",
        [
            "7 500 000 euros o el 1 % del volumen de negocios mundial anual, si esta cuantía fuese superior.",
            "15 000 000 euros o el 3 % del volumen de negocios mundial anual, si esta cuantía fuese superior.",
            "20 000 000 euros o el 4 % del volumen de negocios mundial anual, si esta cuantía fuese superior.",
            "35 000 000 euros o el 7 % del volumen de negocios mundial anual, si esta cuantía fuese superior.",
        ],
        "D",
        "El **art. 99.3** fija para las **prácticas prohibidas** multas de hasta **35 millones de "
        "euros o el 7 %** del volumen de negocios mundial total del ejercicio anterior, si esta "
        "cuantía es superior. El resto de obligaciones: hasta **15 M€ o el 3 %** (art. 99.4); "
        "información inexacta a las autoridades: hasta **7,5 M€ o el 1 %** (art. 99.5). En las "
        "pymes se aplica la menor de las dos cifras.",
        [
            "Es el límite por facilitar información inexacta, incompleta o engañosa (art. 99.5).",
            "Es el límite por incumplir otras obligaciones de los operadores (art. 99.4).",
            "Son las cifras máximas del RGPD (art. 83.5), no del Reglamento de IA.",
            None,
        ],
        refs=[f"{RIA}, art. 99.3 a 99.6"],
        tags=["ria", "sanciones"],
    ),
    q(
        T,
        "El Reglamento (UE) 2024/1689 entró en vigor el 1 de agosto de 2024. ¿Desde qué fecha son aplicables sus capítulos I y II, que incluyen la alfabetización en IA y las prácticas prohibidas del texto original?",
        [
            "Desde el 2 de febrero de 2025.",
            "Desde el 2 de agosto de 2025.",
            "Desde el 2 de agosto de 2026.",
            "Desde el 2 de diciembre de 2027.",
        ],
        "A",
        "Según el **art. 113, párrafo tercero, letra a)**, los **capítulos I y II** (disposiciones "
        "generales, con la alfabetización del art. 4, y prácticas prohibidas del art. 5) son "
        "aplicables desde el **2 de febrero de 2025**. El Reglamento (UE) 2026/1744 mantuvo esa "
        "fecha, salvo para las dos nuevas prácticas prohibidas que añadió, aplicables desde el "
        "2 de diciembre de 2026.",
        [
            None,
            "El 2/8/2025 empezaron a aplicarse, entre otros, el capítulo V (modelos de uso general) y la gobernanza.",
            "El 2/8/2026 es la fecha de aplicación general que fijaba el texto original.",
            "Es la fecha, fijada por el Ómnibus, en que se aplican las obligaciones de alto riesgo del anexo III.",
        ],
        refs=[f"{RIA}, art. 113", OMNIBUS],
        tags=["ria", "calendario", "caducable"],
    ),
    q(
        T,
        "Tras la modificación del Reglamento de IA por el Reglamento (UE) 2026/1744 («Ómnibus digital sobre IA»), ¿desde qué fecha son aplicables las obligaciones de los sistemas de alto riesgo clasificados como tales en virtud del artículo 6.2 y el anexo III?",
        [
            "Desde el 2 de agosto de 2026.",
            "Desde el 2 de diciembre de 2026.",
            "Desde el 2 de diciembre de 2027.",
            "Desde el 2 de agosto de 2030.",
        ],
        "C",
        "El Ómnibus dio nueva redacción al **art. 113, letra c)**: el capítulo III, secciones 1 a 3 "
        "(alto riesgo), se aplica desde el **2 de diciembre de 2027** a los sistemas del "
        "**art. 6.2 y el anexo III**, y desde el **2 de agosto de 2028** a los del **art. 6.1 y el "
        "anexo I** (productos regulados). El **2 de agosto de 2030** es el plazo máximo para que los "
        "sistemas de alto riesgo destinados a **autoridades públicas** ya en servicio se adapten "
        "(art. 111.2).",
        [
            "Era la fecha del texto original, aplazada por el Reglamento (UE) 2026/1744.",
            "Es la fecha de aplicación de las nuevas prácticas prohibidas añadidas por el Ómnibus.",
            None,
            "Es el plazo final para los sistemas de alto riesgo destinados a autoridades públicas introducidos antes (art. 111.2).",
        ],
        refs=[f"{RIA}, arts. 111.2 y 113 (redacción del {OMNIBUS})"],
        tags=["ria", "calendario", "omnibus", "caducable"],
    ),
    q(
        T,
        "El Reglamento (UE) 2026/1744 añadió al artículo 5 del Reglamento de IA nuevas prácticas prohibidas, aplicables desde el 2 de diciembre de 2026. ¿Cuál de ellas?",
        [
            "Los sistemas de IA que traducen automáticamente documentos oficiales sin revisión humana.",
            "Los sistemas que generan o manipulan imágenes, vídeos o audios realistas de las partes íntimas de una persona identificable, o de ella en actividades sexualmente explícitas, sin su consentimiento.",
            "Cualquier sistema de IA generativa de imágenes accesible al público.",
            "Los asistentes conversacionales que no indican las fuentes de sus respuestas.",
        ],
        "B",
        "El Ómnibus insertó en el **art. 5.1 las letras b bis) y b ter)**: se prohíben los sistemas "
        "que generan o manipulan **material íntimo o sexualmente explícito realista** de una "
        "persona identificable **sin su consentimiento** (los llamados «nudificadores») y los que "
        "generan **material de abuso sexual de menores**. Según el nuevo art. 113.a), se aplican "
        "desde el **2 de diciembre de 2026**.",
        [
            "La traducción automática no está prohibida ni es, por sí misma, de alto riesgo.",
            None,
            "La IA generativa no está prohibida en general: tiene obligaciones de transparencia (art. 50).",
            "No citar fuentes no es una práctica prohibida.",
        ],
        refs=[f"{RIA}, art. 5.1, letras b bis) y b ter), y art. 113.a) (redacción del {OMNIBUS})"],
        tags=["ria", "practicas-prohibidas", "omnibus", "caducable"],
    ),
    q(
        T,
        "Tras la nueva redacción que le dio el Reglamento (UE) 2026/1744, el artículo 4 del Reglamento de IA, sobre alfabetización en materia de IA, establece que:",
        [
            "Todo el personal que utilice sistemas de IA debe obtener una certificación oficial de alfabetización expedida por la Oficina de IA.",
            "Solo los proveedores de modelos de uso general con riesgo sistémico deben formar a su personal.",
            "La alfabetización en IA es voluntaria y corresponde únicamente a los Estados miembros.",
            "Proveedores y responsables del despliegue adoptarán medidas para apoyar la promoción de la alfabetización de su personal, sin estar obligados a garantizar un nivel concreto en ninguna persona.",
        ],
        "D",
        "El nuevo **art. 4.1** dispone que proveedores y responsables del despliegue «adoptarán "
        "medidas para **apoyar la promoción** de la alfabetización en materia de IA» de su personal, "
        "y aclara que **no se exige garantizar un nivel específico** de alfabetización de ninguna "
        "persona: es una obligación de medios. La Comisión publicará ejemplos prácticos y el "
        "Consejo de IA adoptará recomendaciones (art. 4.2 y 4.3).",
        [
            "El Reglamento no crea ninguna certificación oficial de alfabetización.",
            "La obligación afecta a todos los proveedores y responsables del despliegue de sistemas de IA.",
            "No es voluntaria: es una obligación (de medios) de proveedores y responsables del despliegue, con apoyo de la Comisión y los Estados.",
            None,
        ],
        refs=[f"{RIA}, art. 4 (redacción del {OMNIBUS})"],
        tags=["ria", "alfabetizacion", "omnibus", "caducable"],
    ),
    q(
        T,
        "Según el Real Decreto 729/2023, de 22 de agosto, por el que se aprueba su Estatuto, la Agencia Española de Supervisión de Inteligencia Artificial (AESIA) tiene su sede en:",
        ["Madrid.", "A Coruña.", "Barcelona.", "Granada."],
        "B",
        "El **art. 2 del Estatuto** fija la sede institucional de la **AESIA** en **A Coruña** "
        "(edificio La Terraza). La AESIA es una **agencia estatal** (entidad de derecho público de "
        "los arts. 108 bis a 108 sexies de la Ley 40/2015), con personalidad jurídica propia, "
        "adscrita a través de la **Secretaría de Estado de Digitalización e Inteligencia "
        "Artificial**, y su creación la autorizó la disposición adicional séptima de la Ley "
        "28/2022.",
        [
            "La sede no está en Madrid, aunque la Secretaría de Estado a la que se adscribe sí.",
            None,
            "Barcelona no es la sede de la AESIA.",
            "Granada no es la sede de la AESIA.",
        ],
        refs=["Real Decreto 729/2023, arts. 1 y 2"],
        tags=["aesia"],
    ),
    q(
        T,
        "Según el artículo 27 del Reglamento de IA, antes de desplegar un sistema de IA de alto riesgo del artículo 6.2, los responsables del despliegue que sean organismos de Derecho público deben:",
        [
            "Obtener la autorización previa de la Oficina de IA de la Comisión.",
            "Publicar el código fuente del sistema.",
            "Llevar a cabo una evaluación del impacto que su utilización puede tener en los derechos fundamentales.",
            "Inscribirse como proveedores del sistema.",
        ],
        "C",
        "El **art. 27** obliga a los responsables del despliegue que sean **organismos de Derecho "
        "público** o entidades privadas que prestan servicios públicos (y a los de ciertos sistemas "
        "de crédito y seguros) a realizar una **evaluación de impacto relativa a los derechos "
        "fundamentales** antes de desplegar un sistema de alto riesgo del art. 6.2 (salvo los de "
        "infraestructuras críticas del anexo III, punto 2). Puede apoyarse en la evaluación de "
        "impacto de protección de datos del art. 35 RGPD.",
        [
            "El Reglamento no exige una autorización previa de la Oficina de IA para desplegar un sistema.",
            "El Reglamento no obliga a publicar el código fuente.",
            None,
            "Usar un sistema no convierte al organismo en proveedor; sigue siendo responsable del despliegue.",
        ],
        refs=[f"{RIA}, art. 27"],
        tags=["ria", "derechos-fundamentales", "sector-publico"],
    ),
]

RESERVE = [
    q(
        T,
        "Según el artículo 57 del Reglamento de IA, en la redacción dada por el Reglamento (UE) 2026/1744, cada Estado miembro debe asegurarse de que sus autoridades competentes establezcan al menos un espacio controlado de pruebas para la IA a escala nacional operativo a más tardar:",
        [
            "El 2 de febrero de 2025.",
            "El 2 de agosto de 2026.",
            "El 2 de agosto de 2027.",
            "El 2 de agosto de 2030.",
        ],
        "C",
        "El Ómnibus modificó el **art. 57.1**: el **espacio controlado de pruebas** (sandbox) "
        "nacional debe estar operativo **a más tardar el 2 de agosto de 2027**; el texto original "
        "fijaba el 2 de agosto de 2026. Puede crearse junto con otros Estados miembros o cumplirse "
        "participando en uno existente con cobertura nacional equivalente.",
        [
            "Es la fecha de aplicación de los capítulos I y II.",
            "Era el plazo del texto original, ampliado por el Ómnibus.",
            None,
            "Es el plazo de adaptación de los sistemas de alto riesgo destinados a autoridades públicas.",
        ],
        refs=[f"{RIA}, art. 57.1 (redacción del {OMNIBUS})"],
        tags=["ria", "sandbox", "omnibus", "caducable"],
    ),
]
