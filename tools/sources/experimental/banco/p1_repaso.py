# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""1.ª parte · Repaso general de otros temas del programa y reservas."""

from banco.comun import q

QUESTIONS = [
    q(
        "I.7",
        "Según el artículo 22 del Reglamento General de Protección de Datos (RGPD), todo interesado tiene derecho a:",
        [
            "Que todas las decisiones administrativas que le afecten las adopte un sistema automatizado, para garantizar la imparcialidad.",
            "No ser objeto de una decisión basada únicamente en el tratamiento automatizado, incluida la elaboración de perfiles, que produzca efectos jurídicos en él o le afecte significativamente de modo similar.",
            "Conocer el código fuente de cualquier algoritmo que trate sus datos.",
            "Que sus datos nunca se utilicen para entrenar sistemas de inteligencia artificial.",
        ],
        "B",
        "El **art. 22.1 RGPD** reconoce el derecho a **no ser objeto de decisiones basadas "
        "únicamente en el tratamiento automatizado** (incluida la elaboración de perfiles) con "
        "efectos jurídicos o significativos. No se aplica si la decisión es necesaria para un "
        "**contrato**, está **autorizada por el Derecho** con garantías adecuadas o se basa en el "
        "**consentimiento explícito** (art. 22.2); en esos casos debe garantizarse, entre otras "
        "cosas, el derecho a obtener **intervención humana** e impugnar la decisión.",
        [
            "Es al revés: el RGPD protege frente a las decisiones exclusivamente automatizadas.",
            None,
            "El RGPD no reconoce un derecho general a conocer el código fuente.",
            "El RGPD no prohíbe en general ese uso; exige una base jurídica y el resto de garantías.",
        ],
        refs=["Reglamento (UE) 2016/679 (RGPD), art. 22"],
        tags=["rgpd", "decisiones-automatizadas", "repaso"],
    ),
    q(
        "IV.7",
        "El establecimiento de una conexión TCP (three-way handshake) sigue la secuencia de segmentos:",
        ["SYN, ACK, FIN.", "SYN, SYN-ACK, RST.", "ACK, SYN, SYN-ACK.", "SYN, SYN-ACK, ACK."],
        "D",
        "En el **saludo en tres pasos** el cliente envía **SYN** (con su número de secuencia "
        "inicial), el servidor responde **SYN-ACK** (su número inicial y el acuse del del cliente) y "
        "el cliente confirma con **ACK**. El cierre ordenado usa segmentos **FIN** y **RST** aborta "
        "la conexión.",
        [
            "FIN cierra la conexión; no forma parte del establecimiento.",
            "RST aborta o rechaza la conexión; el tercer paso es un ACK.",
            "El primer segmento es siempre SYN, no ACK.",
            None,
        ],
        refs=["RFC 9293 (TCP)"],
        tags=["tcp", "repaso"],
    ),
    q(
        "III.3",
        "En una consulta SQL con GROUP BY, la cláusula que permite filtrar los grupos según el resultado de una función de agregación, como COUNT(*) > 10, es:",
        ["HAVING.", "WHERE.", "ORDER BY.", "DISTINCT."],
        "A",
        "**WHERE** filtra **filas** antes de agrupar y no admite funciones de agregación; "
        "**HAVING** filtra **grupos** después de agrupar, por lo que sí puede usar agregados: "
        "`GROUP BY provincia HAVING COUNT(*) > 10`. El orden lógico es FROM → WHERE → GROUP BY → "
        "HAVING → SELECT → ORDER BY.",
        [
            None,
            "WHERE actúa antes de agrupar y no puede usar funciones de agregación.",
            "ORDER BY ordena el resultado; no filtra.",
            "DISTINCT elimina filas duplicadas del resultado; no filtra por agregados.",
        ],
        tags=["sql", "repaso"],
    ),
    q(
        "II.5",
        "En las propiedades ACID de las transacciones de un SGBD, la atomicidad garantiza que:",
        [
            "Los cambios de una transacción confirmada sobreviven a una caída del sistema.",
            "Las transacciones concurrentes no ven los resultados intermedios de las demás.",
            "Se ejecutan todas las operaciones de la transacción o ninguna.",
            "La base de datos pasa de un estado válido a otro que respeta las restricciones de integridad.",
        ],
        "C",
        "**ACID**: **atomicidad** (todo o nada: si algo falla se deshace la transacción completa), "
        "**consistencia** (de un estado válido a otro válido), **aislamiento** (las transacciones "
        "concurrentes no interfieren) y **durabilidad** (lo confirmado persiste aunque falle el "
        "sistema). Los sistemas OLTP dependen de estas propiedades.",
        [
            "Es la durabilidad.",
            "Es el aislamiento.",
            None,
            "Es la consistencia.",
        ],
        tags=["sgbd", "acid", "repaso"],
    ),
    q(
        "IV.5",
        "¿Cuál de los siguientes algoritmos NO es una función resumen (hash) criptográfica?",
        ["SHA-256.", "SHA-3.", "BLAKE2.", "AES."],
        "D",
        "**AES** es un algoritmo de **cifrado simétrico** por bloques: transforma los datos con una "
        "clave y permite descifrarlos. **SHA-256** (familia SHA-2), **SHA-3** y **BLAKE2** son "
        "**funciones resumen**: producen un valor de longitud fija, no son reversibles y se usan "
        "para comprobar la **integridad** y en la firma electrónica.",
        [
            "SHA-256 es una función resumen de la familia SHA-2.",
            "SHA-3 es la función resumen normalizada por el NIST en 2015 (FIPS 202).",
            "BLAKE2 es una función resumen criptográfica.",
            None,
        ],
        tags=["criptografia", "hash", "repaso", "pregunta-negativa"],
    ),
    q(
        "II.3",
        "¿Qué estructura de datos sigue la política LIFO (el último en entrar es el primero en salir)?",
        ["La pila.", "La cola.", "El árbol binario de búsqueda.", "La tabla hash."],
        "A",
        "La **pila** (stack) solo permite insertar (**push**) y extraer (**pop**) por un extremo, la "
        "cima: el último elemento en entrar es el primero en salir (**LIFO**). La **cola** sigue la "
        "política **FIFO**. Las pilas se usan, por ejemplo, en la gestión de las llamadas a "
        "subprogramas y en la evaluación de expresiones.",
        [
            None,
            "La cola es FIFO: el primero en entrar es el primero en salir.",
            "Un árbol binario de búsqueda ordena por clave, no por orden de llegada.",
            "Una tabla hash accede por clave mediante una función de dispersión.",
        ],
        tags=["estructuras-de-datos", "repaso"],
    ),
]

RESERVE = [
    q(
        "II.6",
        "Un subconjunto de un almacén de datos orientado a un área o departamento concreto (por ejemplo, solo los datos de recursos humanos) se denomina:",
        ["Data lake.", "Data mart.", "Staging area.", "Sistema OLTP."],
        "B",
        "Un **data mart** (mercado de datos) es un almacén **departamental** o temático, más pequeño "
        "que el data warehouse corporativo, diseñado para un grupo de usuarios concreto. Puede "
        "alimentarse del almacén corporativo (enfoque de Inmon) o construirse primero y "
        "conectarse por dimensiones conformadas (enfoque de Kimball).",
        [
            "Un data lake guarda grandes volúmenes de datos en bruto y en su formato original.",
            None,
            "El área de preparación (staging) es una zona intermedia del proceso ETL, no un almacén para los usuarios.",
            "Un sistema OLTP soporta la operativa transaccional, no el análisis departamental.",
        ],
        tags=["data-mart", "bi"],
    ),
]
