# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""1.ª parte · Tema II.6: fundamentos de IA, uso responsable y riesgos, BI, cuadros de mando, OLTP y OLAP."""

from banco.comun import q

T = "II.6"

QUESTIONS = [
    q(
        T,
        "En el aprendizaje automático, el aprendizaje supervisado se caracteriza por:",
        [
            "Aprender mediante ensayo y error, recibiendo recompensas o penalizaciones de un entorno.",
            "Agrupar los datos en conjuntos de elementos parecidos sin conocer de antemano ninguna categoría.",
            "Entrenar el modelo con ejemplos etiquetados, de los que se conoce la salida correcta, para predecir la salida de datos nuevos.",
            "Reducir el número de variables de un conjunto de datos conservando la mayor parte de su varianza.",
        ],
        "C",
        "En el **aprendizaje supervisado** cada ejemplo de entrenamiento lleva su **etiqueta** (la "
        "respuesta correcta) y el modelo aprende la relación entre entradas y salidas para "
        "predecir sobre datos nuevos. Sus dos grandes tareas son la **clasificación** (salida "
        "categórica) y la **regresión** (salida numérica).",
        [
            "Es el aprendizaje por refuerzo: un agente interactúa con un entorno y maximiza la recompensa acumulada.",
            "Es el agrupamiento (clustering), una técnica de aprendizaje no supervisado.",
            None,
            "Es la reducción de dimensionalidad (p. ej., PCA), también no supervisada.",
        ],
        tags=["aprendizaje-supervisado"],
    ),
    q(
        T,
        "¿Cuál de las siguientes técnicas NO es de aprendizaje no supervisado?",
        [
            "Agrupamiento k-means.",
            "Agrupamiento jerárquico aglomerativo.",
            "Análisis de componentes principales (PCA).",
            "Regresión logística.",
        ],
        "D",
        "La **regresión logística**, pese a su nombre, es un algoritmo de **clasificación "
        "supervisada**: necesita ejemplos etiquetados para estimar la probabilidad de pertenecer a "
        "una clase. K-means y el agrupamiento jerárquico agrupan datos **sin etiquetas**, y PCA "
        "reduce la dimensionalidad también sin etiquetas.",
        [
            "K-means agrupa en k conjuntos sin etiquetas previas: es no supervisado.",
            "El agrupamiento jerárquico construye un dendrograma sin etiquetas: es no supervisado.",
            "PCA busca las direcciones de máxima varianza sin usar etiquetas: es no supervisado.",
            None,
        ],
        tags=["aprendizaje-no-supervisado", "pregunta-negativa"],
    ),
    q(
        T,
        "Un sistema que aprende a gestionar los semáforos de un cruce probando acciones y recibiendo una señal numérica según mejore o empeore el tráfico, utiliza:",
        [
            "Aprendizaje por refuerzo.",
            "Aprendizaje supervisado.",
            "Aprendizaje no supervisado.",
            "Un sistema experto basado en reglas.",
        ],
        "A",
        "En el **aprendizaje por refuerzo** un **agente** toma acciones en un **entorno** y recibe "
        "una **recompensa**; aprende una **política** que maximiza la recompensa acumulada a lo "
        "largo del tiempo. No necesita ejemplos etiquetados, sino la señal de recompensa.",
        [
            None,
            "El supervisado necesita ejemplos con la respuesta correcta; aquí solo hay una señal de recompensa.",
            "El no supervisado busca estructura en datos sin etiquetar, sin interactuar con un entorno ni recibir recompensas.",
            "Un sistema experto aplica reglas escritas por personas; no aprende de la experiencia.",
        ],
        tags=["aprendizaje-por-refuerzo"],
    ),
    q(
        T,
        "Durante el entrenamiento de un modelo, el error sobre los datos de entrenamiento sigue bajando, pero el error sobre el conjunto de validación empieza a subir. Esta situación indica:",
        [
            "Subajuste (underfitting): el modelo es demasiado simple.",
            "Sobreajuste (overfitting): el modelo memoriza los datos de entrenamiento y generaliza mal.",
            "Deriva de los datos (data drift) en producción.",
            "Que el conjunto de validación está mal etiquetado y debe descartarse.",
        ],
        "B",
        "El **sobreajuste** aparece cuando el modelo se ajusta a las particularidades (incluido el "
        "ruido) del conjunto de entrenamiento: el error de entrenamiento baja, pero el de "
        "**validación** sube, porque generaliza peor. Se combate con más datos, regularización, "
        "modelos más sencillos o **parada temprana** (early stopping) en el punto en que el error "
        "de validación es mínimo.",
        [
            "En el subajuste ambos errores son altos: el modelo no captura ni siquiera los patrones del entrenamiento.",
            None,
            "La deriva de datos es un cambio en la distribución de los datos reales una vez desplegado el modelo, no durante el entrenamiento.",
            "Que la validación empeore mientras el entrenamiento mejora es el síntoma típico del sobreajuste, no de un error de etiquetado.",
        ],
        tags=["sobreajuste", "validacion"],
    ),
    q(
        T,
        "La validación cruzada de k iteraciones (k-fold cross-validation) consiste en:",
        [
            "Entrenar k modelos distintos con todos los datos y quedarse con el que tenga menor error de entrenamiento.",
            "Repetir el entrenamiento k veces con los mismos datos para que el modelo se ajuste mejor a ellos.",
            "Dividir los datos en k partes y entrenar k veces, usando cada vez una parte distinta para evaluar y el resto para entrenar.",
            "Comparar las predicciones de k modelos y aplicar el voto mayoritario.",
        ],
        "C",
        "En la **validación cruzada de k iteraciones** los datos se dividen en **k particiones**: en "
        "cada iteración se entrena con k−1 y se evalúa con la restante, de modo que cada partición "
        "se usa una vez para evaluar. La media de las k medidas **estima la capacidad de "
        "generalización** del modelo con menos dependencia de una única división de los datos.",
        [
            "El error de entrenamiento no mide la generalización; la validación cruzada evalúa siempre con datos no usados para entrenar.",
            "Repetir el entrenamiento con los mismos datos favorecería el sobreajuste; el objetivo es justo el contrario.",
            None,
            "El voto mayoritario entre modelos es una técnica de ensamblado (ensemble), no de validación.",
        ],
        tags=["validacion-cruzada"],
    ),
    q(
        T,
        "En un clasificador binario, con VP = verdaderos positivos, FP = falsos positivos, FN = falsos negativos y VN = verdaderos negativos, la precisión (precision) se calcula como:",
        [
            "VP / (VP + FN)",
            "(VP + VN) / (VP + VN + FP + FN)",
            "VN / (VN + FP)",
            "VP / (VP + FP)",
        ],
        "D",
        "La **precisión** responde a «de lo que el modelo marca como positivo, ¿qué parte lo es "
        "de verdad?»: **VP / (VP + FP)**. La **exhaustividad** (recall o sensibilidad) es "
        "VP / (VP + FN) y la **exactitud** (accuracy), (VP + VN) / total.",
        [
            "Es la exhaustividad (recall o sensibilidad): la proporción de positivos reales que el modelo detecta.",
            "Es la exactitud (accuracy): la proporción de aciertos sobre el total.",
            "Es la especificidad: la proporción de negativos reales que el modelo identifica como negativos.",
            None,
        ],
        tags=["matriz-de-confusion", "metricas"],
    ),
    q(
        T,
        "Un organismo entrena un modelo para detectar solicitudes fraudulentas de ayudas. Dejar pasar un fraude es mucho más grave que revisar a mano una solicitud legítima. ¿Qué métrica conviene priorizar?",
        [
            "La exhaustividad (recall), porque mide qué parte de los fraudes reales detecta el modelo.",
            "La precisión, porque mide qué parte de las alertas son fraudes reales.",
            "La exactitud (accuracy), porque con clases desequilibradas es la medida más fiable.",
            "La especificidad, porque mide los negativos bien clasificados.",
        ],
        "A",
        "Cuando el coste de un **falso negativo** (un fraude no detectado) es alto, interesa "
        "maximizar la **exhaustividad** = VP / (VP + FN), aunque aumenten los falsos positivos. "
        "Con clases muy desequilibradas (pocos fraudes) la **exactitud** engaña: un modelo que "
        "dijera siempre «no fraude» tendría una exactitud altísima y no serviría.",
        [
            None,
            "La precisión penaliza los falsos positivos, que aquí son el error menos grave (una revisión manual).",
            "Con clases desequilibradas la exactitud es engañosa: predecir siempre la clase mayoritaria da una cifra alta.",
            "La especificidad se centra en los negativos (solicitudes legítimas), no en no dejar escapar fraudes.",
        ],
        tags=["metricas", "recall"],
    ),
    q(
        T,
        "La métrica F1 de un clasificador es:",
        [
            "La media aritmética de la precisión y la exhaustividad.",
            "La media armónica de la precisión y la exhaustividad.",
            "El área bajo la curva ROC.",
            "La proporción de aciertos sobre el total de casos.",
        ],
        "B",
        "**F1 = 2 · precisión · exhaustividad / (precisión + exhaustividad)**, es decir, su "
        "**media armónica**. Penaliza los desequilibrios: si una de las dos es muy baja, F1 también "
        "lo es, por lo que resume bien el rendimiento con clases desequilibradas.",
        [
            "La media aritmética no penaliza tanto que una de las dos métricas sea muy baja; F1 usa la armónica.",
            None,
            "El AUC-ROC es otra métrica, basada en la curva de tasa de verdaderos frente a falsos positivos.",
            "Es la exactitud (accuracy).",
        ],
        tags=["metricas", "f1"],
    ),
    q(
        T,
        "¿Cuál es el mecanismo característico de la arquitectura Transformer, en la que se basan los grandes modelos de lenguaje (LLM)?",
        [
            "Las capas convolucionales que recorren la entrada con filtros locales.",
            "Las conexiones recurrentes que procesan la secuencia elemento a elemento.",
            "La autoatención (self-attention), que pondera la relación de cada elemento de la secuencia con todos los demás.",
            "Los árboles de decisión combinados por votación.",
        ],
        "C",
        "El **Transformer** («Attention Is All You Need», 2017) sustituye la recurrencia por la "
        "**autoatención**: cada token se representa teniendo en cuenta su relación con todos los "
        "demás de la secuencia, lo que permite **paralelizar** el entrenamiento y capturar "
        "dependencias lejanas. Es la base de los LLM actuales.",
        [
            "Las convoluciones son propias de las redes convolucionales (CNN), muy usadas en visión artificial.",
            "La recurrencia es propia de las RNN y LSTM, que el Transformer sustituye.",
            None,
            "Los árboles combinados por votación son un bosque aleatorio (random forest), no un Transformer.",
        ],
        tags=["transformer", "llm"],
    ),
    q(
        T,
        "En el contexto de la IA generativa, se denomina «alucinación» a:",
        [
            "El fallo del modelo por agotar su ventana de contexto.",
            "La generación de contenido sintético (imágenes o vídeos) a partir de texto.",
            "El ataque que introduce instrucciones maliciosas en el texto de entrada.",
            "La generación de una respuesta plausible y bien redactada, pero falsa o no respaldada por los datos.",
        ],
        "D",
        "Un LLM predice el texto más probable; por eso puede producir **afirmaciones verosímiles "
        "pero falsas** (inventar normas, artículos o referencias): es la **alucinación**. Se "
        "mitiga fundamentando las respuestas en fuentes (RAG), pidiendo citas, bajando la "
        "temperatura y con **supervisión humana**.",
        [
            "Superar la ventana de contexto hace que se pierda o trunque información, pero eso no es una alucinación.",
            "Generar imágenes o vídeos a partir de texto es un uso legítimo de la IA generativa.",
            "Es la inyección de instrucciones (prompt injection), un riesgo de seguridad distinto.",
            None,
        ],
        tags=["alucinacion", "ia-generativa", "riesgos"],
    ),
    q(
        T,
        "La técnica RAG (Retrieval-Augmented Generation) consiste en:",
        [
            "Recuperar fragmentos relevantes de una base documental y añadirlos al prompt para que el modelo genere la respuesta a partir de ellos.",
            "Reentrenar todos los pesos del modelo con los documentos de la organización.",
            "Generar datos sintéticos para ampliar el conjunto de entrenamiento.",
            "Comprimir el modelo reduciendo la precisión numérica de sus pesos.",
        ],
        "A",
        "La **generación aumentada por recuperación** combina un **recuperador** (normalmente una "
        "búsqueda semántica sobre un índice vectorial) con un **modelo generativo**: los fragmentos "
        "recuperados se insertan en el prompt como contexto. Permite usar información propia y "
        "actualizada **sin reentrenar** el modelo y citar las fuentes, lo que reduce las "
        "alucinaciones.",
        [
            None,
            "Reentrenar los pesos con datos propios es el ajuste fino (fine-tuning), no RAG.",
            "Generar datos sintéticos para entrenar es aumento de datos, no RAG.",
            "Reducir la precisión de los pesos es la cuantización.",
        ],
        tags=["rag", "ia-generativa"],
    ),
    q(
        T,
        "En procesamiento del lenguaje natural, un «embedding» es:",
        [
            "Un identificador único asignado a cada documento de la base documental.",
            "Una representación de un texto como vector numérico denso, de modo que textos de significado parecido quedan próximos.",
            "La lista de palabras vacías (stop words) que se eliminan antes de indexar.",
            "El fragmento de código que integra un chatbot en una página web.",
        ],
        "B",
        "Un **embedding** (incrustación o vector semántico) proyecta palabras, frases o documentos "
        "en un **espacio vectorial** en el que la cercanía refleja la similitud de significado. La "
        "similitud se mide normalmente con la **similitud del coseno**, y es la base de la "
        "búsqueda semántica y de RAG.",
        [
            "Un identificador no recoge ningún significado y no permite medir similitud.",
            None,
            "Las palabras vacías son una técnica de preprocesado, no una representación vectorial.",
            "Confunde el término con el «código embebido» (embed) de una web.",
        ],
        tags=["embeddings", "pln"],
    ),
    q(
        T,
        "¿Qué tipo de red neuronal es especialmente adecuado para la clasificación de imágenes, como reconocer el tipo de documento escaneado?",
        [
            "Las redes recurrentes (RNN).",
            "Los perceptrones de una sola capa.",
            "Las redes neuronales convolucionales (CNN).",
            "Las máquinas de Boltzmann restringidas.",
        ],
        "C",
        "Las **redes convolucionales (CNN)** aplican **filtros** que detectan patrones locales "
        "(bordes, texturas, formas) y los combinan en capas sucesivas, aprovechando la estructura "
        "espacial de la imagen. Son la referencia clásica en **visión artificial**: clasificación, "
        "detección de objetos u OCR.",
        [
            "Las RNN están pensadas para secuencias (texto, series temporales), no para la estructura espacial de una imagen.",
            "Un perceptrón de una capa solo separa clases linealmente separables: es insuficiente para imágenes.",
            None,
            "Las máquinas de Boltzmann restringidas son modelos generativos no supervisados, hoy poco usados en clasificación de imágenes.",
        ],
        tags=["cnn", "vision-artificial"],
    ),
    q(
        T,
        "¿Cuál de los siguientes NO es una biblioteca o marco de trabajo para redes neuronales y aprendizaje profundo?",
        ["TensorFlow.", "PyTorch.", "Keras.", "NeuroFrameML."],
        "D",
        "**TensorFlow** (Google), **PyTorch** (Meta, hoy en la Linux Foundation) y **Keras** (API de "
        "alto nivel que funciona sobre TensorFlow, JAX o PyTorch) son los marcos más usados de "
        "aprendizaje profundo. «NeuroFrameML» es un nombre inventado, al estilo de los distractores "
        "que usa el tribunal en estas preguntas.",
        [
            "TensorFlow es el marco de aprendizaje automático y profundo de código abierto creado por Google.",
            "PyTorch es un marco de aprendizaje profundo de código abierto muy usado en investigación y en producción.",
            "Keras es una API de alto nivel para definir y entrenar redes neuronales.",
            None,
        ],
        tags=["frameworks", "pregunta-negativa"],
    ),
    q(
        T,
        "En un modelo de lenguaje generativo, el parámetro «temperatura» controla:",
        [
            "La aleatoriedad del muestreo: valores bajos dan respuestas más deterministas y valores altos, más variadas.",
            "El número máximo de tokens que puede tener la respuesta.",
            "La velocidad de aprendizaje durante el entrenamiento.",
            "El consumo energético de las GPU durante la inferencia.",
        ],
        "A",
        "La **temperatura** reescala la distribución de probabilidad del siguiente token: con "
        "**temperatura baja** el modelo elige casi siempre los tokens más probables (respuestas "
        "estables, adecuadas para un asistente administrativo) y con **temperatura alta** la "
        "salida es más creativa y variable, con más riesgo de errores.",
        [
            None,
            "La longitud de la respuesta se limita con otro parámetro (máximo de tokens).",
            "La velocidad de aprendizaje (learning rate) es un hiperparámetro del entrenamiento, no de la generación.",
            "Pese al nombre, no tiene relación con la temperatura física del hardware.",
        ],
        tags=["llm", "temperatura"],
    ),
    q(
        T,
        "Incluir en el prompt varios ejemplos resueltos de la tarea para que el modelo imite el formato de respuesta, sin modificar sus pesos, se denomina:",
        [
            "Ajuste fino (fine-tuning).",
            "Aprendizaje con pocos ejemplos en el prompt (few-shot prompting).",
            "Aprendizaje por transferencia con congelación de capas.",
            "Destilación del modelo.",
        ],
        "B",
        "En el **few-shot prompting** (aprendizaje en contexto) se dan al modelo unos pocos "
        "**ejemplos dentro del propio prompt**; el modelo los imita sin cambiar sus pesos. Si no se "
        "da ningún ejemplo es **zero-shot**. El ajuste fino, en cambio, sí modifica los pesos con un "
        "nuevo entrenamiento.",
        [
            "El fine-tuning modifica los pesos del modelo con un entrenamiento adicional.",
            None,
            "La transferencia con capas congeladas también reentrena una parte del modelo.",
            "La destilación entrena un modelo pequeño para que imite a otro grande.",
        ],
        tags=["prompting", "llm"],
    ),
    q(
        T,
        "Frente a RAG, el ajuste fino (fine-tuning) de un modelo de lenguaje:",
        [
            "No requiere datos de entrenamiento, solo un buen prompt.",
            "Permite incorporar documentos nuevos al instante, sin ningún entrenamiento.",
            "Modifica los pesos del modelo con un entrenamiento adicional sobre datos de la tarea o del dominio.",
            "Garantiza que el modelo no vuelva a alucinar.",
        ],
        "C",
        "El **ajuste fino** continúa el entrenamiento de un modelo preentrenado con **datos "
        "específicos**, cambiando sus **pesos**; es útil para adaptar el estilo o la tarea. Para "
        "conocimiento que cambia a menudo (normativa, procedimientos) suele preferirse **RAG**, que "
        "se actualiza reindexando documentos. Ninguna de las dos técnicas elimina por completo las "
        "alucinaciones.",
        [
            "Trabajar solo con el prompt, sin datos ni entrenamiento, es ingeniería de prompts.",
            "Incorporar documentos al instante sin entrenar es precisamente la ventaja de RAG.",
            None,
            "Ninguna técnica garantiza la ausencia de alucinaciones; por eso se exige supervisión humana.",
        ],
        tags=["fine-tuning", "rag"],
    ),
    q(
        T,
        "Un modelo de preselección de candidatos entrenado con contrataciones históricas penaliza sistemáticamente a las mujeres porque en el pasado se contrató a pocas. Este riesgo se conoce como:",
        [
            "Alucinación del modelo.",
            "Deriva del concepto (concept drift).",
            "Ataque de envenenamiento de datos (data poisoning).",
            "Sesgo algorítmico derivado de datos de entrenamiento no representativos o con sesgos históricos.",
        ],
        "D",
        "El **sesgo algorítmico** aparece cuando el modelo reproduce o amplifica **desigualdades "
        "presentes en los datos** con los que se entrenó. Es uno de los riesgos centrales del uso "
        "responsable de la IA; el Reglamento europeo de IA exige que los datos de los sistemas de "
        "alto riesgo se examinen para detectar y corregir sesgos (art. 10).",
        [
            "Una alucinación es una salida inventada; aquí el modelo reproduce fielmente un patrón de los datos.",
            "La deriva del concepto es un cambio posterior en la relación entre entradas y salidas, no un sesgo de origen.",
            "El envenenamiento es una manipulación deliberada de los datos por un atacante, no un sesgo histórico.",
            None,
        ],
        refs=["Reglamento (UE) 2024/1689, art. 10"],
        tags=["sesgo", "uso-responsable", "riesgos"],
    ),
    q(
        T,
        "Las técnicas SHAP y LIME se utilizan en el ámbito de la IA para:",
        [
            "Explicar qué variables han influido en una predicción concreta de un modelo (IA explicable).",
            "Cifrar los pesos del modelo para protegerlo frente a robos.",
            "Acelerar el entrenamiento distribuyéndolo entre varias GPU.",
            "Generar imágenes a partir de descripciones de texto.",
        ],
        "A",
        "**SHAP** (basado en los valores de Shapley) y **LIME** (explicaciones locales mediante un "
        "modelo sustituto) son técnicas de **IA explicable (XAI)**: indican cuánto ha contribuido "
        "cada variable a una predicción. La explicabilidad es clave en el uso responsable, sobre "
        "todo cuando el sistema apoya decisiones que afectan a personas.",
        [
            None,
            "No son técnicas criptográficas.",
            "El entrenamiento distribuido usa otras técnicas (paralelismo de datos o de modelo).",
            "La generación de imágenes a partir de texto usa modelos de difusión, no SHAP ni LIME.",
        ],
        tags=["explicabilidad", "uso-responsable"],
    ),
    q(
        T,
        "¿Cuál de las siguientes es una característica propia de los sistemas OLAP frente a los sistemas OLTP?",
        [
            "Un gran número de transacciones cortas de inserción y actualización concurrentes.",
            "Consultas complejas de agregación sobre grandes volúmenes de datos históricos, mayoritariamente de lectura.",
            "Un esquema muy normalizado (3FN) para evitar redundancias en las actualizaciones.",
            "Datos siempre al día, modificados en tiempo real por cada operación del negocio.",
        ],
        "B",
        "Los sistemas **OLTP** (procesamiento de transacciones en línea) soportan la operativa "
        "diaria: muchas transacciones cortas, concurrentes y con esquemas **normalizados**. Los "
        "**OLAP** (procesamiento analítico en línea) sirven al **análisis**: consultas complejas de "
        "**agregación** sobre **datos históricos** consolidados, casi siempre de solo lectura y con "
        "modelos desnormalizados (estrella).",
        [
            "Describe un sistema OLTP, como la base de datos de una sede electrónica.",
            None,
            "La normalización es propia del OLTP; el OLAP suele desnormalizar para consultar más rápido.",
            "Los datos de un sistema analítico se cargan periódicamente (p. ej., cada noche) y no se modifican operación a operación.",
        ],
        tags=["oltp", "olap"],
    ),
    q(
        T,
        "Según la definición clásica de W. H. Inmon, ¿cuál de las siguientes NO es una característica de un almacén de datos (data warehouse)?",
        [
            "Orientado a temas.",
            "Integrado.",
            "Volátil: los datos se modifican y borran con cada transacción del negocio.",
            "Variable en el tiempo.",
        ],
        "C",
        "Inmon define el almacén de datos como una colección de datos **orientada a temas, "
        "integrada, variable en el tiempo y no volátil**, que da soporte a la toma de decisiones. "
        "**No volátil** significa que los datos, una vez cargados, no se actualizan ni se borran: "
        "se añaden nuevas cargas y se consultan.",
        [
            "Lo es: se organiza por temas del negocio (becas, ciudadanos, expedientes) y no por aplicaciones.",
            "Lo es: integra datos de orígenes distintos con formatos y códigos homogéneos.",
            None,
            "Lo es: guarda la historia y cada dato se asocia a un momento o periodo.",
        ],
        tags=["data-warehouse", "pregunta-negativa"],
    ),
    q(
        T,
        "En el modelado dimensional, ¿en qué se diferencia el esquema en copo de nieve del esquema en estrella?",
        [
            "En el copo de nieve no hay tabla de hechos.",
            "En el copo de nieve las tablas de hechos se normalizan y las dimensiones se desnormalizan.",
            "El copo de nieve solo admite una dimensión, la del tiempo.",
            "En el copo de nieve las dimensiones se normalizan en varias tablas relacionadas, mientras que en la estrella cada dimensión es una sola tabla.",
        ],
        "D",
        "En el **esquema en estrella**, una **tabla de hechos** central (con las medidas y las "
        "claves de las dimensiones) se rodea de **tablas de dimensión desnormalizadas**. En el "
        "**copo de nieve** esas dimensiones se **normalizan** (p. ej., MUNICIPIO → PROVINCIA → "
        "CCAA en tablas separadas): ocupa menos, pero las consultas necesitan más combinaciones "
        "(JOIN).",
        [
            "Ambos esquemas tienen una tabla de hechos central.",
            "Es al revés: lo que se normaliza en el copo de nieve son las dimensiones.",
            "Ambos admiten tantas dimensiones como requiera el análisis.",
            None,
        ],
        tags=["modelo-dimensional", "estrella", "copo-de-nieve"],
    ),
    q(
        T,
        "La implementación OLAP que almacena los datos y sus agregaciones precalculadas en estructuras multidimensionales propias (cubos), en lugar de en tablas relacionales, se denomina:",
        ["MOLAP.", "ROLAP.", "HOLAP.", "OLTP."],
        "A",
        "**MOLAP** (multidimensional) guarda los cubos en estructuras propias, con agregados "
        "precalculados y consultas muy rápidas. **ROLAP** (relacional) consulta directamente las "
        "tablas del almacén con SQL, y **HOLAP** (híbrido) combina ambos: el detalle en el "
        "relacional y los agregados en el cubo.",
        [
            None,
            "ROLAP trabaja sobre tablas relacionales, no sobre estructuras multidimensionales propias.",
            "HOLAP es híbrido: guarda el detalle en tablas relacionales y solo los agregados en el cubo.",
            "OLTP es el procesamiento transaccional de la operativa diaria, no una implementación OLAP.",
        ],
        tags=["olap", "molap"],
    ),
    q(
        T,
        "Un analista consulta en un cuadro de mando el importe de ayudas concedidas por año y, a continuación, despliega uno de los años para verlo por meses. ¿Qué operación OLAP ha realizado?",
        [
            "Roll-up (agregación).",
            "Drill-down (desagregación).",
            "Slice (corte).",
            "Pivot (rotación).",
        ],
        "B",
        "El **drill-down** baja por la **jerarquía** de una dimensión hacia más detalle (año → "
        "trimestre → mes). El **roll-up** hace lo contrario, el **slice** fija un valor de una "
        "dimensión, el **dice** selecciona un subcubo con condiciones en varias dimensiones y el "
        "**pivot** rota los ejes de la vista.",
        [
            "Roll-up sube en la jerarquía, hacia más agregación (de meses a años).",
            None,
            "Slice fija un valor de una dimensión (p. ej., solo el año 2026) y obtiene un corte del cubo.",
            "Pivot cambia la orientación de la tabla (filas por columnas) sin cambiar el nivel de detalle.",
        ],
        tags=["olap", "drill-down"],
    ),
    q(
        T,
        "El cuadro de mando integral (Balanced Scorecard) de Kaplan y Norton organiza los indicadores en cuatro perspectivas. ¿Cuál de las siguientes NO es una de ellas?",
        [
            "Perspectiva financiera.",
            "Perspectiva del cliente.",
            "Perspectiva tecnológica.",
            "Perspectiva de aprendizaje y crecimiento.",
        ],
        "C",
        "El **cuadro de mando integral** traduce la estrategia en objetivos e indicadores desde "
        "**cuatro perspectivas**: **financiera**, **del cliente** (en el sector público, de la "
        "ciudadanía), **de procesos internos** y **de aprendizaje y crecimiento**. La tecnología se "
        "integra en la de aprendizaje y crecimiento, pero no es una perspectiva propia.",
        [
            "Es una de las cuatro perspectivas.",
            "Es una de las cuatro perspectivas (en la Administración, la de la ciudadanía o usuarios).",
            None,
            "Es una de las cuatro perspectivas, que incluye personas, sistemas y cultura de la organización.",
        ],
        tags=["cuadro-de-mando", "pregunta-negativa"],
    ),
]
