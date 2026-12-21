# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""1.ª parte · Vocabulario técnico por áreas (15 preguntas). Autor: Eric Valls Gramunt."""

from banco.comun import q

QUESTIONS = [
    q(
        "vocabulario",
        "In the sentence *«Install the latest **driver** for the network card»*, the word *driver* means:",
        ("controlador", "Correcta: un *driver* es el software que permite al sistema operativo manejar un dispositivo."),
        [
            ("conductor", "Es el significado de *driver* fuera de la informática (quien conduce un vehículo)."),
            ("disco de arranque", "Un disco de arranque es un *boot disk*."),
            ("cable de red", "Un cable de red es un *network cable*."),
        ],
        "*Driver* es el **controlador** de un dispositivo. *Install the latest driver for the network card* → «Instale el controlador más reciente de la tarjeta de red».",
        tags=("hardware",),
    ),
    q(
        "vocabulario",
        "*«The service was unavailable for two hours due to a power **outage**.»* What does *outage* mean here?",
        ("corte o caída del servicio", "Correcta: *outage* es un corte o caída (aquí, del suministro eléctrico)."),
        [
            ("salida de emergencia", "Una salida de emergencia es un *emergency exit*."),
            ("sobrecarga de la red", "Una sobrecarga es un *overload*."),
            ("actualización programada", "Una actualización es un *update* o un *upgrade*."),
        ],
        "*Outage* significa **corte o caída**. *The service was unavailable for two hours due to a power outage* → «El servicio no estuvo disponible durante dos horas por un **corte** de luz».",
        tags=("redes", "servicio"),
    ),
    q(
        "vocabulario",
        "Which word completes the sentence? *«The new link doubles the available ___, so large files download much faster.»*",
        ("bandwidth", "Correcta: *bandwidth* (ancho de banda) es la capacidad de transmisión de un enlace."),
        [
            ("latency", "*Latency* (latencia) es el retardo; un enlace con más capacidad no la duplica ni hace que se descargue «el doble»."),
            ("firewall", "*Firewall* es un cortafuegos; no se duplica para descargar más rápido."),
            ("gateway", "*Gateway* es la pasarela o puerta de enlace; no es una magnitud que se duplique."),
        ],
        "*Bandwidth* es el **ancho de banda**. *The new link doubles the available bandwidth, so large files download much faster* → «El nuevo enlace duplica el ancho de banda disponible, así que los ficheros grandes se descargan mucho más rápido».",
        tags=("redes",),
    ),
    q(
        "vocabulario",
        "In a database, a **row** of a table is also called a:",
        ("record", "Correcta: cada fila de una tabla es un registro (*record* o *tuple*)."),
        [
            ("field", "*Field* (campo) es una columna, no una fila."),
            ("schema", "*Schema* (esquema) es la estructura de la base de datos."),
            ("query", "*Query* (consulta) es una petición de datos."),
        ],
        "En una tabla, cada **fila** (*row*) es un **registro** (*record*) y cada **columna** (*column*) corresponde a un **campo** (*field*). Ojo: aquí *record* no es «recuerdo».",
        tags=("bases-de-datos",),
    ),
    q(
        "vocabulario",
        "*«No permanent fix is available yet, but there is a **workaround**: restart the print spooler.»* *Workaround* means:",
        ("solución provisional", "Correcta: un *workaround* evita el problema sin resolver su causa."),
        [
            ("causa raíz del problema", "La causa raíz es la *root cause*."),
            ("parche definitivo", "Un parche definitivo es un *permanent fix* o *patch*; la frase dice justo que aún no existe."),
            ("ventana de mantenimiento", "Una ventana de mantenimiento es una *maintenance window*."),
        ],
        "*Workaround* es una **solución provisional**. Traducción: «Todavía no hay una solución definitiva, pero existe una **alternativa provisional**: reiniciar la cola de impresión». En ITIL, los problemas conocidos con *workaround* se registran como errores conocidos.",
        tags=("servicio", "itil"),
    ),
    q(
        "vocabulario",
        "Which is the correct Spanish translation of *«The update must be applied during the next **maintenance window**»*?",
        (
            "La actualización debe aplicarse en la próxima ventana de mantenimiento.",
            "Correcta: *maintenance window* es el periodo acordado para hacer intervenciones planificadas.",
        ),
        [
            ("La actualización debe aplicarse en la próxima ventana del sistema de mantenimiento.", "Traduce mal la colocación: no se refiere a una ventana de la interfaz de un sistema."),
            ("La actualización podría aplicarse en la siguiente ventana de mantenimiento.", "*Must* expresa obligación (debe), no posibilidad (podría)."),
            ("La actualización se aplicó durante la última ventana de mantenimiento.", "Cambia el tiempo verbal y el momento: *must be applied* (debe aplicarse) y *next* (próxima)."),
        ],
        "*Maintenance window* es la **ventana de mantenimiento**, el intervalo pactado para trabajos planificados. *Must be applied* es una pasiva con modal de obligación: «debe aplicarse».",
        tags=("servicio",),
    ),
    q(
        "vocabulario",
        "A **spare part** is:",
        ("a replacement part kept in stock", "Correcta: *spare part* = pieza de repuesto."),
        [
            ("a part that is broken", "Una pieza averiada es una *faulty part* o *defective part*."),
            ("a part that is not used by the system", "*Spare* aquí significa «de repuesto», no «sin uso»."),
            ("a part that is sold separately", "Algo que se vende aparte se dice *sold separately*."),
        ],
        "*Spare part* = **pieza de repuesto**: una pieza que se guarda para sustituir a otra (*a replacement part kept in stock*).",
        tags=("hardware",),
    ),
    q(
        "vocabulario",
        "*«The login page returned an error because the TLS **certificate had expired**.»* The underlined part means:",
        ("el certificado había caducado", "Correcta: *had expired* es pasado perfecto de *expire* (caducar)."),
        [
            ("el certificado se había revocado", "Revocar es *to revoke*."),
            ("el certificado no era de confianza", "No ser de confianza es *not trusted* o *untrusted*."),
            ("el certificado caducará pronto", "Es futuro (*will expire soon*); el original está en pasado perfecto."),
        ],
        "*Had expired* → **había caducado**. Traducción completa: «La página de inicio de sesión devolvió un error porque el certificado TLS había caducado».",
        tags=("ciberseguridad",),
    ),
    q(
        "vocabulario",
        "In software development, a **release** is:",
        ("a version made available to users", "Correcta: *release* = versión publicada o entrega."),
        [
            ("an error that stops the program", "Un error que detiene el programa es un *crash*."),
            ("a copy of the source code for testing", "Una copia del código para trabajar en paralelo es una rama (*branch*)."),
            ("a request to add code to the main branch", "Eso es una *pull request* o *merge request*."),
        ],
        "*Release* es la **versión publicada** (*a version made available to users*). Por eso *release notes* son las **notas de la versión**.",
        tags=("desarrollo",),
    ),
    q(
        "vocabulario",
        "*«This function is **deprecated** and will be removed in version 5.»* *Deprecated* means:",
        ("obsoleta, en desuso (se retirará)", "Correcta: *deprecated* avisa de que algo sigue funcionando pero se eliminará."),
        [
            ("defectuosa, con errores conocidos", "Defectuoso es *faulty* o *buggy*."),
            ("eliminada en esta versión", "Si ya estuviera eliminada sería *removed*; la frase dice que *will be removed* (se eliminará)."),
            ("depreciada (que ha perdido valor)", "Es un falso amigo: perder valor es *to depreciate*."),
        ],
        "*Deprecated* = **obsoleto, en desuso**: aún existe, pero se desaconseja y desaparecerá. Traducción: «Esta función está **obsoleta** y se eliminará en la versión 5».",
        tags=("desarrollo",),
    ),
    q(
        "vocabulario",
        "Which word means *«cifrado»*?",
        ("encryption", "Correcta: *encryption* = cifrado; *decryption* = descifrado."),
        [
            ("encoding", "*Encoding* es codificación (por ejemplo, UTF-8 o Base64), que no protege la confidencialidad."),
            ("hashing", "*Hashing* es el cálculo de un resumen (*hash*) de un solo sentido."),
            ("signature", "*Signature* es la firma (digital)."),
        ],
        "**Cifrado** = *encryption* (*encrypt*, *decrypt*). No hay que confundirlo con *encoding* (codificación, reversible y sin clave) ni con *hashing* (función resumen, irreversible).",
        tags=("ciberseguridad",),
    ),
    q(
        "vocabulario",
        "*«Please **raise a ticket** with the service desk.»* means:",
        ("Abra una incidencia en el centro de soporte.", "Correcta: *raise* (o *log*) *a ticket* = abrir una incidencia."),
        [
            ("Suba la prioridad de la incidencia.", "Subir la prioridad es *raise the priority* o *escalate*; aquí el objeto es *a ticket*."),
            ("Compre una entrada en el mostrador.", "Interpreta *ticket* como «entrada» y *desk* como «mostrador», fuera del contexto TI."),
            ("Cierre la incidencia con el centro de soporte.", "Cerrar es *close*."),
        ],
        "*To raise a ticket* = **abrir (registrar) una incidencia**. *Service desk* = centro de servicio al usuario. Traducción: «Por favor, abra una incidencia con el centro de soporte».",
        tags=("servicio", "itil"),
    ),
    q(
        "vocabulario",
        "*«The **throughput** of the storage array dropped by 40 % after the firmware update.»* *Throughput* is:",
        ("el caudal de datos por unidad de tiempo", "Correcta: *throughput* es el rendimiento efectivo (caudal)."),
        [
            ("el tiempo de respuesta de cada operación", "Eso es la latencia o el tiempo de respuesta (*latency*, *response time*)."),
            ("la capacidad total de almacenamiento", "La capacidad es *capacity*."),
            ("el número de discos averiados", "Discos averiados = *failed disks*."),
        ],
        "*Throughput* = **caudal, rendimiento efectivo** (datos u operaciones por segundo). Traducción: «El caudal de la cabina de almacenamiento cayó un 40 % tras actualizar el firmware».",
        tags=("hardware", "redes"),
    ),
    q(
        "vocabulario",
        "At an airport, which system shows departures and arrivals on screens?",
        ("the flight information display system (FIDS)", "Correcta: FIDS = sistema de información de vuelos en pantallas."),
        [
            ("the baggage handling system", "Es el sistema de tratamiento de equipajes."),
            ("the instrument landing system (ILS)", "El ILS es una ayuda radioeléctrica para el aterrizaje."),
            ("the uninterruptible power supply (UPS)", "Un UPS es un SAI (alimentación ininterrumpida)."),
        ],
        "El **FIDS** (*flight information display system*) muestra las salidas y llegadas en las pantallas del aeropuerto; es un sistema crítico que suelen mantener los técnicos de informática de Aena.",
        tags=("aeropuertos",),
    ),
    q(
        "vocabulario",
        "Choose the best translation of *«The cloud provider guarantees that each **workload** can **scale out** automatically.»*",
        (
            "El proveedor de nube garantiza que cada carga de trabajo pueda escalar horizontalmente de forma automática.",
            "Correcta: *workload* = carga de trabajo; *scale out* = escalar horizontalmente (añadir instancias).",
        ),
        [
            (
                "El proveedor de nube garantiza que cada carga de trabajo pueda escalar verticalmente de forma automática.",
                "Escalar verticalmente (más CPU o memoria en la misma máquina) es *scale up*.",
            ),
            (
                "El proveedor de nube garantiza que cada trabajador pueda salir de la escala automáticamente.",
                "Traducción literal sin sentido: *workload* no es «trabajador» ni *scale out* «salir de la escala».",
            ),
            (
                "El proveedor de nube recomienda que cada carga de trabajo se reduzca automáticamente.",
                "*Guarantees* es «garantiza», no «recomienda», y *scale out* es crecer, no reducirse (*scale in*).",
            ),
        ],
        "*Scale out* = **escalar horizontalmente** (añadir nodos); *scale up* = verticalmente (más recursos al mismo nodo); *scale in* = quitar nodos. *Workload* = **carga de trabajo**.",
        tags=("cloud",),
    ),
]
