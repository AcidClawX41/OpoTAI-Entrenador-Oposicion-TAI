# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Bloque II · Tecnología básica (27 preguntas)."""

from banco.comun import q

QUESTIONS = [
    # --- II.1 Informática básica ----------------------------------------------------------------
    q(
        "II.1",
        "Un registro de 8 bits contiene el valor binario 0011 1010. Expresado en hexadecimal y en decimal, es:",
        ["2A y 42.", "3A y 58.", "3A y 72.", "72 y 58."],
        "B",
        "Para pasar a **hexadecimal** se agrupan los bits de **cuatro en cuatro**: 0011 = **3** y "
        "1010 = **A** (10), así que es **3A₁₆**. En **decimal**: 3 × 16 + 10 = **58** (o, por "
        "pesos binarios, 32 + 16 + 8 + 2 = 58). En **octal** se agrupan de **tres en tres** desde "
        "la derecha (00 111 010) y sale **072₈**, que también vale 58.",
        [
            "2A₁₆ = 0010 1010₂ = 42: el primer grupo de cuatro bits es 0011 (3), no 0010.",
            "Correcta: 0011 = 3, 1010 = A; 3 × 16 + 10 = 58.",
            "El hexadecimal es correcto, pero 72 es su valor en octal (072₈), no en decimal.",
            "72 es la representación octal, no la hexadecimal.",
        ],
        refs=["Sistemas de numeración posicionales (bases 2, 8 y 16)"],
        tags=["numeracion", "hexadecimal", "calculo"],
        freq="media",
    ),
    q(
        "II.1",
        "Con 8 bits en complemento a dos se pueden representar los enteros del intervalo:",
        ["De −127 a +127.", "De 0 a 255.", "De −128 a +127.", "De −255 a +255."],
        "C",
        "En **complemento a dos** con **n bits** el rango es de **−2ⁿ⁻¹ a 2ⁿ⁻¹ − 1**; con 8 bits, "
        "de **−128 a +127**. Hay un único cero (00000000) y por eso cabe un negativo más que "
        "positivos: −128 es 10000000. En **signo-magnitud** y en **complemento a uno** el rango es "
        "de −127 a +127, porque tienen dos representaciones del cero.",
        [
            "Es el rango en signo-magnitud o en complemento a uno, que tienen dos ceros.",
            "Es el rango de 8 bits sin signo.",
            "Correcta: −2⁷ a 2⁷ − 1.",
            "Harían falta al menos 9 bits para representar ese rango.",
        ],
        refs=["Representación de enteros con signo: complemento a dos"],
        tags=["numeracion", "complemento-a-dos"],
        freq="media",
    ),
    q(
        "II.1",
        "Según los prefijos binarios de la norma IEC 80000-13, un mebibyte (MiB) equivale a:",
        [
            "1.048.576 bytes (2²⁰).",
            "1.000.000 bytes (10⁶).",
            "1.024 bytes (2¹⁰).",
            "1.073.741.824 bytes (2³⁰).",
        ],
        "A",
        "La **IEC 80000-13** separa los prefijos **binarios** (kibi, mebi, gibi: potencias de "
        "2¹⁰) de los del **Sistema Internacional** (kilo, mega, giga: potencias de 10³). Así, "
        "**1 MiB = 2²⁰ = 1.048.576 bytes**, mientras que **1 MB = 10⁶ bytes**. Por eso un disco de "
        "1 TB (10¹² bytes) aparece en el sistema operativo como unos 931 GiB.",
        [
            "Correcta: 1 MiB = 2²⁰ bytes.",
            "1.000.000 bytes es un megabyte (MB), con prefijo decimal del SI.",
            "1.024 bytes es un kibibyte (KiB).",
            "2³⁰ bytes es un gibibyte (GiB).",
        ],
        refs=["IEC 80000-13: prefijos binarios"],
        tags=["unidades", "prefijos-binarios"],
        freq="media",
    ),
    # --- II.2 Periféricos y videoconferencia ---------------------------------------------------
    q(
        "II.2",
        "La denominación USB 3.2 Gen 2x2 corresponde a una velocidad de transferencia nominal de:",
        ["5 Gbit/s.", "10 Gbit/s.", "20 Gbit/s.", "40 Gbit/s."],
        "C",
        "Con la especificación **USB 3.2**: **Gen 1** = **5 Gbit/s** (el antiguo USB 3.0 "
        "SuperSpeed), **Gen 2** = **10 Gbit/s** y **Gen 2x2** = **20 Gbit/s**, que usa **dos "
        "carriles** de 10 Gbit/s y por eso exige conector **USB-C**. Los **40 Gbit/s** corresponden "
        "a **USB4** (40 Gbps) y a **Thunderbolt 3 y 4**.",
        [
            "5 Gbit/s es USB 3.2 Gen 1 (antes USB 3.0).",
            "10 Gbit/s es USB 3.2 Gen 2, con un solo carril.",
            "Correcta: Gen 2x2 suma dos carriles de 10 Gbit/s.",
            "40 Gbit/s es USB4 40 Gbps o Thunderbolt 3/4.",
        ],
        refs=["USB-IF: especificación USB 3.2 y denominaciones comerciales"],
        tags=["usb", "conectividad"],
        freq="media",
    ),
    q(
        "II.2",
        "En una unidad de estado sólido (SSD), la orden TRIM sirve para:",
        [
            "Desfragmentar la unidad y reducir así el tiempo de búsqueda de los cabezales.",
            "Reducir la capacidad visible de la unidad para aumentar su velocidad de lectura.",
            "Cifrar por hardware los datos almacenados.",
            "Que el sistema operativo indique a la unidad qué bloques ya no contienen datos válidos, para que pueda borrarlos por adelantado y mantener el rendimiento de escritura.",
        ],
        "D",
        "En la memoria **flash NAND** no se puede sobrescribir una página: hay que **borrar el "
        "bloque** entero antes. Con **TRIM** (ATA; en NVMe, *Deallocate*), el sistema operativo "
        "avisa al SSD de los bloques que pertenecían a ficheros borrados; el controlador los "
        "libera en su **recolección de basura** y las escrituras posteriores no tienen que esperar "
        "al borrado. **Desfragmentar** un SSD no tiene sentido: no tiene cabezales y solo gastaría "
        "ciclos de escritura.",
        [
            "Un SSD no tiene cabezales ni tiempo de búsqueda; desfragmentarlo solo añade desgaste.",
            "Reservar espacio sin usar se llama sobreaprovisionamiento (over-provisioning), no TRIM.",
            "El cifrado por hardware lo hacen las unidades autocifradas (SED), no la orden TRIM.",
            "Correcta: TRIM informa de los bloques libres para la recolección de basura.",
        ],
        refs=["ATA/ATAPI Command Set (DATA SET MANAGEMENT/TRIM)", "NVMe Base Specification (Deallocate)"],
        tags=["ssd", "almacenamiento"],
        freq="alta",
    ),
    q(
        "II.2",
        "En una impresora láser, la imagen de la página se forma:",
        [
            "Proyectando gotas de tinta líquida sobre el papel a través de microinyectores.",
            "Cargando electrostáticamente un tambor fotoconductor con un láser para que atraiga el tóner, que después se transfiere al papel y se fija con calor y presión en el fusor.",
            "Golpeando una cinta entintada con una matriz de agujas.",
            "Calentando puntos de un papel termosensible especial.",
        ],
        "B",
        "La impresión **láser** (electrofotográfica): el láser «dibuja» la página en un **tambor "
        "fotoconductor** cargado, las zonas impactadas atraen el **tóner** (polvo), el tóner se "
        "transfiere al papel y el **fusor** lo funde con **calor y presión**. La de **inyección** "
        "usa tinta líquida; la **matricial** (de impacto) golpea una cinta con agujas y permite "
        "copias en papel autocopiativo; la **térmica** directa ennegrece papel termosensible "
        "(tiques, etiquetas).",
        [
            "Es la impresión de inyección de tinta (térmica o piezoeléctrica).",
            "Correcta: es el proceso electrofotográfico de la impresora láser.",
            "Es la impresora matricial o de impacto.",
            "Es la impresión térmica directa.",
        ],
        refs=["Tecnologías de impresión: electrofotografía"],
        tags=["impresoras"],
        freq="media",
    ),
    q(
        "II.2",
        "¿Qué recomendación de la UIT-T define un marco de protocolos para comunicaciones multimedia (voz, vídeo y datos) sobre redes de paquetes, con elementos como el gatekeeper, la pasarela (gateway) y la unidad de control multipunto (MCU)?",
        ["G.711.", "H.264.", "H.323.", "H.265."],
        "C",
        "La **H.323** de la **UIT-T** es un **paraguas de protocolos** para videoconferencia y "
        "voz sobre IP: define los **terminales**, el **gatekeeper** (control de admisión y "
        "traducción de direcciones), la **pasarela** hacia otras redes y la **MCU** para "
        "multiconferencias, y usa H.225 y H.245 para la señalización. Su alternativa del IETF es "
        "**SIP**. **G.711** es un códec de audio y **H.264**/**H.265** son códecs de vídeo, que "
        "H.323 puede usar.",
        [
            "G.711 es un códec de audio (PCM a 64 kbit/s), no un marco de protocolos.",
            "H.264 (AVC) es un códec de vídeo.",
            "Correcta: H.323 define terminales, gatekeeper, pasarelas y MCU.",
            "H.265 (HEVC) es un códec de vídeo, sucesor de H.264.",
        ],
        refs=["Recomendación UIT-T H.323"],
        tags=["videoconferencia", "h323"],
        freq="media",
        novedad=True,
    ),
    q(
        "II.2",
        "En una videoconferencia sobre IP, el búfer de fluctuación (jitter buffer) del receptor sirve para:",
        [
            "Retener brevemente los paquetes que llegan con retardos variables y entregarlos a ritmo constante al decodificador, a costa de añadir algo de latencia.",
            "Cifrar los paquetes de audio y vídeo antes de reproducirlos.",
            "Comprimir el vídeo para reducir el ancho de banda necesario.",
            "Pedir por TCP la retransmisión de todos los paquetes perdidos.",
        ],
        "A",
        "La **fluctuación** (*jitter*) es la **variación del retardo** entre paquetes. El **jitter "
        "buffer** guarda los paquetes unos milisegundos y los entrega **a intervalos regulares**, "
        "con lo que se evitan cortes y saltos de audio; cuanto mayor es, más fluctuación absorbe, "
        "pero más **latencia** añade (puede ser adaptativo). El tiempo real usa **RTP sobre UDP**: "
        "retransmitir por TCP llegaría tarde.",
        [
            "Correcta: compensa la variación del retardo a cambio de algo de latencia.",
            "El cifrado del medio lo hace SRTP, no el búfer de fluctuación.",
            "La compresión la hace el códec (H.264, VP8, Opus…).",
            "Los medios en tiempo real viajan por RTP sobre UDP; la retransmisión TCP llegaría demasiado tarde.",
        ],
        refs=["RFC 3550 (RTP): cálculo de la fluctuación entre llegadas"],
        tags=["videoconferencia", "jitter", "qos"],
        freq="media",
        novedad=True,
    ),
    # --- II.3 Estructuras de datos, algoritmos y formatos -----------------------------------
    q(
        "II.3",
        "La búsqueda binaria (dicotómica) de un elemento en un vector de n elementos:",
        [
            "Funciona con vectores desordenados y su complejidad es O(1).",
            "Recorre los elementos uno a uno, con complejidad O(n).",
            "Exige un vector ordenado y su complejidad es O(n log n).",
            "Exige que el vector esté ordenado y, en el peor caso, hace O(log n) comparaciones.",
        ],
        "D",
        "La **búsqueda binaria** compara con el **elemento central** y descarta la mitad del "
        "vector en cada paso, así que necesita como mucho unas **log₂ n** comparaciones: **O(log "
        "n)**. Solo funciona si el vector está **ordenado** y admite acceso directo por posición. "
        "La búsqueda **secuencial** es O(n) y no necesita orden; O(n log n) es el coste de los "
        "buenos algoritmos de **ordenación**.",
        [
            "Necesita el vector ordenado y no es de coste constante.",
            "Es la búsqueda secuencial o lineal.",
            "O(n log n) es el coste de ordenar (mergesort, quicksort medio), no de buscar.",
            "Correcta: divide el intervalo por la mitad en cada comparación.",
        ],
        refs=["Algoritmos de búsqueda: complejidad"],
        tags=["algoritmos", "busqueda-binaria", "complejidad"],
        freq="media",
    ),
    q(
        "II.3",
        "Al recorrer en inorden (subárbol izquierdo, raíz, subárbol derecho) un árbol binario de búsqueda, se obtienen sus claves:",
        [
            "En el orden en que se insertaron.",
            "Ordenadas de menor a mayor.",
            "Por niveles, de la raíz a las hojas.",
            "Ordenadas de mayor a menor.",
        ],
        "B",
        "En un **árbol binario de búsqueda** cada nodo es mayor que todas las claves de su "
        "subárbol izquierdo y menor que las del derecho; el recorrido **inorden** visita por eso "
        "las claves **en orden ascendente**. El **preorden** (raíz, izquierda, derecha) sirve para "
        "copiar el árbol, el **postorden** para liberarlo y el recorrido **por niveles** (en "
        "anchura) usa una cola.",
        [
            "El orden de inserción solo determina la forma del árbol, no el resultado del inorden.",
            "Correcta: el inorden de un ABB da las claves en orden ascendente.",
            "Es el recorrido en anchura o por niveles.",
            "Saldrían de mayor a menor con el inorden inverso (derecha, raíz, izquierda).",
        ],
        refs=["Estructuras de datos: árboles binarios de búsqueda"],
        tags=["estructuras-de-datos", "arboles"],
        freq="alta",
    ),
    q(
        "II.3",
        "El algoritmo de ordenación rápida (quicksort):",
        [
            "Elige un pivote, separa los elementos menores y mayores que él y ordena cada parte recursivamente; su coste medio es O(n log n) y el del peor caso, O(n²).",
            "Compara e intercambia elementos adyacentes hasta que no quedan intercambios, con un coste medio de O(n log n).",
            "Garantiza O(n log n) en el peor caso porque divide el vector en dos mitades iguales y luego las mezcla.",
            "Tiene un coste O(n) en todos los casos.",
        ],
        "A",
        "**Quicksort** (Hoare) es de **divide y vencerás**: elige un **pivote**, **particiona** "
        "el vector y se aplica recursivamente a cada parte. En promedio cuesta **O(n log n)**, "
        "pero si el pivote queda siempre en un extremo (por ejemplo, vector ya ordenado con pivote "
        "el primero) cae a **O(n²)**. **Mergesort** sí garantiza O(n log n) dividiendo en mitades y "
        "**mezclando**; la **burbuja** intercambia adyacentes con coste O(n²).",
        [
            "Correcta: describe la partición por pivote y sus costes medio y peor.",
            "Es el método de la burbuja, cuyo coste medio es O(n²), no O(n log n).",
            "Es mergesort (ordenación por mezcla).",
            "Ningún algoritmo de ordenación por comparaciones baja de O(n log n) en general; quicksort no es O(n).",
        ],
        refs=["Algoritmos de ordenación: quicksort y mergesort"],
        tags=["algoritmos", "ordenacion", "complejidad"],
        freq="media",
    ),
    q(
        "II.3",
        "En una organización de ficheros de acceso directo por dispersión (hashing), se produce una colisión cuando:",
        [
            "El fichero se queda sin espacio libre.",
            "Dos procesos intentan escribir a la vez en el mismo registro.",
            "Dos claves distintas dan la misma dirección al aplicarles la función de dispersión.",
            "Se intenta leer un registro borrado lógicamente.",
        ],
        "C",
        "En la **organización directa por dispersión** una **función hash** convierte la clave en "
        "una dirección. Hay **colisión** cuando **dos claves distintas** (sinónimos) producen la "
        "**misma dirección**. Se resuelve con **direccionamiento abierto** (sondeo lineal, "
        "cuadrático, doble dispersión) o con **encadenamiento** y **zonas de desbordamiento**. Una "
        "buena función reparte las claves de forma uniforme.",
        [
            "Quedarse sin espacio es desbordamiento del fichero, no una colisión.",
            "El acceso concurrente se resuelve con bloqueos; no es una colisión de dispersión.",
            "Correcta: dos claves sinónimas producen la misma dirección.",
            "Leer un registro marcado como borrado no es una colisión.",
        ],
        refs=["Organización de ficheros: acceso directo por dispersión"],
        tags=["ficheros", "hashing"],
        freq="media",
    ),
    q(
        "II.3",
        "El formato de imagen JPEG se caracteriza por:",
        [
            "Usar compresión sin pérdida con una paleta de un máximo de 256 colores.",
            "Admitir animaciones y la transparencia de un color de la paleta.",
            "Ser un formato vectorial basado en XML.",
            "Usar compresión con pérdida basada en la transformada discreta del coseno (DCT), adecuada para fotografías.",
        ],
        "D",
        "**JPEG** (ISO/IEC 10918) divide la imagen en bloques de 8 × 8 píxeles, aplica la "
        "**transformada discreta del coseno** y **cuantifica** los coeficientes: es compresión "
        "**con pérdida**, con un factor de calidad ajustable, muy eficaz en **fotografías** y poco "
        "adecuada para texto o dibujos de bordes nítidos. No admite transparencia. **GIF** usa "
        "paleta de 256 colores, compresión sin pérdida (LZW), animación y transparencia de un "
        "color; **SVG** es vectorial en XML; **PNG** es sin pérdida y con canal alfa.",
        [
            "Describe GIF (o PNG con paleta): compresión sin pérdida y 256 colores.",
            "Animación y transparencia de un color son propias de GIF.",
            "Es SVG, formato vectorial del W3C basado en XML.",
            "Correcta: JPEG comprime con pérdida mediante la DCT.",
        ],
        refs=["ISO/IEC 10918-1 (JPEG)"],
        tags=["formatos", "imagen"],
        freq="media",
    ),
    # --- II.4 Sistemas operativos ----------------------------------------------------------------
    q(
        "II.4",
        "¿Cuál de las siguientes NO es una de las cuatro condiciones de Coffman que deben darse a la vez para que se produzca un interbloqueo?",
        [
            "Planificación por prioridades.",
            "Exclusión mutua.",
            "Retención y espera.",
            "Espera circular.",
        ],
        "A",
        "Las **condiciones de Coffman** (1971) son: **exclusión mutua** (el recurso solo lo usa "
        "un proceso), **retención y espera** (se retienen recursos mientras se esperan otros), "
        "**no expropiación** (no se pueden quitar a la fuerza) y **espera circular**. Si se rompe "
        "una, no hay interbloqueo (prevención). La planificación por prioridades puede causar "
        "**inanición**, que es otro problema.",
        [
            "Correcta: no es una condición de Coffman; con prioridades el riesgo es la inanición.",
            "Es la primera condición de Coffman.",
            "Es la segunda condición (hold and wait).",
            "Es la cuarta condición: cada proceso espera un recurso que tiene el siguiente.",
        ],
        refs=["Coffman, Elphick y Shoshani (1971): System Deadlocks"],
        tags=["sistemas-operativos", "interbloqueo", "pregunta-negativa"],
        freq="alta",
    ),
    q(
        "II.4",
        "En la planificación de procesos por turno rotatorio (Round Robin):",
        [
            "Siempre se ejecuta primero el proceso con la ráfaga de CPU más corta.",
            "Cada proceso recibe la CPU durante un quantum de tiempo y, si no termina, vuelve al final de la cola de listos.",
            "Un proceso conserva la CPU hasta que termina o se bloquea, sin expulsión.",
            "Los procesos se atienden por una prioridad fija y nunca se expulsan.",
        ],
        "B",
        "**Round Robin** es **expulsivo**: asigna la CPU por turnos durante un **quantum** fijo; "
        "si el proceso no acaba, se le expulsa y pasa al **final de la cola de listos**. Es justo "
        "y da buenos tiempos de respuesta en sistemas interactivos. Con un quantum muy grande se "
        "comporta como **FCFS** y con uno muy pequeño se dispara el coste de los **cambios de "
        "contexto**.",
        [
            "Es SJF (o SRTF en su versión expulsiva).",
            "Correcta: reparto por quantum con cola circular.",
            "Es FCFS (primero en llegar, primero en ser servido), no expulsivo.",
            "Es la planificación por prioridades no expulsiva.",
        ],
        refs=["Planificación de la CPU: algoritmos clásicos"],
        tags=["sistemas-operativos", "planificacion"],
        freq="alta",
    ),
    q(
        "II.4",
        "En un sistema con memoria virtual paginada, se produce un fallo de página cuando:",
        [
            "La memoria RAM física se llena por completo.",
            "Se corrompe la tabla de páginas almacenada en el disco.",
            "La TLB contiene la traducción de la dirección solicitada.",
            "El proceso hace referencia a una página que no está cargada en ningún marco de la memoria principal y el sistema operativo debe traerla del almacenamiento secundario.",
        ],
        "D",
        "La **MMU** traduce direcciones lógicas a físicas con la **tabla de páginas** (y su caché, "
        "la **TLB**). Si la página referenciada tiene el **bit de presencia** a 0, se produce un "
        "**fallo de página**: el núcleo busca un marco libre (o elige una **víctima** con un "
        "algoritmo de reemplazo como LRU), carga la página desde disco y reanuda la instrucción. "
        "Muchos fallos seguidos provocan **hiperpaginación** (*thrashing*).",
        [
            "Que la RAM esté llena obliga a reemplazar páginas, pero no es la definición de fallo de página.",
            "Las tablas de páginas residen en memoria; su corrupción sería otro tipo de error.",
            "Que la TLB tenga la traducción es un acierto de TLB, lo contrario de un fallo.",
            "Correcta: la página no está en memoria principal (bit de presencia a 0).",
        ],
        refs=["Gestión de memoria: memoria virtual y paginación bajo demanda"],
        tags=["sistemas-operativos", "memoria-virtual"],
        freq="alta",
    ),
    q(
        "II.4",
        "En Linux, ¿qué orden deja el fichero copia.sh con los permisos rwxr-x--- (el propietario lo puede todo, el grupo puede leerlo y ejecutarlo, y el resto no tiene acceso)?",
        ["chmod 755 copia.sh", "chmod 740 copia.sh", "chmod 750 copia.sh", "chmod 570 copia.sh"],
        "C",
        "En octal cada cifra suma **r = 4**, **w = 2** y **x = 1**, y las tres cifras son, por "
        "orden, **propietario**, **grupo** y **otros**: **rwx = 7**, **r-x = 5** y **--- = 0**, "
        "es decir, **750**. En notación simbólica: `chmod u=rwx,g=rx,o= copia.sh`.",
        [
            "755 daría también lectura y ejecución a los demás (rwxr-xr-x).",
            "740 dejaría al grupo solo con lectura (rwxr-----).",
            "Correcta: 7 = rwx, 5 = r-x, 0 = ---.",
            "570 invierte propietario y grupo (r-xrwx---).",
        ],
        refs=["POSIX chmod: modo octal y simbólico"],
        tags=["linux", "permisos", "chmod"],
        freq="alta",
    ),
    q(
        "II.4",
        "En un sistema Linux actual, los resúmenes (hash) de las contraseñas de los usuarios, junto con los datos de caducidad de la cuenta, se guardan en:",
        ["/etc/shadow", "/etc/passwd", "/etc/group", "/etc/hosts"],
        "A",
        "**/etc/shadow** guarda el **hash de la contraseña** (con su algoritmo y sal, p. ej. "
        "`$6$` para SHA-512 o `$y$` para yescrypt) y los campos de **caducidad** (último cambio, "
        "mínimo, máximo, aviso…); solo lo puede leer root. **/etc/passwd** es legible por todos y "
        "en el campo de la contraseña solo lleva una **x**; ahí están el nombre, el UID, el GID, el "
        "directorio personal y la shell.",
        [
            "Correcta: /etc/shadow, con permisos restringidos a root.",
            "En /etc/passwd la contraseña se sustituye por una «x»: el hash está en /etc/shadow.",
            "/etc/group define los grupos y sus miembros.",
            "/etc/hosts asocia nombres de máquina con direcciones IP.",
        ],
        refs=["shadow(5) y passwd(5), páginas de manual de Linux"],
        tags=["linux", "usuarios", "seguridad"],
        freq="alta",
    ),
    q(
        "II.4",
        "En Android, el entorno de ejecución que desde la versión 5.0 compila a código nativo el bytecode DEX de las aplicaciones, en sustitución de Dalvik, es:",
        [
            "La máquina virtual Java HotSpot.",
            "ART (Android Runtime).",
            "El núcleo XNU.",
            "El entorno de ejecución de Swift.",
        ],
        "B",
        "**ART** (*Android Runtime*) es el entorno de ejecución por defecto desde **Android 5.0 "
        "(Lollipop)**; sustituyó a la máquina virtual **Dalvik**. Ejecuta el bytecode **DEX** con "
        "compilación **anticipada (AOT)** y, desde Android 7, combinada con **JIT** y perfiles. "
        "Android se basa en el **núcleo Linux**; **XNU** es el núcleo de iOS y macOS y **Swift** es "
        "el lenguaje de las aplicaciones de Apple.",
        [
            "HotSpot es la JVM de Oracle/OpenJDK; Android no la usa.",
            "Correcta: ART sustituyó a Dalvik en Android 5.0.",
            "XNU es el núcleo de iOS y macOS; Android usa el núcleo Linux.",
            "Swift es el lenguaje de programación de iOS, no un componente de Android.",
        ],
        refs=["Android Open Source Project: ART and Dalvik"],
        tags=["android", "moviles"],
        freq="alta",
    ),
    # --- II.5 SGBD ------------------------------------------------------------------------------
    q(
        "II.5",
        "Según el teorema CAP (Brewer), cuando se produce una partición de la red, un sistema de datos distribuido tiene que elegir entre:",
        [
            "Atomicidad y durabilidad.",
            "Escalabilidad y seguridad.",
            "Integridad referencial y rendimiento.",
            "Consistencia y disponibilidad.",
        ],
        "D",
        "El **teorema CAP** dice que un sistema distribuido no puede garantizar a la vez "
        "**consistencia** (todos los nodos ven el mismo dato), **disponibilidad** (toda petición "
        "recibe respuesta) y **tolerancia a particiones**. Como las particiones no se pueden "
        "evitar, ante una hay que elegir **C o A**: los sistemas **CP** rechazan peticiones para no "
        "dar datos incoherentes y los **AP** responden aunque el dato pueda no estar actualizado "
        "(consistencia eventual, modelo **BASE**).",
        [
            "Atomicidad y durabilidad son propiedades ACID de las transacciones, no del teorema CAP.",
            "El teorema CAP no trata de escalabilidad ni de seguridad.",
            "La integridad referencial no forma parte del teorema CAP.",
            "Correcta: con partición, consistencia o disponibilidad.",
        ],
        refs=["Brewer (2000); Gilbert y Lynch (2002): teorema CAP"],
        tags=["nosql", "cap"],
        freq="alta",
    ),
    q(
        "II.5",
        "¿Cuál de las siguientes asociaciones entre un producto NoSQL y su modelo de datos es INCORRECTA?",
        [
            "MongoDB: documental.",
            "Redis: clave-valor.",
            "Neo4j: columnar de familias de columnas.",
            "Apache Cassandra: columnar de familias de columnas.",
        ],
        "C",
        "Los cuatro modelos NoSQL clásicos: **clave-valor** (Redis, DynamoDB), **documental** "
        "(MongoDB, CouchDB; documentos JSON/BSON), **columnar o de familias de columnas** "
        "(Cassandra, HBase) y **de grafos** (**Neo4j**, con nodos, relaciones y propiedades, y el "
        "lenguaje Cypher). Neo4j es, por tanto, una base de datos **de grafos**.",
        [
            "Asociación cierta: MongoDB guarda documentos BSON.",
            "Asociación cierta: Redis es un almacén clave-valor en memoria.",
            "Correcta (es la incorrecta): Neo4j es una base de datos de grafos.",
            "Asociación cierta: Cassandra organiza los datos en familias de columnas.",
        ],
        refs=["Modelos de datos NoSQL"],
        tags=["nosql", "pregunta-negativa"],
        freq="alta",
    ),
    q(
        "II.5",
        "En la arquitectura ANSI/SPARC de tres niveles, la independencia lógica de los datos permite:",
        [
            "Modificar el esquema conceptual sin tener que cambiar los esquemas externos ni los programas de aplicación.",
            "Cambiar la organización física de los ficheros sin alterar el esquema conceptual.",
            "Que varios usuarios accedan a la vez a los datos sin interferir entre sí.",
            "Recuperar la base de datos tras un fallo del sistema.",
        ],
        "A",
        "La arquitectura **ANSI/SPARC** tiene los niveles **externo** (vistas de los usuarios), "
        "**conceptual** (la base de datos completa) e **interno** (almacenamiento físico). La "
        "**independencia lógica** es la de los esquemas externos y las aplicaciones frente a "
        "cambios del **esquema conceptual**; la **independencia física**, la del esquema "
        "conceptual frente a cambios del **interno** (índices, ficheros, dispositivos).",
        [
            "Correcta: la independencia lógica protege el nivel externo de los cambios del conceptual.",
            "Es la independencia física (entre el nivel conceptual y el interno).",
            "Es el control de concurrencia del SGBD.",
            "Es la recuperación ante fallos (registro o log, copias de seguridad).",
        ],
        refs=["ANSI/X3/SPARC (1975): arquitectura de tres niveles"],
        tags=["sgbd", "ansi-sparc"],
        freq="media",
    ),
    # --- II.6 IA e inteligencia de negocio (nuevo) ---------------------------------------------
    q(
        "II.6",
        "Un modelo de aprendizaje automático que estima cuántas solicitudes recibirá una oficina el mes próximo, un valor numérico continuo, resuelve un problema de:",
        [
            "Clasificación.",
            "Agrupamiento (clustering).",
            "Reducción de la dimensionalidad.",
            "Regresión.",
        ],
        "D",
        "En el **aprendizaje supervisado** se distinguen la **regresión**, que predice un "
        "**valor numérico continuo** (número de solicitudes, importe, temperatura), y la "
        "**clasificación**, que asigna una **categoría** discreta (fraude o no, tipo de "
        "trámite). El **agrupamiento** y la **reducción de la dimensionalidad** (PCA) son técnicas "
        "de aprendizaje **no supervisado**.",
        [
            "La clasificación predice categorías discretas, no un número continuo.",
            "El clustering agrupa datos sin etiquetas; no predice un valor.",
            "La reducción de la dimensionalidad (p. ej., PCA) resume variables; no predice.",
            "Correcta: predecir una cantidad continua es regresión.",
        ],
        refs=["Fundamentos de aprendizaje automático: tareas supervisadas"],
        tags=["ia", "aprendizaje-supervisado", "regresion"],
        freq="media",
        novedad=True,
    ),
    q(
        "II.6",
        "En el entrenamiento de una red neuronal, el algoritmo de retropropagación (backpropagation) sirve para:",
        [
            "Eliminar las neuronas que no se activan nunca.",
            "Calcular el gradiente del error respecto de cada peso, propagándolo desde la salida hacia las capas anteriores, para que el descenso de gradiente ajuste los pesos.",
            "Dividir los datos en conjuntos de entrenamiento y de prueba.",
            "Generar texto palabra a palabra a partir de un prompt.",
        ],
        "B",
        "En cada paso de entrenamiento, la **propagación hacia delante** calcula la salida y la "
        "**función de pérdida**; la **retropropagación** aplica la **regla de la cadena** para "
        "obtener el **gradiente** de la pérdida respecto de **cada peso**, de la capa de salida "
        "hacia la de entrada; y el **optimizador** (descenso de gradiente, Adam…) actualiza los "
        "pesos en sentido contrario al gradiente, según la **tasa de aprendizaje**.",
        [
            "Quitar neuronas o conexiones se llama poda (pruning), no retropropagación.",
            "Correcta: calcula los gradientes con la regla de la cadena.",
            "La partición de los datos es un paso previo de la preparación, no del algoritmo.",
            "Generar texto es la inferencia de un modelo de lenguaje, no su entrenamiento.",
        ],
        refs=["Rumelhart, Hinton y Williams (1986): retropropagación"],
        tags=["ia", "redes-neuronales"],
        freq="media",
        novedad=True,
    ),
    q(
        "II.6",
        "Un lago de datos (data lake), frente a un almacén de datos (data warehouse) clásico:",
        [
            "Guarda grandes volúmenes de datos en bruto, estructurados o no, en su formato original, y aplica el esquema al leerlos (schema-on-read).",
            "Solo admite datos estructurados, depurados y modelados en estrella antes de cargarse (schema-on-write).",
            "Es una base de datos transaccional OLTP optimizada para muchas escrituras pequeñas.",
            "Es un subconjunto departamental del almacén de datos.",
        ],
        "A",
        "El **data lake** almacena, normalmente en almacenamiento de objetos barato, datos **en "
        "bruto** de cualquier tipo (tablas, registros, JSON, imágenes) **sin transformarlos**; el "
        "esquema se aplica **al leer** (*schema-on-read*), lo que lo hace flexible para ciencia de "
        "datos e IA. El **data warehouse** integra datos **depurados y modelados** (ETL, esquema "
        "en estrella) **antes de cargarlos** (*schema-on-write*) para el análisis y los cuadros de "
        "mando. Un **data mart** es un subconjunto departamental del almacén.",
        [
            "Correcta: datos en bruto y esquema al leer.",
            "Describe el almacén de datos clásico (schema-on-write).",
            "Un sistema OLTP es transaccional; los lagos de datos son para análisis.",
            "Es la definición de data mart.",
        ],
        refs=["Inteligencia de negocio: data warehouse, data mart y data lake"],
        tags=["bi", "data-lake", "data-warehouse"],
        freq="media",
        novedad=True,
    ),
    q(
        "II.6",
        "Un sistema de IA diseñado para una tarea concreta, como traducir textos o detectar fraudes, sin capacidad general de razonar en cualquier ámbito, es un ejemplo de:",
        [
            "Inteligencia artificial general (IAG).",
            "Superinteligencia artificial.",
            "Inteligencia artificial estrecha o débil.",
            "Test de Turing.",
        ],
        "C",
        "La **IA estrecha o débil** (*narrow AI*) resuelve **tareas específicas** (traducción, "
        "reconocimiento de imágenes, detección de fraude, recomendación) y es la única que existe "
        "hoy, incluidos los grandes modelos de lenguaje especializados en tareas lingüísticas. La "
        "**IA general** igualaría la capacidad humana en cualquier tarea intelectual y la "
        "**superinteligencia** la superaría: ambas son hipotéticas. El **test de Turing** es una "
        "prueba para evaluar si una máquina se comporta de forma indistinguible de una persona.",
        [
            "La IA general tendría capacidades humanas en cualquier ámbito; un sistema de una sola tarea no lo es.",
            "La superinteligencia es una hipótesis que superaría la inteligencia humana en todo.",
            "Correcta: IA estrecha o débil, orientada a una tarea concreta.",
            "El test de Turing es un método de evaluación, no un tipo de IA.",
        ],
        refs=["Fundamentos de inteligencia artificial: tipos de IA"],
        tags=["ia", "tipos-de-ia"],
        freq="media",
        novedad=True,
    ),
    q(
        "II.6",
        "El aprendizaje profundo (deep learning) se caracteriza por:",
        [
            "Usar solo reglas escritas a mano por expertos, como los sistemas expertos.",
            "No necesitar datos para entrenarse.",
            "Ser exclusivamente una técnica de aprendizaje no supervisado.",
            "Utilizar redes neuronales con muchas capas ocultas, que aprenden representaciones de los datos cada vez más abstractas.",
        ],
        "D",
        "El **aprendizaje profundo** es una rama del **aprendizaje automático** que usa **redes "
        "neuronales profundas** (muchas capas ocultas): las primeras capas aprenden rasgos simples "
        "y las siguientes, rasgos cada vez más abstractos, sin diseñarlos a mano. Necesita **muchos "
        "datos** y **cómputo** (GPU) y puede ser supervisado, no supervisado o por refuerzo. Las "
        "redes **convolucionales** (imágenes) y los **Transformer** (lenguaje) son ejemplos.",
        [
            "Las reglas escritas por expertos son propias de los sistemas expertos (IA simbólica).",
            "Al contrario: suele necesitar grandes volúmenes de datos de entrenamiento.",
            "Se usa sobre todo en aprendizaje supervisado, pero también no supervisado y por refuerzo.",
            "Correcta: redes neuronales con muchas capas que aprenden representaciones jerárquicas.",
        ],
        refs=["Goodfellow, Bengio y Courville (2016): Deep Learning"],
        tags=["ia", "deep-learning"],
        freq="media",
        novedad=True,
    ),
]
