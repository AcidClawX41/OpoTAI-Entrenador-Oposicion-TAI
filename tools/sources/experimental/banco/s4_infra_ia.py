# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Supuesto 4 (bloques II y IV): infraestructura para entrenar y servir un modelo de IA y su cuadro de mando."""

from banco.comun import q

A = "assets/opotai-experimental-2027"

STATEMENT = f"""*Supuesto de elaboración propia, no oficial. Combina los bloques II (hardware, tema II.1, e inteligencia artificial y cuadros de mando, tema II.6) y IV (redes, almacenamiento, copias de seguridad, administración y monitorización). El organismo es ficticio.*

El Instituto Nacional de Gestión Documental (INGD) recibe cada día miles de escritos en el registro electrónico. Con el proyecto **CLASIFICA** quiere entrenar en su propio CPD un **modelo de aprendizaje profundo** que clasifique automáticamente cada documento por tipo y unidad de destino, y servirlo como una API a la que llamarán el registro y la sede electrónica. Los documentos de entrenamiento contienen datos personales, que se **seudonimizan** antes de entrenar. El sistema es de categoría **MEDIA** en el ENS.

La infraestructura desplegada es la siguiente:

![Infraestructura de CLASIFICA: clúster de entrenamiento de 4 nodos con 8 GPU de 80 GB HBM cada uno, unidos por InfiniBand NDR de 400 Gb/s; almacenamiento Lustre de 500 TB y de objetos S3 (MinIO) de 2 PB en una red Ethernet de 100 GbE con MTU 9000; clúster de inferencia Kubernetes de 3 nodos con 2 GPU detrás de un balanceador HTTPS al que acceden el registro y la sede desde la DMZ; monitorización con Prometheus, Alertmanager y Grafana; red de gestión fuera de banda de 1 GbE con BMC; copias 3-2-1.]({A}/s4-infraestructura.svg)

*Transcripción de la infraestructura:*

| Área | Elemento | Detalle |
|---|---|---|
| Entrenamiento | 4 nodos | 8 GPU por nodo, 80 GB de memoria HBM por GPU |
| Entrenamiento | Red de cómputo | Conmutador InfiniBand NDR de 400 Gb/s con RDMA |
| Almacenamiento | Lustre | Sistema de ficheros paralelo de 500 TB en flash (datos de trabajo) |
| Almacenamiento | Objetos S3 (MinIO) | 2 PB para conjuntos de datos y versiones del modelo |
| Almacenamiento | Red de datos | Ethernet de 100 GbE con MTU 9000 (tramas jumbo) |
| Inferencia | Kubernetes | 3 nodos con 2 GPU cada uno; balanceador HTTPS 443 con la API `/clasificar` |
| Monitorización | Prometheus, Alertmanager y Grafana | Exportadores de nodos, GPU (DCGM), Kubernetes y API; consulta cada 15 s |
| Gestión | Red fuera de banda de 1 GbE | BMC de cada servidor con IPMI y Redfish |
| Copias | Regla 3-2-1 | Copia completa en disco cada domingo e incremental de lunes a sábado en el CPD; cinta LTO-9 semanal custodiada fuera; réplica en el CPD de respaldo |

El equipo de explotación sigue este **cuadro de mando** en Grafana:

![Cuadro de mando de explotación de CLASIFICA en la semana 14: uso medio de GPU 87 %, 42 peticiones por segundo con pico de 65, latencia p95 de 1,8 s con objetivo de 2 s o menos (verde), errores 5xx 0,4 % con objetivo menor del 1 % (verde), disponibilidad del mes 99,82 % con SLA del 99,5 % (verde), exactitud de validación 91,2 % frente al 95,0 % de la semana 10 (ámbar), deriva de datos PSI 0,31 con umbral de alerta 0,25 (rojo) y espacio libre en Lustre 12 % con umbral del 15 % (rojo).]({A}/s4-cuadro-mando.svg)

*Transcripción del cuadro de mando (semana 14):*

| Indicador | Valor | Referencia | Estado |
|---|---|---|---|
| Uso medio de GPU (entrenamiento) | 87 % | — | — |
| Peticiones por segundo (inferencia) | 42 | pico: 65 | — |
| Latencia p95 de la API | 1,8 s | objetivo ≤ 2 s | verde |
| Errores 5xx | 0,4 % | objetivo < 1 % | verde |
| Disponibilidad del mes | 99,82 % | SLA: 99,5 % | verde |
| Exactitud en el conjunto de validación semanal | 91,2 % | semana 10: 95,0 % | ámbar |
| Deriva de datos (índice PSI) | 0,31 | umbral de alerta: 0,25 | rojo |
| Espacio libre en Lustre | 12 % | umbral: 15 % | rojo |

Usted forma parte del Servicio de Sistemas del INGD. Responda a las cuestiones que se plantean a continuación."""

CASE = {
    "title": "Segunda parte · Supuesto 4 (bloques II y IV) · Infraestructura de IA CLASIFICA",
    "block": "IV",
    "statement": STATEMENT,
    "media": [],
    "questions": [
        q(
            "II.1",
            "¿Por qué es determinante que cada GPU del clúster de entrenamiento tenga 80 GB de memoria HBM?",
            [
                "Porque la memoria HBM sustituye al almacenamiento Lustre.",
                "Porque la HBM es memoria no volátil que conserva el modelo al apagar el nodo.",
                "Porque los parámetros del modelo, sus gradientes y los datos intermedios del lote deben caber en la memoria de la GPU, y la HBM ofrece un ancho de banda muy superior al de la memoria DDR convencional.",
                "Porque la HBM permite ejecutar el sistema operativo del nodo en la GPU.",
            ],
            "C",
            "La **HBM** (*High Bandwidth Memory*) es memoria DRAM **apilada** junto al procesador gráfico "
            "con un **ancho de banda** muy alto. Durante el entrenamiento, los **parámetros**, los "
            "**gradientes**, el estado del optimizador y las **activaciones** del lote deben caber en "
            "ella; si no caben, hay que reducir el lote o repartir el modelo entre varias GPU.",
            [
                "La HBM es memoria de trabajo de la GPU; el almacenamiento persistente sigue siendo Lustre o el de objetos.",
                "La HBM es volátil, como cualquier DRAM.",
                None,
                "El sistema operativo se ejecuta en la CPU y la memoria principal del nodo.",
            ],
            tags=["supuesto", "bloque-ii", "gpu", "hbm"],
        ),
        q(
            "II.1",
            "¿Cuánta memoria de GPU suma en total el clúster de entrenamiento?",
            ["320 GB", "640 GB", "1280 GB", "2560 GB"],
            "D",
            "Hay **4 nodos × 8 GPU = 32 GPU**, cada una con **80 GB**: 32 × 80 = **2560 GB** (unos "
            "2,5 TB). Las GPU de inferencia no forman parte del clúster de entrenamiento.",
            [
                "Corresponde a una sola GPU por nodo (4 × 80).",
                "Corresponde a 8 GPU (un solo nodo × 80 GB).",
                "Corresponde a la mitad de las GPU (16 × 80).",
                None,
            ],
            tags=["supuesto", "bloque-ii", "calculo"],
        ),
        q(
            "IV.6",
            "La red de cómputo usa InfiniBand con RDMA. ¿Qué aporta RDMA al entrenamiento distribuido?",
            [
                "Que un nodo lea o escriba directamente en la memoria de otro sin intervención de su CPU ni de su sistema operativo, con latencia muy baja.",
                "Que los paquetes se cifren con IPsec por defecto.",
                "Que la red funcione sin conmutadores.",
                "Que los nodos se comuniquen por Wi-Fi.",
            ],
            "A",
            "**RDMA** (*Remote Direct Memory Access*) transfiere datos entre las memorias de dos equipos "
            "**sin pasar por la CPU** ni por la pila de red del sistema operativo (*kernel bypass*, "
            "*zero copy*). En el entrenamiento distribuido, las GPU intercambian **gradientes** en cada "
            "paso, y la baja latencia y el alto ancho de banda de InfiniBand evitan que la red sea el "
            "cuello de botella. RoCE ofrece RDMA sobre Ethernet.",
            [
                None,
                "RDMA no implica cifrado IPsec.",
                "La topología usa un conmutador InfiniBand.",
                "InfiniBand es una red cableada de alto rendimiento.",
            ],
            tags=["supuesto", "bloque-iv", "infiniband", "rdma"],
        ),
        q(
            "IV.6",
            "Los enlaces InfiniBand NDR transmiten a 400 Gb/s. Expresado en gigabytes por segundo, y sin tener en cuenta la sobrecarga de los protocolos, son:",
            ["400 GB/s", "100 GB/s", "50 GB/s", "3200 GB/s"],
            "C",
            "Un **byte** son **8 bits**: 400 Gb/s ÷ 8 = **50 GB/s**. Conviene fijarse en la «b» "
            "minúscula (bits) de las velocidades de red frente a la «B» mayúscula (bytes) del "
            "almacenamiento y la memoria.",
            [
                "Confunde gigabits con gigabytes.",
                "Divide entre 4 en lugar de entre 8.",
                None,
                "Multiplica por 8 en lugar de dividir.",
            ],
            tags=["supuesto", "bloque-iv", "unidades", "calculo"],
        ),
        q(
            "IV.10",
            "La red de datos Ethernet usa una MTU de 9000 bytes (tramas jumbo). ¿Qué ventaja tiene para el acceso al almacenamiento?",
            [
                "Permite usar direcciones IPv4 públicas.",
                "Elimina la necesidad de conmutadores.",
                "Cifra automáticamente las tramas.",
                "Reduce el número de tramas y la sobrecarga de cabeceras y de proceso por byte transferido, mejorando el rendimiento en transferencias grandes; todos los equipos del camino deben admitir esa MTU.",
            ],
            "D",
            "La MTU estándar de Ethernet es **1500 bytes**. Con **tramas jumbo** de unos **9000 bytes** "
            "se envían menos tramas para el mismo volumen, lo que reduce la sobrecarga de "
            "**cabeceras** y las **interrupciones** en los servidores. Si algún equipo del camino no "
            "admite esa MTU, habrá fragmentación o pérdidas.",
            [
                "La MTU no tiene relación con el tipo de direccionamiento IP.",
                "Las tramas jumbo siguen necesitando conmutadores, que deben admitirlas.",
                "La MTU no tiene relación con el cifrado.",
                None,
            ],
            tags=["supuesto", "bloque-iv", "mtu", "ethernet"],
        ),
        q(
            "IV.4",
            "¿Qué permite la red de gestión fuera de banda con los BMC de los servidores?",
            [
                "Administrar el hardware a distancia (encender, apagar, ver la consola, consultar sensores) aunque el sistema operativo no responda, por una red separada de la de producción.",
                "Duplicar el ancho de banda de la red InfiniBand.",
                "Entrenar el modelo cuando la red de datos falla.",
                "Sustituir al directorio activo.",
            ],
            "A",
            "El **BMC** (*Baseboard Management Controller*) es un controlador independiente de la placa "
            "que, mediante **IPMI** o **Redfish** (API REST), permite gestionar el servidor a distancia: "
            "alimentación, **consola remota**, sensores y registros de hardware, aunque el sistema "
            "operativo esté caído. Va en una **red separada** porque da control total del equipo.",
            [
                None,
                "La red de gestión de 1 GbE no transporta tráfico de cómputo.",
                "La red de gestión no se usa para el entrenamiento.",
                "El BMC no gestiona identidades de usuarios.",
            ],
            tags=["supuesto", "bloque-iv", "bmc", "ipmi"],
        ),
        q(
            "IV.2",
            "¿Qué caracteriza a un sistema de ficheros paralelo como Lustre frente a un servidor NFS convencional?",
            [
                "Que solo puede usarse desde un único cliente a la vez.",
                "Que reparte los ficheros en bandas entre muchos servidores de almacenamiento y separa los metadatos, de modo que muchos clientes leen y escriben en paralelo con un ancho de banda agregado muy alto.",
                "Que guarda los datos como objetos accesibles solo por HTTP.",
                "Que no admite permisos POSIX.",
            ],
            "B",
            "**Lustre** separa los **servidores de metadatos** (MDS/MDT) de los **servidores de "
            "objetos** (OSS/OST) y reparte cada fichero en bandas (*striping*) entre varios OST. Así, "
            "cientos de clientes acceden en **paralelo** con un ancho de banda que crece con los "
            "servidores, ideal para alimentar de datos a las GPU. Ofrece semántica POSIX.",
            [
                "Está pensado para que muchos clientes accedan a la vez.",
                None,
                "Eso describe el almacenamiento de objetos S3, no Lustre.",
                "Lustre ofrece una interfaz POSIX con sus permisos.",
            ],
            tags=["supuesto", "bloque-iv", "lustre", "almacenamiento"],
        ),
        q(
            "IV.2",
            "¿Cómo acceden las aplicaciones al almacenamiento de objetos compatible con S3 (MinIO)?",
            [
                "Montándolo como un disco por iSCSI con bloques de 512 bytes.",
                "Mediante el protocolo SMB de Windows exclusivamente.",
                "Mediante una API REST sobre HTTP(S), con operaciones como PUT y GET sobre objetos identificados por una clave dentro de un bucket.",
                "Mediante el protocolo FTP en modo pasivo.",
            ],
            "C",
            "El almacenamiento de **objetos** guarda cada fichero como un **objeto** con sus "
            "**metadatos**, identificado por una **clave** dentro de un **bucket**, y se usa mediante "
            "una **API REST** sobre HTTP(S) (la de **S3** es el estándar de facto). Escala a petabytes "
            "y permite versionado, ciclo de vida y bloqueo de objetos (WORM).",
            [
                "iSCSI ofrece almacenamiento por bloques, no de objetos.",
                "SMB es un protocolo de compartición de ficheros, no la interfaz de S3.",
                None,
                "FTP es un protocolo de transferencia de ficheros, no la API de S3.",
            ],
            tags=["supuesto", "bloque-iv", "s3", "almacenamiento-de-objetos"],
        ),
        q(
            "IV.2",
            "¿En qué consiste la regla de copias de seguridad 3-2-1 que aplica el INGD?",
            [
                "Tres copias diarias, dos semanales y una mensual.",
                "Tres servidores, dos CPD y un proveedor de nube.",
                "Conservar las copias tres años, dos de ellos en cinta y uno en disco.",
                "Al menos tres copias de los datos, en dos tipos de soporte distintos, con al menos una fuera de las instalaciones.",
            ],
            "D",
            "La regla **3-2-1** exige **3 copias** de los datos (incluida la original), en **2 soportes "
            "distintos** (aquí, disco y cinta) y **1 fuera** de las instalaciones (la cinta custodiada "
            "fuera y la réplica en el CPD de respaldo). Hoy se recomienda además que una copia sea "
            "**inmutable** o esté desconectada, frente al *ransomware*.",
            [
                "Describe una política de rotación, no la regla 3-2-1.",
                "La regla habla de copias y soportes, no de servidores ni proveedores.",
                "La regla no fija plazos de conservación.",
                None,
            ],
            tags=["supuesto", "bloque-iv", "copias", "3-2-1"],
        ),
        q(
            "IV.2",
            "Según la política del enunciado (copia completa el domingo e incremental de lunes a sábado), si el jueves por la mañana, antes de la copia de ese día, hay que restaurar el último estado, ¿qué copias se necesitan?",
            [
                "La completa del domingo y las incrementales del lunes, martes y miércoles.",
                "Solo la incremental del miércoles.",
                "La completa del domingo y solo la incremental del miércoles.",
                "Solo la completa del domingo.",
            ],
            "A",
            "Cada **incremental** guarda solo lo cambiado desde la **copia anterior** (completa o "
            "incremental). Para restaurar hay que aplicar la **completa** y **todas las "
            "incrementales** posteriores en orden: lunes, martes y miércoles. Con copias "
            "**diferenciales** (cambios desde la última completa) bastarían la completa y la última "
            "diferencial.",
            [
                None,
                "Una incremental sola no contiene los datos que no cambiaron ese día.",
                "Así se restauraría con copias diferenciales; con incrementales faltarían los cambios del lunes y del martes.",
                "Se perderían los cambios de lunes a miércoles.",
            ],
            tags=["supuesto", "bloque-iv", "copias", "incremental"],
        ),
        q(
            "IV.1",
            "En un nodo Linux del clúster, ¿qué orden muestra el uso, la memoria ocupada y la temperatura de cada GPU NVIDIA, así como los procesos que las usan?",
            ["lspci -gpu", "nvidia-smi", "top -g", "gpustat --kernel"],
            "B",
            "**`nvidia-smi`** (*System Management Interface*) se instala con el controlador de NVIDIA y "
            "muestra por GPU el **uso**, la **memoria** ocupada, la **temperatura**, el consumo y los "
            "**procesos** que la están usando. Para la monitorización continua se usan exportadores "
            "como el de **DCGM**, que publica esas métricas para Prometheus.",
            [
                "lspci lista los dispositivos PCI, pero no tiene la opción -gpu ni muestra su uso.",
                None,
                "top muestra procesos y CPU; -g no muestra el uso de la GPU.",
                "gpustat es una herramienta de terceros y --kernel no es una opción suya.",
            ],
            tags=["supuesto", "bloque-iv", "linux", "gpu"],
        ),
        q(
            "IV.3",
            "En el clúster Kubernetes de inferencia, con el complemento de dispositivos de NVIDIA instalado, ¿cómo solicita un contenedor una GPU?",
            [
                "Con la variable de entorno GPU=on en el Dockerfile.",
                "Con una anotación `gpu: true` en el Service.",
                "Declarando el recurso extendido en sus límites: `resources: limits: nvidia.com/gpu: 1`.",
                "Montando /dev/gpu como volumen de tipo ConfigMap.",
            ],
            "C",
            "Las GPU se exponen como **recursos extendidos** mediante un **complemento de dispositivos** "
            "(*device plugin*). El contenedor las pide en **`resources.limits`** (por ejemplo, "
            "`nvidia.com/gpu: 1`) y el planificador solo coloca el Pod en un nodo con GPU libres. Las "
            "GPU no se comparten entre contenedores salvo configuraciones específicas.",
            [
                "Una variable de entorno no reserva hardware en el planificador.",
                "Un Service expone Pods en la red; no asigna recursos.",
                None,
                "Un ConfigMap guarda configuración; no da acceso a dispositivos.",
            ],
            tags=["supuesto", "bloque-iv", "kubernetes", "gpu"],
        ),
        q(
            "IV.4",
            "¿Cómo obtiene Prometheus las métricas de los exportadores (nodos, GPU, Kubernetes y API)?",
            [
                "Los exportadores envían correos electrónicos con las métricas.",
                "Las métricas se leen de los registros de Windows.",
                "Mediante traps SNMP que los equipos envían al puerto 162.",
                "Consultando periódicamente (scrape) un punto HTTP, normalmente /metrics, de cada exportador: es un modelo pull.",
            ],
            "D",
            "**Prometheus** sigue un modelo **pull**: cada cierto intervalo (aquí, 15 s) consulta por "
            "HTTP el punto **/metrics** de cada objetivo y guarda las series temporales en su base de "
            "datos. Las reglas de alerta se evalúan en Prometheus y las alertas se envían a "
            "**Alertmanager**; **Grafana** las visualiza.",
            [
                "Prometheus no recibe métricas por correo electrónico.",
                "Prometheus no lee los registros de eventos de Windows.",
                "Las traps SNMP son un modelo push de otro tipo de herramientas; Prometheus consulta por HTTP.",
                None,
            ],
            tags=["supuesto", "bloque-iv", "prometheus", "monitorizacion"],
        ),
        q(
            "IV.4",
            "En el cuadro de mando, la latencia p95 de la API es de 1,8 s. ¿Qué significa?",
            [
                "Que el 95 % de las peticiones se respondieron en 1,8 segundos o menos.",
                "Que la latencia media fue de 1,8 segundos.",
                "Que el 95 % de las peticiones tardaron más de 1,8 segundos.",
                "Que la petición más lenta tardó 1,8 segundos.",
            ],
            "A",
            "El **percentil 95** es el valor por debajo del cual queda el **95 %** de las mediciones: el "
            "95 % de las peticiones tardó **1,8 s o menos** y el 5 % restante, más. Los percentiles "
            "describen mejor la experiencia de los usuarios que la media, que oculta las peticiones "
            "lentas.",
            [
                None,
                "La media es otra medida; el p95 no la indica.",
                "Es al revés: el 95 % tardó como mucho 1,8 s.",
                "El máximo sería el percentil 100.",
            ],
            tags=["supuesto", "bloque-iv", "percentiles", "cuadro-de-mando"],
        ),
        q(
            "II.6",
            "El cuadro de mando muestra en rojo la deriva de datos (PSI 0,31, por encima del umbral de 0,25) y en ámbar una caída de la exactitud de validación del 95,0 % al 91,2 %. ¿Cuál es la actuación más adecuada?",
            [
                "Aumentar el número de nodos de inferencia, porque la latencia es el problema.",
                "Analizar qué ha cambiado en los documentos que llegan, etiquetar una muestra reciente, reentrenar o ajustar el modelo con datos actualizados y validarlo antes de sustituir al que está en producción.",
                "Ignorar las alertas mientras la disponibilidad supere el SLA.",
                "Borrar el conjunto de validación para que no vuelva a bajar la exactitud.",
            ],
            "B",
            "La **deriva de datos** indica que la distribución de las entradas ha cambiado (por "
            "ejemplo, nuevos modelos de formulario) y la caída de la **exactitud** confirma que el "
            "modelo rinde peor. En **MLOps** se investiga la causa, se **etiquetan datos recientes**, "
            "se **reentrena** y se **valida** el nuevo modelo antes de desplegarlo, manteniendo la "
            "monitorización.",
            [
                "La latencia (1,8 s) está dentro del objetivo; el problema es la calidad de las predicciones.",
                None,
                "La disponibilidad mide si el servicio responde, no si acierta.",
                "Eliminar la medición ocultaría el problema sin resolverlo.",
            ],
            tags=["supuesto", "bloque-ii", "mlops", "data-drift", "cuadro-de-mando"],
        ),
        q(
            "IV.2",
            "Si la disponibilidad de un mes de 30 días fue del 99,82 %, ¿cuánto tiempo, aproximadamente, estuvo el servicio no disponible?",
            ["Unos 8 minutos.", "Unas 13 horas.", "Unos 78 minutos.", "Unas 3,6 horas."],
            "C",
            "Un mes de 30 días tiene 30 × 24 × 60 = **43 200 minutos**. La indisponibilidad es el "
            "100 − 99,82 = **0,18 %**: 43 200 × 0,0018 ≈ **78 minutos**. El SLA del 99,5 % permitiría "
            "hasta 43 200 × 0,005 = 216 minutos (3,6 horas).",
            [
                "Corresponde a un 0,018 %, diez veces menos.",
                "Corresponde a un 1,8 % de indisponibilidad, diez veces más.",
                None,
                "Es el máximo que permite el SLA del 99,5 %, no lo ocurrido.",
            ],
            tags=["supuesto", "bloque-iv", "disponibilidad", "calculo"],
        ),
        q(
            "IV.4",
            "En la pila de monitorización, ¿cuál es la función de Alertmanager?",
            [
                "Recoger las métricas de los exportadores.",
                "Dibujar los paneles del cuadro de mando.",
                "Guardar las copias de seguridad de Prometheus.",
                "Recibir las alertas que genera Prometheus, agruparlas, eliminar duplicados, silenciarlas o inhibirlas y enviarlas al destino que corresponda (correo, mensajería, guardias).",
            ],
            "D",
            "**Prometheus** evalúa las reglas de alerta y envía las alertas activas a **Alertmanager**, "
            "que las **deduplica**, **agrupa**, aplica **silencios** e **inhibiciones** y las **enruta** "
            "a los receptores configurados. Grafana se encarga de la visualización.",
            [
                "La recogida de métricas la hace Prometheus.",
                "Los paneles los dibuja Grafana.",
                "Alertmanager no hace copias de seguridad.",
                None,
            ],
            tags=["supuesto", "bloque-iv", "alertmanager"],
        ),
        q(
            "II.6",
            "Los documentos etiquetados se dividen en entrenamiento, validación y prueba. ¿Para qué se reserva el conjunto de prueba?",
            [
                "Para ajustar los pesos del modelo en cada época.",
                "Para estimar al final, de forma no sesgada, el rendimiento del modelo elegido con datos que no se han usado ni para entrenar ni para ajustar los hiperparámetros.",
                "Para elegir los hiperparámetros, como la tasa de aprendizaje.",
                "Para aumentar el tamaño del conjunto de entrenamiento si faltan datos.",
            ],
            "B",
            "El conjunto de **entrenamiento** ajusta los pesos; el de **validación** sirve para elegir "
            "**hiperparámetros** y detectar el sobreajuste (parada temprana); el de **prueba** se usa "
            "**una sola vez al final** para estimar el rendimiento real del modelo elegido. Si se "
            "usara para decidir, la estimación sería optimista.",
            [
                "Eso se hace con el conjunto de entrenamiento.",
                None,
                "Eso se hace con el conjunto de validación (o con validación cruzada).",
                "Mezclar la prueba con el entrenamiento invalidaría la evaluación final.",
            ],
            tags=["supuesto", "bloque-ii", "entrenamiento", "validacion"],
        ),
        q(
            "II.6",
            "Para servir el modelo con menos memoria y más rápido en las GPU de inferencia, se convierten sus pesos de coma flotante de 32 bits a enteros de 8 bits. Esta técnica se denomina:",
            ["Destilación.", "Regularización.", "Cuantización.", "Aumento de datos."],
            "C",
            "La **cuantización** reduce la precisión numérica de los pesos (y a veces de las "
            "activaciones), por ejemplo de FP32 a **INT8**: el modelo ocupa unas **cuatro veces menos** "
            "y la inferencia es más rápida, a cambio de una pequeña pérdida de exactitud que debe "
            "**validarse** antes de desplegar.",
            [
                "La destilación entrena un modelo más pequeño que imita a uno grande.",
                "La regularización limita el sobreajuste durante el entrenamiento.",
                None,
                "El aumento de datos genera variaciones de los ejemplos de entrenamiento.",
            ],
            tags=["supuesto", "bloque-ii", "cuantizacion", "inferencia"],
        ),
        q(
            "IV.5",
            "El CPD de CLASIFICA se protege con un SAI (UPS) en línea de doble conversión. ¿Qué lo caracteriza?",
            [
                "Que solo actúa cuando detecta un corte, con un tiempo de conmutación de varios milisegundos.",
                "Que no usa baterías.",
                "Que solo protege frente a sobretensiones, no frente a cortes.",
                "Que la carga se alimenta siempre a través del inversor, que regenera la tensión a partir de la continua de las baterías y el rectificador, sin tiempo de conmutación ante un corte.",
            ],
            "D",
            "En un **SAI en línea de doble conversión** la corriente alterna se **rectifica** a continua "
            "(que también carga las baterías) y un **inversor** vuelve a generar alterna limpia para la "
            "carga **de forma permanente**. Ante un corte, las baterías alimentan el inversor **sin "
            "conmutación**, y la carga queda aislada de las perturbaciones de la red. Es el tipo "
            "habitual en los CPD.",
            [
                "Describe un SAI fuera de línea (offline o standby).",
                "Todo SAI necesita baterías u otro almacenamiento de energía para cubrir los cortes.",
                "Un supresor de sobretensiones no es un SAI.",
                None,
            ],
            tags=["supuesto", "bloque-iv", "sai", "seguridad-fisica"],
        ),
    ],
    "reserve": [
        q(
            "IV.4",
            "Algunos equipos de red del CPD envían avisos asíncronos al sistema de gestión mediante traps SNMP. ¿A qué puerto se envían, por defecto?",
            ["UDP 162.", "UDP 161.", "TCP 443.", "TCP 25."],
            "A",
            "En **SNMP** el gestor consulta a los agentes en el puerto **UDP 161** y los agentes envían "
            "sus **traps** (notificaciones no solicitadas) al gestor en el puerto **UDP 162**. La "
            "versión **SNMPv3** añade autenticación y cifrado.",
            [
                None,
                "El 161 es el puerto de los agentes, al que el gestor envía sus consultas.",
                "El 443 es HTTPS.",
                "El 25 es SMTP.",
            ],
            tags=["supuesto", "bloque-iv", "snmp"],
        ),
        q(
            "IV.1",
            "La copia incremental diaria se programa en Linux con cron. ¿Qué expresión la ejecuta todos los días a las 02:00?",
            ["`2 0 * * *`", "`0 2 * * *`", "`* * 2 0 *`", "`0 0 2 * *`"],
            "B",
            "Los cinco campos de **cron** son, en orden: **minuto, hora, día del mes, mes y día de la "
            "semana**. `0 2 * * *` significa minuto 0 de la hora 2 de cualquier día: todos los días a "
            "las **02:00**.",
            [
                "Se ejecutaría a las 00:02 (minuto 2 de la hora 0).",
                None,
                "Pone el 2 en el día del mes y el 0 en el mes, que no es válido (los meses van de 1 a 12).",
                "Se ejecutaría a las 00:00 del día 2 de cada mes.",
            ],
            tags=["supuesto", "bloque-iv", "cron", "linux"],
        ),
        q(
            "IV.2",
            "¿Cuál es la capacidad nativa (sin compresión) de un cartucho LTO-9?",
            ["6 TB.", "12 TB.", "18 TB.", "45 TB."],
            "C",
            "**LTO-9** ofrece **18 TB nativos** por cartucho (hasta 45 TB con una compresión 2,5:1). "
            "LTO-8 tenía 12 TB nativos y LTO-7, 6 TB. Las cintas son un soporte barato y desconectado "
            "(*air gap*), útil para la copia fuera de las instalaciones de la regla 3-2-1.",
            [
                "Es la capacidad nativa de LTO-7.",
                "Es la capacidad nativa de LTO-8.",
                None,
                "Es la capacidad comprimida (2,5:1) de LTO-9, no la nativa.",
            ],
            tags=["supuesto", "bloque-iv", "lto", "cintas"],
        ),
        q(
            "I.7",
            "Los documentos de entrenamiento se seudonimizan: los nombres y DNI se sustituyen por códigos y la tabla de correspondencias se guarda aparte con medidas de seguridad. Según el RGPD, los datos seudonimizados:",
            [
                "Son datos anónimos y quedan fuera del RGPD.",
                "Solo pueden tratarse con el consentimiento expreso de cada interesado.",
                "Deben borrarse inmediatamente después del entrenamiento.",
                "Siguen siendo datos personales, porque con información adicional pueden atribuirse a una persona concreta.",
            ],
            "D",
            "La **seudonimización** (art. 4.5 RGPD) impide atribuir los datos a un interesado **sin "
            "información adicional**, que se guarda por separado. Como esa reidentificación sigue "
            "siendo posible, los datos seudonimizados **siguen siendo datos personales** (considerando "
            "26), aunque la seudonimización es una medida de seguridad recomendada. Solo los datos "
            "**anonimizados** de forma irreversible quedan fuera del RGPD.",
            [
                "Eso solo ocurre con datos anonimizados de forma irreversible.",
                "El consentimiento es una de varias bases jurídicas; en el sector público es habitual otra, como la misión de interés público.",
                "El RGPD exige limitar el plazo de conservación, no borrar inmediatamente.",
                None,
            ],
            refs=["Reglamento (UE) 2016/679 (RGPD), art. 4.5 y considerando 26"],
            tags=["supuesto", "rgpd", "seudonimizacion"],
        ),
        q(
            "IV.4",
            "En la pila de monitorización, Grafana se encarga principalmente de:",
            [
                "Visualizar en paneles y cuadros de mando las métricas de fuentes de datos como Prometheus.",
                "Almacenar las series temporales de las métricas.",
                "Ejecutar los exportadores en cada nodo.",
                "Planificar los Pods de inferencia en Kubernetes.",
            ],
            "A",
            "**Grafana** es una herramienta de **visualización**: se conecta a fuentes de datos "
            "(Prometheus, bases de datos SQL, Elasticsearch…) y construye **paneles** con gráficas, "
            "indicadores y umbrales de colores, como el cuadro de mando del enunciado. El "
            "almacenamiento de las series lo hace **Prometheus**.",
            [
                None,
                "Las series temporales las guarda Prometheus (u otra base de datos de series temporales).",
                "Los exportadores son procesos independientes en cada nodo.",
                "La planificación de Pods es tarea del planificador de Kubernetes.",
            ],
            tags=["supuesto", "bloque-iv", "grafana", "cuadro-de-mando"],
        ),
    ],
}
