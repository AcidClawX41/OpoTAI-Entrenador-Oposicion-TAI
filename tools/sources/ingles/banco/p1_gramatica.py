# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""1.ª parte · Gramática para leer documentación técnica (25 preguntas). Autor: Eric Valls Gramunt."""

from banco.comun import q

RFC2119 = "RFC 2119 y RFC 8174 (palabras clave de requisitos)"

QUESTIONS = [
    # --- Voz pasiva -------------------------------------------------------------------------
    q(
        "gramatica",
        "Complete: *«Log files ___ every night and kept for 30 days.»*",
        ("are rotated", "Correcta: pasiva de presente (*be* + participio) para una acción habitual."),
        [
            ("is rotated", "Falla la concordancia: el sujeto *log files* es plural y pide *are*."),
            ("are rotate", "Tras *are* va el participio (*rotated*), no el infinitivo."),
            ("are rotating", "Presente continuo activo: no casa con *and kept*, que exige la misma pasiva (*are rotated… and kept*)."),
        ],
        "Pasiva de presente: *are* + participio *rotated*, coordinada con *kept* (*are rotated… and [are] kept*). Traducción: «Los ficheros de registro **se rotan** cada noche y se conservan 30 días». En español, mejor la pasiva refleja.",
        tags=("pasiva",),
    ),
    q(
        "gramatica",
        "*«The vulnerability **has been fixed** in version 4.2.1.»* means:",
        ("La vulnerabilidad se ha corregido en la versión 4.2.1.", "Correcta: presente perfecto pasivo, acción ya terminada."),
        [
            ("La vulnerabilidad se corregirá en la versión 4.2.1.", "Eso sería futuro: *will be fixed*."),
            ("La vulnerabilidad se está corrigiendo en la versión 4.2.1.", "Eso sería presente continuo: *is being fixed*."),
            ("La vulnerabilidad debería corregirse en la versión 4.2.1.", "Eso sería un modal: *should be fixed*."),
        ],
        "*Has been* + participio = presente perfecto **pasivo**: la acción ya está hecha. Traducción: «La vulnerabilidad **se ha corregido** en la versión 4.2.1». Es la fórmula típica de las notas de versión.",
        tags=("pasiva", "tiempos-verbales"),
    ),
    q(
        "gramatica",
        "Which sentence is the **passive** form of *«The administrator changed the password»*?",
        ("The password was changed by the administrator.", "Correcta: pasado simple pasivo (*was* + participio) con agente introducido por *by*."),
        [
            ("The password has changed the administrator.", "Invierte sujeto y objeto en activa: el sentido cambia por completo."),
            ("The password was changing by the administrator.", "*Was changing* es pasado continuo activo, no pasiva."),
            ("The administrator was changed the password.", "Estructura incorrecta: el sujeto de la pasiva debe ser *the password*."),
        ],
        "Pasiva: el objeto de la activa (*the password*) pasa a sujeto, el verbo va con *be* en el mismo tiempo (*was*) + participio (*changed*) y el agente con *by*. Traducción: «El administrador cambió la contraseña».",
        tags=("pasiva",),
    ),
    q(
        "gramatica",
        "*«Your request **is being processed**.»* The best translation is:",
        ("Su solicitud se está tramitando.", "Correcta: presente continuo pasivo, acción en curso."),
        [
            ("Su solicitud ha sido tramitada.", "Eso es *has been processed*."),
            ("Su solicitud será tramitada.", "Eso es *will be processed*."),
            ("Su solicitud se tramita siempre.", "Eso es presente simple (*is processed*) con idea de hábito."),
        ],
        "*Is being* + participio = presente **continuo pasivo**: la acción se está produciendo ahora. Traducción: «Su solicitud **se está tramitando**».",
        tags=("pasiva",),
    ),
    q(
        "gramatica",
        "Complete the policy: *«Passwords must ___ at least every 90 days.»*",
        ("be changed", "Correcta: modal + *be* + participio (pasiva con modal)."),
        [
            ("changed", "Tras un modal va el infinitivo sin *to*; aquí, el de la pasiva: *be changed*."),
            ("to be changed", "Tras *must* no se pone *to*."),
            ("been changed", "*Must been* no es una forma correcta; sería *must have been* (deducción sobre el pasado)."),
        ],
        "Pasiva con modal: *must* + ***be*** + participio. Traducción: «Las contraseñas **deben cambiarse** al menos cada 90 días».",
        tags=("pasiva", "modales"),
    ),
    # --- Modales ------------------------------------------------------------------------------
    q(
        "gramatica",
        "According to RFC 2119, the key word **SHOULD** means that:",
        (
            "it is recommended, but there may be valid reasons not to follow it",
            "Correcta: SHOULD es una recomendación fuerte, no una obligación absoluta.",
        ),
        [
            ("the item is an absolute requirement of the specification", "Eso es MUST, SHALL o REQUIRED."),
            ("the item is truly optional and can be freely ignored", "Eso es MAY u OPTIONAL."),
            ("the item is absolutely prohibited by the specification", "Eso es MUST NOT o SHALL NOT."),
        ],
        "En la **RFC 2119**, *SHOULD* (= *RECOMMENDED*) significa que **puede haber razones válidas** para no seguirlo, siempre que se entiendan y sopesen sus consecuencias. Se traduce por **debería** o **se recomienda**.",
        tags=("modales", "rfc"),
        refs=(RFC2119,),
    ),
    q(
        "gramatica",
        "*«Implementations **MUST NOT** send the password in clear text.»* means:",
        ("Las implementaciones no deben enviar la contraseña en claro (está prohibido).", "Correcta: MUST NOT es una prohibición absoluta."),
        [
            ("Las implementaciones no tienen por qué enviar la contraseña en claro.", "Eso es *need not* o *don't have to*: no es obligatorio, pero no está prohibido."),
            ("Las implementaciones no deberían enviar la contraseña en claro.", "Eso es *SHOULD NOT*: desaconsejado, no prohibido."),
            ("Las implementaciones pueden no enviar la contraseña en claro.", "Eso sería *MAY*, opcional."),
        ],
        "*MUST NOT* (= *SHALL NOT*) es una **prohibición absoluta**. No hay que confundirlo con *need not* / *don't have to* («no hace falta»). *In clear text* = **en claro**, sin cifrar.",
        tags=("modales", "rfc"),
        refs=(RFC2119,),
    ),
    q(
        "gramatica",
        "*«You **don't have to** restart the computer after this update.»* means:",
        ("No es necesario reiniciar el ordenador tras esta actualización.", "Correcta: *don't have to* = ausencia de obligación."),
        [
            ("No debe reiniciar el ordenador tras esta actualización.", "Eso sería una prohibición: *must not*."),
            ("No puede reiniciar el ordenador tras esta actualización.", "Eso sería *cannot*: imposibilidad."),
            ("Debería reiniciar el ordenador tras esta actualización.", "Es lo contrario: *should restart*."),
        ],
        "*Don't have to* = **no hace falta, no es obligatorio**; *must not* = **está prohibido**. Traducción: «**No es necesario** reiniciar el ordenador tras esta actualización».",
        tags=("modales",),
    ),
    q(
        "gramatica",
        "In a specification, which key word marks an item that is **truly optional**?",
        ("MAY", "Correcta: MAY (= OPTIONAL) indica algo realmente opcional."),
        [
            ("SHALL", "SHALL es un requisito absoluto, como MUST."),
            ("SHOULD", "SHOULD es una recomendación fuerte."),
            ("REQUIRED", "REQUIRED es un requisito absoluto."),
        ],
        "Según la **RFC 2119**: *MUST* / *SHALL* / *REQUIRED* = obligatorio; *SHOULD* / *RECOMMENDED* = recomendado; ***MAY*** / ***OPTIONAL*** = **opcional**.",
        tags=("modales", "rfc"),
        refs=(RFC2119,),
    ),
    q(
        "gramatica",
        "*«Deleting this folder **might** cause some applications to stop working.»* means:",
        ("Borrar esta carpeta podría hacer que algunas aplicaciones dejaran de funcionar.", "Correcta: *might* expresa una posibilidad."),
        [
            ("Borrar esta carpeta hará que algunas aplicaciones dejen de funcionar.", "Eso es *will*: certeza."),
            ("Borrar esta carpeta debe hacer que algunas aplicaciones dejen de funcionar.", "Eso es *must*: obligación o deducción segura."),
            ("Borrar esta carpeta hizo que algunas aplicaciones dejaran de funcionar.", "Eso es pasado: *caused*."),
        ],
        "*Might* (y *may*, *could*) expresa **posibilidad**. Traducción: «Borrar esta carpeta **podría** hacer que algunas aplicaciones dejaran de funcionar». *Deleting* es un gerundio que actúa como sujeto.",
        tags=("modales",),
    ),
    # --- Condicionales y conectores ------------------------------------------------------------
    q(
        "gramatica",
        "*«Do not reboot the server **unless** the vendor tells you to.»* means:",
        ("No reinicie el servidor a menos que el fabricante se lo indique.", "Correcta: *unless* = a menos que, salvo que."),
        [
            ("No reinicie el servidor aunque el fabricante se lo indique.", "«Aunque» es *even if* o *although*."),
            ("Reinicie el servidor cuando el fabricante no se lo indique.", "Invierte la instrucción."),
            ("No reinicie el servidor porque el fabricante se lo indica.", "«Porque» es *because*."),
        ],
        "*Unless* = **a menos que, salvo que** (equivale a *if… not*). Traducción: «No reinicie el servidor **a menos que** el fabricante se lo indique».",
        tags=("condicionales",),
    ),
    q(
        "gramatica",
        "Complete the manual: *«If the LED ___ red, the disk has failed.»*",
        ("turns", "Correcta: condicional cero (*if* + presente, presente) para un comportamiento fijo del sistema."),
        [
            ("will turn", "En la oración con *if* no se usa *will* para hablar de condiciones."),
            ("turned", "El pasado daría un condicional de segundo tipo, que no encaja con *has failed*."),
            ("would turn", "*Would* no va en la oración condicional con *if* en este tipo de frases."),
        ],
        "**Condicional cero**: *If* + presente, presente (o presente perfecto). Traducción: «Si el LED **se pone** rojo, el disco ha fallado». En la oración con *if* no se usa *will*.",
        tags=("condicionales",),
    ),
    q(
        "gramatica",
        "*«Keep a copy of the configuration **in case** the upgrade fails.»* means:",
        ("Guarde una copia de la configuración por si falla la actualización.", "Correcta: *in case* = por si (acaso)."),
        [
            ("Guarde una copia de la configuración si falla la actualización.", "*In case* no es «si»: la copia se guarda antes, como precaución."),
            ("Guarde una copia de la configuración en la caja de la actualización.", "Traducción literal de *case* como «caja» o «funda»."),
            ("Guarde una copia de la configuración aunque falle la actualización.", "«Aunque» es *even if*."),
        ],
        "*In case* = **por si (acaso)**: la acción se hace como **precaución**. Con *if* la copia se haría solo **después** de que fallara. Traducción: «Guarde una copia de la configuración **por si** falla la actualización».",
        tags=("condicionales",),
    ),
    q(
        "gramatica",
        "*«If we **had tested** the patch, we **would have found** the bug.»* means:",
        ("Si hubiéramos probado el parche, habríamos encontrado el fallo.", "Correcta: tercer condicional, pasado irreal."),
        [
            ("Si probamos el parche, encontraremos el fallo.", "Eso es primer condicional: *If we test…, we will find…*."),
            ("Si probáramos el parche, encontraríamos el fallo.", "Eso es segundo condicional: *If we tested…, we would find…*."),
            ("Como probamos el parche, encontramos el fallo.", "Eso es una oración causal en pasado real; el original dice que no se probó."),
        ],
        "**Tercer condicional**: *If* + pasado perfecto, *would have* + participio: algo que **no ocurrió** en el pasado. Traducción: «Si **hubiéramos probado** el parche, **habríamos encontrado** el fallo».",
        tags=("condicionales",),
    ),
    q(
        "gramatica",
        "*«Save your work; **otherwise**, it will be lost when the system restarts.»* *Otherwise* means:",
        ("de lo contrario", "Correcta: *otherwise* = si no, de lo contrario."),
        [
            ("por lo tanto", "«Por lo tanto» es *therefore*."),
            ("además", "«Además» es *moreover* o *in addition*."),
            ("mientras tanto", "«Mientras tanto» es *meanwhile*."),
        ],
        "*Otherwise* = **de lo contrario, si no**. Traducción: «Guarde su trabajo; **de lo contrario**, se perderá cuando el sistema se reinicie».",
        tags=("conectores",),
    ),
    q(
        "gramatica",
        "*«**Should you need** further assistance, please call extension 4000.»* means:",
        ("Si necesita más ayuda, llame a la extensión 4000.", "Correcta: *Should you need* es una inversión formal de *If you need*."),
        [
            ("Debería necesitar más ayuda y llamar a la extensión 4000.", "Aquí *should* no expresa recomendación: es una condición con inversión."),
            ("Necesitará más ayuda, así que llame a la extensión 4000.", "No hay futuro ni consecuencia: es una condición."),
            ("Si ha necesitado más ayuda, ha llamado a la extensión 4000.", "Cambia el tiempo verbal y la instrucción."),
        ],
        "*Should you need…* = *If you need…*: **inversión condicional formal**, muy usada en correos y avisos. Traducción: «**Si necesita** más ayuda, llame a la extensión 4000».",
        tags=("condicionales",),
    ),
    # --- Imperativos ---------------------------------------------------------------------------
    q(
        "gramatica",
        "Which instruction is written correctly for a procedure?",
        ("Do not disconnect the device during the update.", "Correcta: imperativo negativo = *do not* + infinitivo sin *to*."),
        [
            ("Not disconnect the device during the update.", "Falta el auxiliar *do*."),
            ("You don't to disconnect the device during the update.", "*Don't* va seguido del infinitivo sin *to*, y el imperativo no lleva sujeto."),
            ("Disconnect not the device during the update.", "La negación no se coloca detrás del verbo en inglés actual."),
        ],
        "Los procedimientos usan el **imperativo**: infinitivo sin *to* y sin sujeto; en negativo, ***do not*** / ***don't*** + infinitivo. Traducción: «**No desconecte** el dispositivo durante la actualización».",
        tags=("imperativos",),
    ),
    q(
        "gramatica",
        "*«**Make sure** that the firmware version is 2.4 **or later**.»* means:",
        ("Asegúrese de que la versión del firmware es la 2.4 o posterior.", "Correcta: *make sure* = asegúrese; *or later* = o posterior."),
        [
            ("Compruebe más tarde que la versión del firmware es la 2.4.", "*Or later* no es «más tarde»: se refiere a versiones posteriores."),
            ("Asegúrese de que la versión del firmware es anterior a la 2.4.", "«Anterior» es *earlier*; es lo contrario."),
            ("Haga que la versión del firmware sea exactamente la 2.4.", "*Or later* admite también las versiones posteriores."),
        ],
        "*Make sure (that)* / *ensure (that)* = **asegúrese de que**. *2.4 or later* = **la 2.4 o posterior**; *or earlier* = o anterior.",
        tags=("imperativos", "comparativos"),
    ),
    # --- Comparativos y cantidades -------------------------------------------------------------
    q(
        "gramatica",
        "Complete: *«The new SSDs are ___ than the old hard drives.»*",
        ("much faster", "Correcta: comparativo de un adjetivo corto (*-er*) reforzado con *much*."),
        [
            ("more faster", "Doble comparativo: *fast* forma *faster*, sin *more*."),
            ("the fastest", "Es superlativo y no lleva *than*."),
            ("as fast", "La comparación de igualdad necesita *as… as*, no *than*."),
        ],
        "Adjetivos cortos: ***-er** than* (*faster than*); largos: ***more** … than* (*more reliable than*). Se refuerzan con *much*, *far* o *a lot*. Traducción: «Los nuevos SSD son **mucho más rápidos** que los antiguos discos duros».",
        tags=("comparativos",),
    ),
    q(
        "gramatica",
        "Choose the correct option: *«After the upgrade, there were ___ errors in the log.»*",
        ("fewer", "Correcta: *fewer* con sustantivos contables en plural (*errors*)."),
        [
            ("less", "*Less* se usa con incontables (*less memory*, *less time*); en el inglés cuidado de un examen, con *errors* va *fewer*."),
            ("little", "*Little* es «poco» con incontables, y no compara."),
            ("lesser", "*Lesser* es un adjetivo formal (*a lesser extent*), no cuantifica plurales."),
        ],
        "***Fewer*** + contable plural (*fewer errors*, *fewer users*); ***less*** + incontable (*less memory*, *less bandwidth*). Traducción: «Tras la actualización hubo **menos** errores en el registro».",
        tags=("comparativos",),
    ),
    q(
        "gramatica",
        "*«The link supports speeds of **up to** 10 Gbps.»* means that 10 Gbps is:",
        ("the maximum speed", "Correcta: *up to* = hasta (como máximo)."),
        [
            ("the minimum speed", "El mínimo se expresaría con *at least*."),
            ("the average speed", "La media es *average*."),
            ("the speed that is always guaranteed", "*Up to* no garantiza esa velocidad, solo fija el tope."),
        ],
        "*Up to* = **hasta, como máximo**; *at least* = **como mínimo**. Traducción: «El enlace admite velocidades **de hasta** 10 Gbps».",
        tags=("comparativos",),
    ),
    # --- Otras estructuras ----------------------------------------------------------------------
    q(
        "gramatica",
        "How should *«database connection pool size»* be translated?",
        ("tamaño del grupo de conexiones de la base de datos", "Correcta: los sustantivos en cadena se traducen de derecha a izquierda."),
        [
            ("base de datos del tamaño del grupo de conexiones", "Traduce de izquierda a derecha y cambia el núcleo del sintagma."),
            ("conexión de la base de datos del tamaño del grupo", "Orden incorrecto: el núcleo es *size* (la última palabra)."),
            ("grupo del tamaño de la conexión de la base de datos", "Orden incorrecto: el núcleo es *size*, no *pool*."),
        ],
        "En los **sustantivos en cadena** (*noun stacks*) el **núcleo es el último** y los demás lo modifican: se traducen **de derecha a izquierda**. *Database connection pool size* → **tamaño** del grupo (*pool*) de conexiones de la base de datos.",
        tags=("sustantivos-en-cadena",),
    ),
    q(
        "gramatica",
        "Complete: *«The service has been down ___ 06:00 this morning.»*",
        ("since", "Correcta: *since* + un punto en el tiempo con el presente perfecto."),
        [
            ("for", "*For* va con un periodo (*for three hours*), no con una hora concreta."),
            ("during", "*During* indica dentro de un periodo, no el punto de inicio."),
            ("ago", "*Ago* va detrás de un periodo con el pasado simple (*three hours ago*)."),
        ],
        "*Since* + **punto de inicio** (*since 06:00*, *since Monday*); *for* + **duración** (*for three hours*). Traducción: «El servicio está caído **desde** las 06:00 de esta mañana».",
        tags=("tiempos-verbales",),
    ),
    q(
        "gramatica",
        "*«This printer **used to** work with the old driver.»* means:",
        ("Esta impresora antes funcionaba con el controlador antiguo.", "Correcta: *used to* + infinitivo = hábito o estado pasado que ya no se da."),
        [
            ("Esta impresora está acostumbrada a funcionar con el controlador antiguo.", "«Estar acostumbrado» es *be used to* + -ing."),
            ("Esta impresora se usó para probar el controlador antiguo.", "Interpreta *used* como «usado», sin ver la estructura *used to*."),
            ("Esta impresora funcionará con el controlador antiguo.", "Es futuro: *will work*."),
        ],
        "*Used to* + infinitivo = **solía, antes** (ya no). *Be used to* + -ing = **estar acostumbrado a**. Traducción: «Esta impresora **antes funcionaba** con el controlador antiguo».",
        tags=("tiempos-verbales",),
    ),
    q(
        "gramatica",
        "*«**Running** the script as root is not recommended.»* The best translation is:",
        ("No se recomienda ejecutar el script como root.", "Correcta: el gerundio sujeto se traduce por un infinitivo."),
        [
            ("Ejecutando el script como root no se recomienda.", "Calco del gerundio inglés; en español el sujeto debe ser un infinitivo."),
            ("El script que se ejecuta como root no está recomendado.", "Cambia el sujeto: lo no recomendado es la acción, no el script."),
            ("Se recomienda no correr el script como root.", "*Not recommended* es «no se recomienda», y *run* es «ejecutar», no «correr»."),
        ],
        "El **gerundio** puede ser sujeto en inglés (*Running the script…*); en español se traduce por un **infinitivo**: «**No se recomienda ejecutar** el *script* como *root*».",
        tags=("gerundio",),
    ),
]
