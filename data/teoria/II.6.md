# II.6 · Inteligencia artificial, inteligencia de negocio y OLAP

Es el **único tema nuevo** del programa de 2026 (BOE‑A‑2026‑24839, anexo V). Su texto literal es: «Fundamentos de inteligencia artificial, tecnologías asociadas y áreas de aplicación. Uso responsable y riesgos. Inteligencia de negocio y cuadros de mando. OLTP y OLAP». En promoción interna es el **II.4**. Reúne dos mundos que comparten una idea: **convertir datos en decisiones**.

- La **inteligencia artificial (IA)**: qué es, cómo aprenden las máquinas (aprendizaje supervisado, no supervisado y por refuerzo), redes neuronales, IA generativa y grandes modelos de lenguaje, cómo se evalúa un modelo y para qué se usa, también en la Administración.
- El **uso responsable**: sesgos, explicabilidad, privacidad, seguridad y supervisión humana. La parte jurídica, con el Reglamento europeo de IA, está en el tema **I.7**.
- La **inteligencia de negocio** (*business intelligence*, BI): almacenes de datos, ETL, cuadros de mando e indicadores.
- **OLTP y OLAP**: sistemas transaccionales frente a sistemas analíticos, el modelo multidimensional, los cubos y sus operaciones.

El tema se apoya en otros: los SGBD, el HTAP y las bases de datos vectoriales están en el **II.5**; el diseño relacional y la normalización, en el **III.1**; SQL, en el **III.3**; Python y sus bibliotecas, en el **III.2**; la protección de datos y el Reglamento de IA, en el **I.7**.

**Nivel esperado.** Ningún examen TAI ha dedicado aún un tema a la IA. El GSI, que tiene temas equivalentes desde hace años, la pregunta de forma **conceptual**: definiciones, tipos de aprendizaje, qué herramienta sirve para qué, tipos de OLAP y características de un *data warehouse*, a menudo en forma negativa («¿cuál **no** es…?») y con siglas o productos inventados como distractores. Desde 2026 el bloque II entra también en los **dos supuestos prácticos** («bloques II y III o bien II y IV»), así que conviene saber aplicar las fórmulas de las métricas y las operaciones OLAP a un caso.

## 1. Fundamentos de inteligencia artificial

### 1.1 Concepto y evolución

No hay una definición única. Las más útiles para el examen:

- **Reglamento (UE) 2024/1689** (art. 3.1): «sistema de IA» es un sistema **basado en una máquina** diseñado para funcionar con **distintos niveles de autonomía**, que puede mostrar **capacidad de adaptación** tras el despliegue y que, para objetivos explícitos o implícitos, **infiere** de la información de entrada que recibe la manera de generar **resultados de salida**, como predicciones, contenidos, recomendaciones o decisiones, que pueden influir en entornos físicos o virtuales. La palabra clave es **inferir**: un programa que solo ejecuta reglas fijadas por personas no es, en principio, un sistema de IA.
- **Clásica**: disciplina que estudia cómo hacer que las máquinas realicen tareas que, hechas por una persona, requerirían inteligencia (razonar, aprender, percibir, comprender el lenguaje, planificar).

| Hito | Año | Qué aportó |
|---|---|---|
| Alan Turing, «Computing Machinery and Intelligence» | **1950** | Plantea «¿pueden pensar las máquinas?» y propone el **juego de la imitación** (test de Turing): una máquina pasa la prueba si un interrogador humano no la distingue de una persona por sus respuestas escritas |
| Conferencia de **Dartmouth** | **1956** | **John McCarthy** acuña el término «inteligencia artificial». Nace la disciplina |
| **Perceptrón** de Frank Rosenblatt | 1958 | Primera neurona artificial que aprende sus pesos |
| **Sistemas expertos** (DENDRAL, MYCIN) | Años 70–80 | IA simbólica: base de conocimiento con reglas + motor de inferencia |
| «Inviernos de la IA» | Años 70 y finales de los 80 | Caída de la financiación tras expectativas incumplidas |
| **Deep Blue** (IBM) gana a Kaspárov | **1997** | Búsqueda y evaluación de posiciones en ajedrez, sin aprendizaje profundo |
| **AlexNet** | 2012 | Una red convolucional entrenada con GPU arrasa en reconocimiento de imágenes: despega el **aprendizaje profundo** |
| **AlphaGo** (DeepMind) | 2016 | Aprendizaje por refuerzo y redes profundas vencen al campeón de go |
| Arquitectura **Transformer** | **2017** | Artículo «Attention Is All You Need»: base de los grandes modelos de lenguaje |
| **ChatGPT** | Noviembre de 2022 | La IA generativa llega al gran público |

**Clasificaciones habituales**:

| Criterio | Tipos |
|---|---|
| Alcance | **IA débil o estrecha** (resuelve una tarea concreta: todas las actuales) frente a **IA fuerte o general** (AGI: inteligencia comparable a la humana en cualquier tarea; hoy es una hipótesis) |
| Enfoque | **Simbólica** (reglas y lógica explícitas: sistemas expertos, motores de reglas) frente a **conexionista o subsimbólica** (aprende de los datos: redes neuronales). Los sistemas actuales a menudo son **híbridos** |
| Función | **Discriminativa o predictiva** (clasifica, predice) frente a **generativa** (crea texto, imagen, audio, código) |

**Sistema experto**: tiene una **base de conocimiento** (hechos y reglas «si… entonces…» obtenidos de expertos humanos), un **motor de inferencia** que las aplica (encadenamiento **hacia delante**, de los datos a la conclusión, o **hacia atrás**, de la hipótesis a los datos que la confirman), una interfaz de usuario y un **módulo de explicación** que justifica la respuesta.

**Chatbot**: programa que conversa con personas en lenguaje natural. Puede estar basado en reglas o en procesamiento del lenguaje natural y modelos de lenguaje. El GSI de 2024 preguntó qué es un programa que usa IA y PLN para comprender preguntas y responder: un **chatbot** (los distractores eran el test de Turing, la máquina de Turing y Deep Blue).

### 1.2 Aprendizaje automático

El **aprendizaje automático** (*machine learning*, ML) es la rama de la IA en la que el sistema **aprende de los datos** en lugar de seguir reglas programadas. Según la definición clásica de Tom Mitchell (1997), un programa aprende de la **experiencia E** respecto a una **tarea T** y una **medida de rendimiento P** si su rendimiento en T, medido con P, mejora con E.

Elementos básicos: un **conjunto de datos** formado por **ejemplos** (filas) descritos por **características** o atributos (*features*, columnas); en el aprendizaje supervisado, cada ejemplo lleva su **etiqueta** (la respuesta correcta). El resultado del entrenamiento es un **modelo** con sus **parámetros** (aprendidos de los datos). Los **hiperparámetros** (número de capas, tasa de aprendizaje, *k* de k‑NN…) los fija la persona antes de entrenar.

| Tipo | Datos | Tareas | Algoritmos y ejemplos |
|---|---|---|---|
| **Supervisado** | **Etiquetados** (entrada + salida correcta) | **Clasificación** (salida discreta: spam o no, admitir o no) y **regresión** (salida numérica: precio, demanda) | Regresión lineal y **logística** (pese al nombre, clasifica), **árboles de decisión**, *random forest*, *gradient boosting* (XGBoost), máquinas de vectores de soporte (**SVM**), **k‑NN** (k vecinos más próximos), Naive Bayes, redes neuronales |
| **No supervisado** | **Sin etiquetas** | **Agrupamiento** (*clustering*), **reducción de dimensionalidad**, **reglas de asociación**, detección de anomalías | **k‑means**, agrupamiento jerárquico, DBSCAN; **PCA** (análisis de componentes principales); **Apriori** (análisis de la cesta de la compra: «quien compra pan compra leche») |
| **Semisupervisado** | Pocos datos etiquetados y muchos sin etiquetar | Clasificación cuando etiquetar es caro | Autoentrenamiento, propagación de etiquetas |
| **Autosupervisado** | Sin etiquetas humanas: el propio dato genera la etiqueta | **Preentrenamiento** de modelos de lenguaje (predecir la siguiente palabra o la palabra oculta) | GPT, BERT |
| **Por refuerzo** | **No hay conjunto de datos fijo**: un **agente** interactúa con un **entorno** | Decisiones secuenciales: juegos, robótica, control | El agente observa un **estado**, ejecuta una **acción** y recibe una **recompensa**; aprende una **política** que maximiza la recompensa acumulada, equilibrando **exploración** y **explotación**. Q‑learning, AlphaGo, RLHF |

> **Trampa clásica**: **k‑NN** (*k nearest neighbours*) es **supervisado** (clasifica según las etiquetas de los vecinos); **k‑means** es **no supervisado** (agrupa en *k* grupos sin etiquetas). La **regresión logística** **clasifica**.

### 1.3 Entrenar y evaluar un modelo

**División de los datos**:

- **Entrenamiento** (*training*): para ajustar los parámetros.
- **Validación**: para elegir hiperparámetros y comparar modelos.
- **Prueba** (*test*): se usa **una sola vez**, al final, para estimar el rendimiento con datos nunca vistos. Un reparto típico es 70/15/15 u 80/10/10.
- **Validación cruzada de k iteraciones** (*k‑fold*): se divide el conjunto en *k* partes; se entrena *k* veces, cada vez con una parte distinta como validación, y se promedia. Es un **método para evaluar el rendimiento** de un modelo de forma más fiable (no una técnica para «sobreajustarlo»).
- **Fuga de datos** (*data leakage*): información del conjunto de prueba, o del futuro, que se cuela en el entrenamiento y da resultados irrealmente buenos.

**Sobreajuste y subajuste**:

| | **Sobreajuste** (*overfitting*) | **Subajuste** (*underfitting*) |
|---|---|---|
| Qué pasa | El modelo **memoriza** el entrenamiento, ruido incluido, y **generaliza mal** | El modelo es **demasiado simple** y no capta el patrón |
| Síntoma | Error **bajo en entrenamiento** y **alto en validación o prueba** | Error **alto en ambos** |
| Componente del error | **Varianza** alta | **Sesgo** alto |
| Remedios | Más datos, **regularización** (L1/Lasso, L2/Ridge), *dropout* en redes, **parada temprana** (*early stopping*), modelo más simple, validación cruzada, aumento de datos | Modelo más complejo, mejores características, entrenar más |

El **compromiso sesgo‑varianza** (*bias‑variance trade‑off*) resume la idea: al aumentar la complejidad baja el sesgo pero sube la varianza.

**Métricas de clasificación.** Se parte de la **matriz de confusión**, que cruza la clase real con la predicha (en un problema binario con una clase «positiva»):

| | Predicho **positivo** | Predicho **negativo** |
|---|---|---|
| Real **positivo** | **VP** (verdadero positivo) | **FN** (falso negativo, error de tipo II) |
| Real **negativo** | **FP** (falso positivo, error de tipo I) | **VN** (verdadero negativo) |

| Métrica | Fórmula | Pregunta que responde |
|---|---|---|
| **Exactitud** (*accuracy*) | (VP + VN) / total | ¿Qué proporción de predicciones acierta? Engaña con clases desequilibradas |
| **Precisión** (*precision*) | VP / (VP + FP) | De lo que el modelo marca como positivo, ¿cuánto lo es? Importa cuando un **falso positivo** es caro (bloquear un correo legítimo) |
| **Exhaustividad o sensibilidad** (*recall*) | VP / (VP + FN) | De los positivos reales, ¿cuántos detecta? Importa cuando un **falso negativo** es caro (no detectar un fraude o una enfermedad) |
| **Especificidad** | VN / (VN + FP) | De los negativos reales, ¿cuántos reconoce? |
| **F1** | 2 · P · R / (P + R) | **Media armónica** de precisión y exhaustividad: equilibra ambas |

**Ejemplo**. Un filtro de spam analiza 100 correos: 60 son spam. Marca como spam 50 correos, de los que 40 lo son.

- VP = 40, FP = 10, FN = 60 − 40 = 20, VN = 40 − 10 = 30.
- Exactitud = (40 + 30) / 100 = **0,70**.
- Precisión = 40 / 50 = **0,80**.
- Exhaustividad = 40 / 60 ≈ **0,67**.
- F1 = 2 · 0,80 · 0,67 / (0,80 + 0,67) ≈ **0,73**.

Otras métricas: la **curva ROC** representa la tasa de verdaderos positivos frente a la de falsos positivos al variar el umbral, y el **AUC** (área bajo la curva) la resume (0,5 = azar; 1 = perfecto). En **regresión** se usan el error absoluto medio (**MAE**), el error cuadrático medio (**MSE**) y su raíz (**RMSE**), y el coeficiente de determinación **R²**.

> **Ojo con el idioma**: en castellano «precisión» a veces se usa para la **exactitud**. El art. 15 del Reglamento de IA («Precisión, solidez y ciberseguridad») usa «precisión» en ese sentido general.

### 1.4 Redes neuronales y aprendizaje profundo

Una **neurona artificial** multiplica cada entrada por un **peso**, suma los productos y un **sesgo** (*bias*) y aplica una **función de activación** no lineal: **sigmoide** (salida entre 0 y 1), **tanh** (entre −1 y 1), **ReLU** (max(0, x), la más usada en capas ocultas) o **softmax** (convierte las salidas en probabilidades que suman 1, en la última capa de un clasificador multiclase).

Una **red neuronal** organiza las neuronas en **capas**: de **entrada**, **ocultas** y de **salida**. El **aprendizaje profundo** (*deep learning*) usa redes con **muchas capas ocultas**, que aprenden por sí mismas representaciones cada vez más abstractas (en una imagen: bordes, formas, objetos), sin que una persona tenga que definir las características.

**Entrenamiento**:

1. **Propagación hacia delante**: la red calcula su salida.
2. La **función de pérdida** mide el error (entropía cruzada en clasificación, error cuadrático en regresión).
3. **Retropropagación** (*backpropagation*): calcula, con la regla de la cadena, cuánto contribuye cada peso al error.
4. **Descenso del gradiente**: ajusta los pesos en la dirección que reduce el error, con un paso fijado por la **tasa de aprendizaje**. Se trabaja por **lotes** (*batches*) y se repite durante varias **épocas** (pasadas completas por los datos).

| Arquitectura | Para qué | Idea clave |
|---|---|---|
| **Perceptrón multicapa** (MLP, red densa) | Datos tabulares | Cada neurona conectada con todas las de la capa siguiente |
| **Red convolucional** (CNN) | **Imágenes** y visión artificial | Filtros (convoluciones) que detectan patrones locales; capas de *pooling* |
| **Red recurrente** (RNN), **LSTM**, GRU | **Secuencias**: texto, voz, series temporales | Memoria del paso anterior; LSTM resuelve el olvido de dependencias largas |
| **Transformer** | Texto, y hoy también imagen, audio y vídeo | **Mecanismo de atención**: cada elemento pondera la relevancia de todos los demás, en paralelo y sin recurrencia |
| **Red generativa antagónica** (GAN) | Generar imágenes | Un **generador** crea muestras y un **discriminador** intenta distinguirlas de las reales |
| **Autocodificador** (*autoencoder*) | Compresión, detección de anomalías | Codifica la entrada en una representación pequeña y la reconstruye |
| **Modelos de difusión** | Generar imágenes y vídeo | Aprenden a quitar ruido paso a paso a partir de ruido aleatorio |

El entrenamiento profundo exige mucho cálculo en paralelo: se hace en **GPU** (procesadores gráficos), **TPU** (Google) o aceleradores específicos (**NPU**, cada vez más presentes también en los ordenadores personales).

### 1.5 IA generativa y grandes modelos de lenguaje

La **IA generativa** crea contenido nuevo (texto, imágenes, audio, vídeo, código) a partir de una instrucción (*prompt*). Un **gran modelo de lenguaje** (*large language model*, **LLM**) es una red Transformer con miles de millones de parámetros, entrenada con enormes corpus de texto para **predecir el siguiente token**.

| Concepto | Qué es |
|---|---|
| **Token** | Unidad mínima que procesa el modelo: una palabra, un trozo de palabra o un signo. El texto se divide con un **tokenizador** (por ejemplo, BPE). Los precios y límites de los modelos se miden en tokens |
| **Embedding** | Vector numérico que representa el significado de un token o de un texto: textos parecidos tienen vectores cercanos. Es la base de la **búsqueda semántica** y de las bases de datos vectoriales (tema II.5) |
| **Atención** (*self‑attention*) | Mecanismo del Transformer que relaciona cada token con todos los demás del contexto |
| **Codificador y decodificador** | Los modelos solo **codificador** (BERT) comprenden y clasifican texto; los solo **decodificador** (GPT y la mayoría de los LLM conversacionales) generan; los **codificador‑decodificador** (T5, el Transformer original) traducen o resumen |
| **Ventana de contexto** | Cantidad máxima de tokens (instrucción + documentos + respuesta) que el modelo atiende a la vez |
| **Temperatura** | Parámetro que controla la aleatoriedad: baja = respuestas más deterministas; alta = más variadas |
| **Preentrenamiento** | Aprendizaje autosupervisado sobre un corpus enorme: el modelo base |
| **Ajuste fino** (*fine‑tuning*) | Reentrenar el modelo con datos propios o con instrucciones para una tarea o un estilo |
| **Alineamiento** | Ajuste a las preferencias humanas; la técnica más conocida es el **aprendizaje por refuerzo con retroalimentación humana** (RLHF) |
| **Ingeniería de *prompts*** | Redactar instrucciones eficaces: rol, contexto, formato. ***Zero‑shot***: sin ejemplos; ***few‑shot***: con algunos ejemplos en el propio *prompt*; cadena de razonamiento paso a paso |
| **Alucinación** | Respuesta **plausible pero falsa o inventada** (datos, citas, artículos de una ley). Es inherente a cómo genera el modelo: predice texto probable, no consulta una base de hechos |
| **Multimodal** | Modelo que entiende o genera varios tipos de datos (texto, imagen, audio) |
| **Agente** | Sistema que usa un LLM para planificar y **ejecutar acciones** con herramientas (buscar, consultar una base de datos, llamar a una API), no solo para responder |

**Generación aumentada por recuperación (RAG).** Propuesta por Lewis y otros en 2020, conecta el LLM con una **base documental propia** para que responda con información actual y verificable:

1. **Indexación**: los documentos se trocean (*chunks*), se convierten en *embeddings* y se guardan en una **base de datos vectorial**.
2. **Recuperación**: la pregunta del usuario también se convierte en vector y se buscan los fragmentos más **similares**.
3. **Aumento**: esos fragmentos se añaden al *prompt* como contexto.
4. **Generación**: el LLM responde apoyándose en ellos y puede **citar las fuentes**.

RAG **reduce** las alucinaciones (no las elimina), permite usar información que el modelo no vio al entrenarse y evita reentrenarlo cada vez que cambian los documentos.

| | **RAG** | **Ajuste fino** |
|---|---|---|
| Qué cambia | El **contexto** que recibe el modelo | Los **pesos** del modelo |
| Datos que cambian a menudo | Basta con reindexar | Hay que reentrenar |
| Trazabilidad | Puede citar el documento de origen | No sabe de dónde viene cada dato |
| Útil para | Responder sobre normativa, procedimientos o documentación interna | Adaptar el estilo, el formato o una tarea muy concreta |

![Arquitectura simplificada de un LLM con RAG. Arriba, el modelo Transformer: el texto se divide en tokens, se convierte en embeddings con su posición, pasa por N bloques de autoatención y red neuronal, y produce la probabilidad del siguiente token. Debajo, la generación aumentada por recuperación: los documentos se trocean y se guardan como vectores; la pregunta se convierte en vector, se recuperan los fragmentos más similares, se añaden al prompt y el LLM responde citando las fuentes](diagramas/II.6-transformer-rag.svg)

*Figura: un LLM predice el siguiente token; RAG le da, en el prompt, los fragmentos de documentos más parecidos a la pregunta.*

**Modelos de 2026** (orientativo, cambian muy rápido): cerrados como GPT (OpenAI), Gemini (Google) o Claude (Anthropic); de **pesos abiertos** como Llama (Meta), Mistral o Gemma. En España, **ALIA** es la familia pública de modelos abiertos en castellano y lenguas cooficiales, coordinada por el **Barcelona Supercomputing Center–Centro Nacional de Supercomputación (BSC‑CNS)** (tema I.6).

### 1.6 Del dato al modelo en producción: CRISP‑DM y MLOps

**CRISP‑DM** (*Cross‑Industry Standard Process for Data Mining*, 1999–2000) es la metodología de referencia para proyectos de minería de datos y aprendizaje automático. Tiene **seis fases** iterativas: **comprensión del negocio**, **comprensión de los datos**, **preparación de los datos**, **modelado**, **evaluación** y **despliegue**.

**MLOps** aplica al aprendizaje automático las prácticas de DevOps (tema III.9): versionado de datos, código y modelos; pipelines automáticos de entrenamiento y despliegue; registro de modelos; y, sobre todo, **monitorización en producción**. Un modelo se **degrada** con el tiempo aunque nadie lo toque:

- **Deriva de los datos** (*data drift*): cambia la distribución de las **entradas** (llegan clientes de otra edad, otra época del año).
- **Deriva del concepto** (*concept drift*): cambia la **relación** entre entradas y salida (el fraude adopta nuevas formas).

La respuesta es vigilar métricas y distribuciones y **reentrenar**. El GSI de 2025 planteó un caso: un pipeline que cada día publica el modelo con mejor métrica *offline* se degrada en producción; la causa es que **solo optimiza métricas offline y no monitoriza el *data drift* ni el rendimiento real**.

![Ciclo de vida de un modelo de aprendizaje automático: datos, preparación, división en entrenamiento, validación y prueba, entrenamiento, validación con matriz de confusión y validación cruzada, despliegue en producción y monitorización del rendimiento y de la deriva de los datos; si hay deriva o cae el rendimiento, se vuelve a recoger datos y a reentrenar](diagramas/II.6-pipeline-ml.svg)

*Figura: el ciclo no termina en el despliegue; la monitorización de la deriva cierra el bucle.*

## 2. Tecnologías asociadas y áreas de aplicación

### 2.1 Tecnologías asociadas

| Tecnología | Qué hace | Ejemplos de uso |
|---|---|---|
| **Procesamiento del lenguaje natural** (PLN) | Comprender y generar lenguaje humano | Clasificación de escritos, análisis de sentimiento, extracción de entidades (nombres, DNI, fechas), resumen, traducción automática, asistentes conversacionales |
| **Reconocimiento y síntesis de voz** | Voz a texto (ASR) y texto a voz (TTS) | Transcripción de reuniones, atención telefónica, accesibilidad |
| **Visión artificial** | Interpretar imágenes y vídeo | **OCR** y extracción de datos de documentos, detección de objetos, inspección de calidad, imagen médica, reconocimiento facial (muy limitado por el Reglamento de IA) |
| **Sistemas de recomendación** | Sugerir contenidos o productos | Filtrado colaborativo (usuarios parecidos) y basado en contenido |
| **Búsqueda y planificación** | Explorar alternativas para alcanzar un objetivo | Algoritmo **A\***; **minimax** con poda **alfa‑beta** para juegos de dos jugadores; rutas y horarios |
| **Algoritmos genéticos o evolutivos** | Optimizar imitando la selección natural: población, selección, cruce y mutación | Planificación de turnos, diseño |
| **Lógica difusa** | Razonar con valores de verdad graduales («bastante caliente») | Control de electrodomésticos y climatización |
| **Robótica** | IA con un cuerpo físico | Industria, logística, vehículos autónomos |
| **Automatización robótica de procesos** (RPA) | Robots de software que repiten tareas de pantalla con reglas fijas | Por sí sola **no es IA**; combinada con OCR y PLN se habla de **automatización inteligente** |
| **IA en el borde** (*edge AI*) | Ejecutar modelos en el propio dispositivo (móvil, cámara, sensor IoT) | Menos latencia y sin enviar datos a la nube |

**Herramientas** (el GSI pregunta qué es cada una y cuál **no** existe):

| Herramienta | Tipo |
|---|---|
| **Python** | El lenguaje dominante en IA y ciencia de datos (tema III.2) |
| **scikit‑learn** | Biblioteca de Python de **aprendizaje automático clásico**: clasificación, regresión, *clustering*, validación cruzada |
| **TensorFlow** (Google) y **PyTorch** (Meta, hoy en la Linux Foundation) | Bibliotecas de **aprendizaje profundo** |
| **Keras** | API de alto nivel para definir redes neuronales (funciona sobre TensorFlow, JAX o PyTorch) |
| **pandas** y **NumPy** | Tablas de datos y cálculo numérico. **Matplotlib** y **seaborn**: gráficos |
| **Hugging Face** | Repositorio de modelos y conjuntos de datos y biblioteca **Transformers** |
| **R** (con caret o tidymodels y tidyverse) | Estadística y aprendizaje automático |
| **Jupyter** | Cuadernos interactivos de código, resultados y texto |
| **Apache Spark** (MLlib) | Procesamiento distribuido en memoria de grandes volúmenes de datos |
| **ONNX** | Formato abierto para intercambiar modelos entre marcos |
| **LangChain**, **LlamaIndex** | Marcos para construir aplicaciones con LLM, RAG y agentes |
| Plataformas en la nube | Azure Machine Learning y Azure AI Foundry, Amazon SageMaker y Bedrock, Google Vertex AI |

> **Distractores reales del GSI**: «AutomaticDL» no es una biblioteca de redes neuronales (Keras, TensorFlow y PyTorch sí); PHP con Symfony no es un entorno de IA ni de ciencia de datos (Python con PyTorch o TensorFlow, R con tidyverse o caret, y C++ con Eigen o Caffe sí lo son).

### 2.2 Áreas de aplicación

| Ámbito | Ejemplos |
|---|---|
| Sanidad | Apoyo al diagnóstico por imagen, predicción de reingresos, descubrimiento de fármacos |
| Finanzas y seguros | Detección del **fraude**, evaluación de la **solvencia** (*scoring*), atención al cliente |
| Industria y energía | Mantenimiento **predictivo**, control de calidad visual, optimización de redes |
| Transporte | Conducción asistida y autónoma, optimización de rutas y del tráfico |
| Comercio y ocio | Recomendaciones, precios dinámicos, previsión de la demanda |
| Educación | Tutores adaptativos, corrección asistida |
| Ciberseguridad | Detección de anomalías e intrusiones, clasificación de *malware* y *phishing* |
| Agricultura y medio ambiente | Riego de precisión, predicción meteorológica, detección de incendios |

**En la Administración pública** la IA se usa para:

- **Atención a la ciudadanía**: asistentes conversacionales en sedes y teléfonos de información, con respuestas basadas en documentación oficial (RAG).
- **Gestión de expedientes**: clasificar y enrutar escritos de registro, extraer datos de documentos (OCR + PLN), resumir expedientes y proponer borradores, siempre con revisión humana.
- **Detección del fraude** y selección de inspecciones (tributario, de prestaciones, de subvenciones).
- **Traducción** a las lenguas cooficiales, **transcripción** de sesiones y mejora de la **accesibilidad**.
- **Análisis de datos** para diseñar y evaluar políticas públicas, y **ciberseguridad**.
- **Productividad del empleado público**: asistentes de IA en el puesto de trabajo. El programa de 2026 de los cuerpos generales (C1, C2 y GACE) incluye precisamente «Asistentes de inteligencia artificial en el puesto de trabajo. Uso responsable y riesgos».

En la AGE, la **NubeSARA** (la nube privada de la Administración del Estado, gestionada por la Agencia Estatal de Administración Digital) y su CPD de El Escorial se preparan, según el Ministerio (febrero de 2026), para la futura **Plataforma Soberana de IA**, que permitirá desplegar modelos como ALIA y servicios de IA generativa para la ciudadanía y los organismos.

**Base jurídica de la actuación automatizada.** La Ley 40/2015 (art. 41) permite la **actuación administrativa automatizada**, en la que no interviene directamente un empleado público, pero exige establecer antes el **órgano competente** para definir las especificaciones, programar, mantener, supervisar y controlar la calidad del sistema y, en su caso, auditarlo, y el **órgano responsable** a efectos de impugnación (tema I.8). La Ley 15/2022, de igualdad de trato (art. 23), pide a las Administraciones que los algoritmos de toma de decisiones tengan en cuenta la **minimización de sesgos**, la **transparencia** y la **rendición de cuentas**.

## 3. Uso responsable y riesgos

### 3.1 Riesgos

| Riesgo | En qué consiste | Cómo se mitiga |
|---|---|---|
| **Sesgo y discriminación** | El modelo reproduce o amplifica desigualdades presentes en los datos: datos históricos sesgados, muestras poco representativas, etiquetas subjetivas, variables que actúan como sustitutas (código postal por origen) | Datos representativos y examinados, métricas de equidad por grupos, auditorías, revisión humana. El Reglamento de IA exige examinar los sesgos en los datos de los sistemas de alto riesgo (art. 10) |
| **Opacidad** («caja negra») | No se sabe por qué el modelo decide lo que decide | **Explicabilidad** (*explainable AI*, XAI): modelos interpretables (árboles, reglas) o técnicas *post hoc* como **LIME** y **SHAP**, que estiman el peso de cada variable en una predicción; documentación y transparencia |
| **Alucinaciones y errores** | Respuestas falsas con apariencia de verdad | Verificación humana, RAG con fuentes, no usar el resultado como única base de una decisión |
| **Privacidad** | Datos personales en el entrenamiento o en los *prompts*, memorización y reidentificación, decisiones automatizadas | RGPD: base jurídica, **minimización**, información, **evaluación de impacto** (art. 35) y derecho a **no ser objeto de decisiones basadas únicamente en el tratamiento automatizado** (art. 22), con intervención humana (tema I.7) |
| **Seguridad** | **Envenenamiento** de los datos de entrenamiento (*data poisoning*), **ejemplos adversarios** que engañan al modelo, **inyección de instrucciones** (*prompt injection*) en textos o páginas que lee el LLM, robo o extracción del modelo, fuga de información confidencial | Controles del ENS, validación de entradas y salidas, mínimo privilegio para los agentes, pruebas adversariales (*red teaming*) |
| **Sesgo de automatización** | Las personas confían en exceso en lo que dice la máquina | Supervisión humana **efectiva** y formación (alfabetización en IA) |
| **Ultrasuplantaciones** (*deepfakes*) y desinformación | Audio, imagen o vídeo falsos y realistas | Marcado y etiquetado del contenido sintético (art. 50 del Reglamento de IA) |
| **IA en la sombra** (*shadow AI*) | Empleados que usan herramientas no autorizadas con datos de la organización | Política de uso, herramientas corporativas aprobadas, formación |
| Otros | Propiedad intelectual de los datos de entrenamiento, consumo de energía y agua, dependencia de proveedores (soberanía), efectos sobre el empleo | Evaluación previa, contratación con cláusulas adecuadas, modelos abiertos o soberanos |

### 3.2 Principios de una IA fiable

- **Directrices éticas para una IA fiable** del **Grupo de expertos de alto nivel** de la Comisión Europea (abril de 2019). La IA fiable debe ser **lícita, ética y robusta** y cumplir **siete requisitos**: acción y supervisión humanas; solidez técnica y seguridad; gestión de la privacidad y de los datos; transparencia; diversidad, no discriminación y equidad; bienestar social y ambiental; y rendición de cuentas. El Reglamento de IA recoge esta lógica.
- **Principios de la OCDE sobre IA** (2019, actualizados en 2024) y **Recomendación de la UNESCO sobre la ética de la IA** (noviembre de 2021).
- **Normas técnicas**: **ISO/IEC 42001:2023**, primer estándar certificable de **sistema de gestión de la IA**; **ISO/IEC 23894:2023**, gestión del riesgo de la IA; y el **AI RMF 1.0** del NIST estadounidense (enero de 2023).

### 3.3 Marco normativo (resumen; detalle en el tema I.7)

- **Reglamento (UE) 2024/1689 de Inteligencia Artificial**, modificado por el **Reglamento (UE) 2026/1744** («Ómnibus digital sobre IA»). Enfoque **basado en el riesgo**: prácticas **prohibidas** (art. 5), sistemas de **alto riesgo** (art. 6 y anexos I y III) con requisitos y supervisión humana, obligaciones de **transparencia** (art. 50) y riesgo mínimo. Desde el Ómnibus, la **alfabetización en IA** (art. 4) obliga a **adoptar medidas para promoverla**, sin exigir un nivel concreto.
- **RGPD** y **LOPDGDD**: art. 22 RGPD (decisiones automatizadas) y evaluación de impacto.
- **España**: la **AESIA** (Agencia Española de Supervisión de la Inteligencia Artificial, con sede en **A Coruña**, RD 729/2023) supervisa. No hay ley española de IA en vigor: el proyecto de ley orgánica **caducó** con la disolución de las Cortes en octubre de 2026.

### 3.4 La IA en la Administración: la guía de 2026 y las buenas prácticas

El **19 de noviembre de 2026** el Ministerio para la Transformación Digital y de la Función Pública, a través de la Secretaría de Estado de Digitalización e Inteligencia Artificial, publicó la **«Guía para la adopción ética de la inteligencia artificial en las Administraciones públicas»**. Según la nota de prensa:

- Es una herramienta **práctica** para aplicar el Reglamento europeo de IA con **criterios homogéneos** y seguridad jurídica, **sin añadir nuevas cargas administrativas**, y se **actualizará periódicamente**.
- Explica qué es un sistema de IA, **cómo se clasifican por nivel de riesgo** y qué obligaciones tiene la Administración según su papel: **proveedor**, **responsable del despliegue** o **distribuidor**; aclara qué queda fuera del Reglamento, con ejemplos.
- Dedica un capítulo a la **contratación pública** de sistemas de IA: planificar, evaluar riesgos, estimar costes, garantizar la calidad de los datos y redactar pliegos.
- Pone el acento en la **alfabetización en IA** de los empleados públicos, la **gobernanza de los datos**, la **ciberseguridad**, la **transparencia** y la **supervisión humana**.

**Buenas prácticas del empleado público con asistentes de IA**:

1. Usar solo las herramientas **autorizadas** por la organización.
2. **No introducir** datos personales, información clasificada o confidencial en servicios externos no aprobados.
3. **Verificar** siempre el resultado: el asistente puede alucinar normas, artículos o datos.
4. Mantener la **responsabilidad humana**: la IA propone y la persona decide; las decisiones que afectan a derechos necesitan revisión humana y motivación.
5. Ser **transparente**: avisar cuando un contenido se ha generado con IA y cuando la ciudadanía interactúa con un sistema de IA.
6. Respetar la **propiedad intelectual** y la **accesibilidad**.

## 4. Inteligencia de negocio y cuadros de mando

### 4.1 Concepto

La **inteligencia de negocio** (*business intelligence*, **BI**) es el conjunto de estrategias, procesos y tecnologías que **transforman datos en información y conocimiento** para **apoyar la toma de decisiones**. El término lo popularizó Howard Dresner (Gartner) a finales de los años ochenta. Encaja en la pirámide **datos → información → conocimiento → sabiduría** (DIKW).

| Sistema | Para qué |
|---|---|
| **Sistema de soporte a la decisión** (DSS) | Ayudar a mandos intermedios a analizar alternativas con modelos y datos |
| **Sistema de información ejecutiva** (EIS) | Dar a la alta dirección una visión resumida y gráfica de los indicadores clave, con posibilidad de profundizar |
| **Cuadro de mando** | Panel de indicadores para seguir objetivos |
| **OLAP** | Análisis multidimensional interactivo |
| **Minería de datos** | Descubrir patrones ocultos con algoritmos estadísticos y de aprendizaje automático |

| Tipo de analítica | Pregunta | Ejemplo |
|---|---|---|
| **Descriptiva** | ¿Qué ha pasado? | Expedientes resueltos por mes |
| **Diagnóstica** | ¿Por qué ha pasado? | Retrasos por unidad y tipo de trámite |
| **Predictiva** | ¿Qué pasará? | Previsión de solicitudes para la próxima campaña |
| **Prescriptiva** | ¿Qué conviene hacer? | Reasignar personal para no superar el plazo |

> **Trampa del GSI**: **OLTP** **no** es una tecnología de BI (es la fuente operacional de los datos); sí lo son los almacenes de datos, OLAP, los cuadros de mando y la minería de datos.

### 4.2 Arquitectura: del dato operacional al almacén de datos

Una arquitectura de BI clásica tiene estas capas:

1. **Fuentes**: los sistemas **OLTP** (gestión de expedientes, nómina, contabilidad), ficheros, hojas de cálculo y datos externos.
2. **Integración (ETL)** y, a menudo, un **área de preparación** (*staging*) intermedia.
3. **Almacén de datos** (*data warehouse*, DW) y **data marts**.
4. **Explotación**: informes, consultas *ad hoc*, **OLAP**, **cuadros de mando** y minería de datos.
5. Transversal: **metadatos** (qué significa cada dato, de dónde viene, cuándo se cargó) y **calidad del dato**.

**Almacén de datos.** Según **Bill Inmon** (1992), es una colección de datos:

- **orientada a temas** (ciudadanos, expedientes, gasto), no a procesos o aplicaciones;
- **integrada**: datos de fuentes distintas con formatos, códigos y unidades homogéneos;
- **variable en el tiempo** (*time‑variant*): guarda la **historia**, y cada dato está asociado a un momento;
- **no volátil**: los datos se **cargan y se consultan**, pero no se modifican ni se borran en el día a día;

que da soporte a la **toma de decisiones** de la dirección.

> **GSI 2025**: «los datos son actualizados, modificados y borrados constantemente» **no** es una característica de un *data warehouse* (lo es de un sistema OLTP).

| Enfoque | **Inmon** (*top‑down*) | **Kimball** (*bottom‑up*) |
|---|---|---|
| Orden | Primero el **almacén corporativo**, después los data marts que se alimentan de él | Primero **data marts dimensionales** por proceso de negocio, que se integran con **dimensiones conformadas** (compartidas) |
| Modelo del almacén | Relacional **normalizado** (3FN) | **Dimensional** (esquema en estrella) |
| Ventajas | Visión única e integrada | Resultados rápidos, más sencillo |

Otros conceptos:

- **Data mart**: almacén **departamental o temático**, un subconjunto orientado a un área (recursos humanos, gasto). Es **dependiente** si se alimenta del DW corporativo e **independiente** si se carga directamente de las fuentes.
- **ODS** (*operational data store*): almacén de datos **operacional**, integrado pero **actual** y actualizable, para consultas operativas; no guarda historia larga.
- **Data lake** (lago de datos): repositorio que guarda **grandes volúmenes** de datos **en su formato original**, estructurados, semiestructurados y no estructurados, a bajo coste. Aplica el **esquema en lectura** (*schema‑on‑read*), mientras que el DW aplica el **esquema en escritura** (*schema‑on‑write*). Sin gobierno degenera en un «pantano de datos» (*data swamp*).
- **Lakehouse**: combina el lago con las capacidades del almacén (transacciones **ACID**, esquemas, rendimiento SQL) mediante formatos de tabla abiertos como **Delta Lake**, **Apache Iceberg** o **Apache Hudi**. Lo popularizó Databricks.
- **Almacenes en la nube**: Snowflake, Google BigQuery, Amazon Redshift, Azure Synapse y Microsoft Fabric.

> Data lake, lakehouse y *big data* son contenidos del **GSI** (temas II.4 y III.15) más que del TAI. Aquí basta saber definirlos.

**ETL y ELT**

| | **ETL** (*extract, transform, load*) | **ELT** (*extract, load, transform*) |
|---|---|---|
| Orden | Extrae, **transforma** en un servidor intermedio y **carga** el resultado | Extrae, **carga en bruto** en el destino y **transforma dentro** de él |
| Destino típico | Almacén de datos clásico | Almacén en la nube y lago de datos, con mucha capacidad de cálculo |
| Herramientas | Pentaho Data Integration (Kettle), Talend, Informatica PowerCenter, **SSIS** (SQL Server Integration Services), Oracle Data Integrator | dbt (transformación en SQL), Spark; orquestación con Apache Airflow o NiFi |

- **Extracción**: completa o **incremental**, a menudo con **captura de datos de cambio** (CDC), que lee los cambios del registro de transacciones.
- **Transformación**: limpieza, homogeneización de códigos y formatos, eliminación de duplicados, cálculo de campos derivados, agregación y asignación de **claves subrogadas** (claves numéricas propias del almacén, independientes de las de origen).
- **Carga**: inicial y periódica (refresco nocturno, por ejemplo).

**Dimensiones lentamente cambiantes** (*slowly changing dimensions*, SCD). Qué hacer cuando cambia un atributo de una dimensión (un empleado cambia de unidad):

| Tipo | Qué hace | Historia |
|---|---|---|
| **SCD 1** | **Sobrescribe** el valor | Se pierde |
| **SCD 2** | Añade una **fila nueva** con otra clave subrogada y fechas de vigencia o indicador de versión actual | Se conserva **completa** |
| **SCD 3** | Añade una **columna** con el valor anterior | Solo el valor previo |

### 4.3 Cuadros de mando e indicadores

Un **cuadro de mando** (*dashboard*) presenta en una sola vista los **indicadores clave** de una organización o un proceso, con su valor, su **objetivo** y su **evolución**, para detectar desviaciones y actuar.

**Indicador clave de rendimiento** (*key performance indicator*, **KPI**): medida cuantificable del grado de cumplimiento de un objetivo estratégico. Un buen KPI es **SMART**: específico, medible, alcanzable, relevante y acotado en el tiempo. Ejemplos en la Administración: tiempo medio de resolución de un procedimiento, porcentaje de expedientes resueltos en plazo, porcentaje de trámites iniciados por vía electrónica, disponibilidad de la sede electrónica, coste por expediente.

- **Indicador de resultado** (*lagging*): mide lo ya conseguido (expedientes resueltos).
- **Indicador de actuación o adelantado** (*leading*): anticipa el resultado (expedientes pendientes de más de 60 días).
- **Métrica** frente a **KPI**: toda medida es una métrica; solo las ligadas a objetivos clave son KPI.

| Tipo de cuadro | Destinatario | Horizonte |
|---|---|---|
| **Estratégico** | Alta dirección | Objetivos a medio y largo plazo, pocos indicadores muy agregados |
| **Táctico o de gestión** | Mandos intermedios | Seguimiento de departamentos y proyectos |
| **Operativo** | Responsables de un proceso | Tiempo casi real: colas, incidencias, disponibilidad |

**Cuadro de mando integral** (*Balanced Scorecard*, BSC), de **Robert Kaplan y David Norton** (1992). Traduce la estrategia en objetivos e indicadores equilibrados en **cuatro perspectivas**:

1. **Financiera**.
2. **Del cliente** (en el sector público, la **ciudadanía**, que suele colocarse arriba).
3. **De los procesos internos**.
4. **De aprendizaje y crecimiento** (personas, sistemas, cultura).

Los objetivos se enlazan por relaciones causa‑efecto en un **mapa estratégico**. Su aportación es no medir solo lo financiero.

**Elementos y buenas prácticas de diseño**: pocos indicadores bien elegidos; valor actual frente a objetivo y periodo anterior; **semáforos** o umbrales de alerta; gráficos adecuados (líneas para tendencias, barras para comparar categorías; evitar los gráficos 3D y las tartas con muchas porciones); filtros y **navegación hacia el detalle**; fecha de actualización visible; accesibilidad (no depender solo del color).

**Herramientas**: **Microsoft Power BI**, **Tableau**, **Qlik Sense**, Looker (Google), **Apache Superset**, Metabase, Oracle Analytics, SAP BusinessObjects, MicroStrategy y Pentaho. Para métricas técnicas y de monitorización se usan **Grafana** y **Kibana**. La tendencia es la **BI de autoservicio**: el usuario de negocio crea sus propios informes sobre un modelo de datos gobernado.

## 5. OLTP y OLAP

### 5.1 Dos tipos de sistema

| Característica | **OLTP** (*online transaction processing*) | **OLAP** (*online analytical processing*) |
|---|---|---|
| Finalidad | **Operar** el día a día: registrar transacciones | **Analizar** para decidir |
| Usuarios | Muchos: tramitadores, ciudadanos, aplicaciones | Pocos: analistas, directivos |
| Operaciones | Muchas transacciones **cortas** de lectura y **escritura** (INSERT, UPDATE, DELETE) | Consultas **complejas** de **solo lectura** que recorren y agregan millones de filas; cargas periódicas |
| Datos | **Actuales** y de **detalle** | **Históricos**, **integrados** y **agregados** |
| Diseño | Relacional **normalizado** (3FN) para evitar redundancias y anomalías | **Dimensional** y **desnormalizado** (estrella) para consultar rápido |
| Prioridad | Integridad y concurrencia (**ACID**), disponibilidad | Velocidad de consulta y flexibilidad de análisis |
| Medida de rendimiento | **Transacciones por segundo** | **Tiempo de respuesta** de las consultas |
| Tamaño | Gigabytes a pocos terabytes | Terabytes a petabytes |
| Ejemplos | Registro electrónico, gestión de expedientes, cajeros, reservas | Almacén de datos con cubos de gasto, cuadros de mando de gestión |

**Edgar F. Codd**, el padre del modelo relacional, acuñó el término **OLAP** en **1993** y propuso doce reglas para estos sistemas. Nigel Pendse lo resumió en la definición **FASMI**: *Fast Analysis of Shared Multidimensional Information*. Los sistemas **HTAP** (híbridos) hacen ambas cosas sobre los mismos datos, con almacenamiento en memoria y por columnas (tema II.5).

![Comparación entre OLTP y OLAP. A la izquierda, los sistemas operacionales: muchas transacciones cortas de lectura y escritura sobre datos actuales y normalizados. En el centro, el proceso ETL extrae, transforma y carga. A la derecha, el almacén de datos histórico e integrado, los data marts y las herramientas OLAP y de cuadros de mando, con consultas complejas de solo lectura](diagramas/II.6-oltp-olap.svg)

*Figura: los OLTP alimentan, mediante ETL, el almacén de datos que explotan OLAP y los cuadros de mando.*

### 5.2 El modelo multidimensional

| Concepto | Qué es | Ejemplo |
|---|---|---|
| **Hecho** | Acontecimiento del negocio que se mide | Una resolución de expediente, una venta |
| **Medida** | Valor numérico del hecho que se agrega | Importe, número de expedientes, días de tramitación |
| **Dimensión** | Perspectiva de análisis: responde a quién, qué, dónde y cuándo | **Tiempo**, procedimiento, unidad, provincia |
| **Jerarquía** | Niveles de una dimensión de lo detallado a lo general | Día → mes → trimestre → año; municipio → provincia → comunidad |
| **Granularidad** (grano) | Nivel de detalle de cada fila de la tabla de hechos | Un expediente resuelto, o el total diario por unidad |
| **Cubo** (hipercubo si hay más de tres dimensiones) | Estructura en la que cada celda guarda las medidas para una combinación de valores de las dimensiones | Importe por mes, procedimiento y provincia |

**Tipos de medidas**: **aditivas** (se suman por todas las dimensiones: importe), **semiaditivas** (se suman por algunas pero no por el tiempo: un saldo o una plantilla a fin de mes) y **no aditivas** (porcentajes y ratios: se recalculan, no se suman).

**Esquemas**:

| Esquema | Estructura | Ventajas e inconvenientes |
|---|---|---|
| **Estrella** | Una **tabla de hechos** central (claves ajenas a cada dimensión + medidas) rodeada de **una tabla por dimensión**, **desnormalizada** | Consultas simples y rápidas (pocas combinaciones); redundancia en las dimensiones. Es el preferido por Kimball |
| **Copo de nieve** (*snowflake*) | Las dimensiones se **normalizan** en varias tablas (provincia → comunidad autónoma) | Menos redundancia y espacio; **más combinaciones** (*joins*) y consultas más lentas |
| **Constelación** (galaxia) | **Varias tablas de hechos** que comparten dimensiones | Modela varios procesos con dimensiones conformadas |

Otros términos: **clave subrogada**; **dimensión conformada** (compartida por varias tablas de hechos con el mismo significado); **dimensión degenerada** (un atributo, como el número de expediente, que se guarda en la tabla de hechos sin tabla de dimensión); **tabla de hechos sin hechos** (*factless*: registra que algo ocurrió, como una asistencia, sin medidas numéricas).

![Esquema en estrella de un almacén de datos de expedientes: la tabla de hechos Resoluciones, con las claves de fecha, procedimiento, unidad y territorio y las medidas número de expedientes, días de tramitación e importe, en el centro; alrededor, las dimensiones Tiempo, Procedimiento, Unidad y Territorio con sus atributos y jerarquías. En el copo de nieve, Territorio se dividiría en Municipio, Provincia y Comunidad autónoma](diagramas/II.6-esquema-estrella.svg)

*Figura: en la estrella cada dimensión es una sola tabla desnormalizada; el copo de nieve la normaliza en varias.*

### 5.3 Operaciones OLAP

| Operación | Qué hace | Ejemplo sobre un cubo de expedientes (tiempo × procedimiento × provincia) |
|---|---|---|
| ***Roll‑up*** (agregar, consolidar) | **Sube** en una jerarquía o elimina una dimensión: menos detalle | De meses a **trimestres** |
| ***Drill‑down*** (desagregar, profundizar) | **Baja** en una jerarquía: más detalle. Es lo contrario del *roll‑up* | Del trimestre a sus **meses** |
| ***Slice*** (rebanar) | **Fija un valor de una dimensión** y obtiene un corte con una dimensión menos | Solo el año **2026** |
| ***Dice*** (dado) | **Selecciona rangos o valores en varias dimensiones** y obtiene un subcubo | 2025–2026, dos procedimientos y tres provincias |
| ***Pivot*** (rotar) | **Intercambia los ejes** de presentación, sin cambiar los datos | Provincias en columnas y meses en filas |
| ***Drill‑across*** | Combina medidas de **varias tablas de hechos** que comparten dimensiones | Expedientes resueltos y recursos presentados por procedimiento |
| ***Drill‑through*** | Llega desde una celda agregada hasta las **filas de detalle** de origen | Ver los expedientes concretos de una celda |

![Cubo OLAP de expedientes con tres dimensiones: tiempo, procedimiento y provincia. Alrededor, las operaciones: slice fija un año y deja una rebanada; dice selecciona un subcubo con rangos en varias dimensiones; roll-up sube de meses a trimestres; drill-down baja de trimestres a meses; y pivot intercambia filas y columnas](diagramas/II.6-cubo-olap.svg)

*Figura: slice corta por un valor, dice extrae un subcubo, roll‑up y drill‑down suben y bajan en la jerarquía, pivot gira los ejes.*

**En SQL**, desde SQL:1999, `GROUP BY ROLLUP (año, mes)` calcula los subtotales jerárquicos y el total general; `GROUP BY CUBE (a, b)` calcula **todas** las combinaciones de subtotales; y `GROUPING SETS` permite elegir cuáles. Para cubos se usan además **MDX** (*MultiDimensional eXpressions*, de Microsoft, consultas sobre cubos) y **DAX** (fórmulas de Power BI y de los modelos tabulares de Analysis Services).

```sql
SELECT anio, trimestre, SUM(num_expedientes) AS total
FROM hechos_resoluciones h JOIN dim_tiempo t ON h.id_fecha = t.id_fecha
GROUP BY ROLLUP (anio, trimestre);   -- filas por trimestre, subtotal por año y total general
```

### 5.4 Tipos de OLAP

| Tipo | Almacenamiento | Ventajas | Inconvenientes | Ejemplos |
|---|---|---|---|---|
| **MOLAP** (multidimensional) | Base de datos **multidimensional** propia con los agregados **precalculados** | Respuesta **muy rápida** | Menos escalable; tiempo de procesamiento del cubo; datos duplicados | Oracle Essbase, SSAS en modo multidimensional |
| **ROLAP** (relacional) | Sobre la **base de datos relacional** (esquema en estrella); el motor traduce a **SQL** | **Escalable**, datos al día, sin duplicar | Más lento en consultas complejas | MicroStrategy, Mondrian (Pentaho) |
| **HOLAP** (híbrido) | **Agregados en MOLAP** y **detalle en ROLAP** | Equilibrio entre velocidad y escalabilidad | Más complejo | SQL Server Analysis Services lo ofrece |

Variantes menos frecuentes: **DOLAP** (de escritorio: el cubo se descarga al equipo del usuario), **WOLAP** (acceso web) y el OLAP **en memoria y por columnas** (modelos tabulares de Analysis Services y Power BI, SAP HANA). **SQL Server Analysis Services** (SSAS) es el componente OLAP de SQL Server (tema II.5).

> **GSI 2024**: «SOLAP Spiral» **no** es un tipo de OLAP. Los tipos son MOLAP, ROLAP y HOLAP (y las variantes citadas).

### 5.5 OLAP frente a minería de datos

- **OLAP** responde a preguntas que el usuario **ya sabe formular** («¿cuánto se gastó por provincia?»): navegación y agregación guiadas por una hipótesis.
- La **minería de datos** **descubre** patrones que nadie había planteado (grupos de expedientes con comportamiento parecido, reglas de asociación, anomalías) con técnicas estadísticas y de aprendizaje automático. Forma parte del proceso **KDD** (*knowledge discovery in databases*, Fayyad y otros, 1996): selección, preprocesamiento, transformación, minería e interpretación.

## Normativa y estándares clave

| Norma o estándar | Qué regula | Puntos clave |
|---|---|---|
| **BOE‑A‑2026‑24839**, anexo V | Programa TAI de 2026 | Tema II.6 nuevo; supuestos «II y III» o «II y IV» |
| **Reglamento (UE) 2024/1689** (RIA) y **Reglamento (UE) 2026/1744** (Ómnibus) | IA en la UE | Art. 3.1 (sistema de IA), art. 4 (alfabetización, obligación de medios), art. 5 (prohibiciones), art. 10 (datos y sesgos), arts. 13–14 (transparencia y supervisión humana), art. 50 (transparencia) |
| **RGPD** (2016/679) | Protección de datos | Art. 22 (decisiones automatizadas) y art. 35 (evaluación de impacto) |
| **Ley 40/2015** | Régimen jurídico del sector público | Art. 41 (actuación administrativa automatizada) |
| **Ley 15/2022** | Igualdad de trato | Art. 23 (IA y decisiones automatizadas) |
| **RD 729/2023** | Estatuto de la AESIA | Sede en A Coruña |
| Guía para la adopción ética de la IA en las AA. PP. | Orientación (MTDFP, noviembre de 2026) | Clasificación por riesgo, roles, contratación, supervisión humana |
| Directrices éticas para una IA fiable (2019) | Ética (Comisión Europea) | Lícita, ética y robusta; siete requisitos |
| **ISO/IEC 42001:2023**, ISO/IEC 23894:2023, NIST AI RMF 1.0 | Gestión de la IA y de sus riesgos | Sistema de gestión certificable |
| SQL:1999 (ISO/IEC 9075) | SQL analítico | `ROLLUP`, `CUBE`, `GROUPING SETS` |

## Lo que más cae en el examen

**Ningún examen TAI** de 2015 a 2025 ha tenido un tema de IA ni de inteligencia de negocio. Con el temario anterior, las preguntas más cercanas cayeron en otros temas:

| Pregunta oficial | Tema actual | Concepto |
|---|---|---|
| LI 2021, supuesto I, 10 | III.2 | **Keras** como biblioteca de *machine learning* para Python (distractores: Yum, Mahotas, Openpyxl) |
| LI 2025, supuesto I, 14 | III.2 | `import tensorflow as tf` para definir una red neuronal |
| LI 2023, 35 y reserva 3 | II.5 | **SQL Server Machine Learning Services** ejecuta Python y R con los datos relacionales; el paquete **RevoScaleR** |

El **GSI** sí pregunta estos contenidos desde 2019, con tres a seis preguntas por examen, y es la mejor guía de estilo: qué **no** es una característica de un *data warehouse*; qué **no** es un tipo de OLAP; qué es un *data lake*; qué es Spark o la validación cruzada; qué biblioteca de redes neuronales **no** existe; qué es un chatbot; o el algoritmo minimax.

Lo más probable en 2027, por el texto del tema y por el estilo del INAP:

- tipos de aprendizaje y sus algoritmos (k‑NN frente a k‑means, refuerzo);
- sobreajuste, validación cruzada y las fórmulas de **precisión, exhaustividad y F1**;
- conceptos de IA generativa: token, alucinación, RAG, *prompt*;
- riesgos y principios de uso responsable, y supervisión humana;
- características de un *data warehouse* (Inmon), ETL, data mart frente a data lake;
- OLTP frente a OLAP, esquema en **estrella** frente a **copo de nieve**, operaciones (*roll‑up*, *drill‑down*, *slice*, *dice*, *pivot*) y **MOLAP, ROLAP y HOLAP**;
- cuadro de mando integral y KPI;
- en el **supuesto práctico**, calcular métricas a partir de una matriz de confusión, elegir la operación OLAP para un informe o decidir entre RAG y ajuste fino.

## Trampas habituales

- **k‑NN** es supervisado; **k‑means** es no supervisado. La **regresión logística** clasifica.
- **Clasificación** predice una categoría; **regresión**, un número; **agrupamiento**, grupos sin etiquetas previas.
- El aprendizaje **por refuerzo** no usa un conjunto de datos etiquetado: aprende de **recompensas** al interactuar con un entorno.
- **Sobreajuste**: error bajo en entrenamiento y alto en prueba (alta **varianza**). **Subajuste**: alto en ambos (alto **sesgo**).
- La **validación cruzada** sirve para **evaluar** el modelo, no para sobreajustarlo ni para «limpiar» los datos. El conjunto de **prueba** se usa al final y una vez.
- **Precisión** = VP / (VP + FP); **exhaustividad** = VP / (VP + FN). No confundirlas con la **exactitud**, (VP + VN) / total, que engaña con clases desequilibradas. **F1** es la media **armónica**, no la aritmética.
- Un **Transformer** se basa en la **atención**, no en la recurrencia ni en las convoluciones.
- **RAG** no reentrena el modelo: añade documentos recuperados al *prompt*. Reduce las alucinaciones, pero no las elimina.
- **Alucinación** no es un fallo de seguridad ni un virus: es una respuesta falsa pero verosímil.
- **Deep Blue** (1997) no usaba aprendizaje profundo; **AlphaGo** (2016) sí, junto con aprendizaje por refuerzo.
- La **RPA** por sí sola no es IA: repite reglas fijas.
- **Keras**, **TensorFlow**, **PyTorch** y **scikit‑learn** existen; «AutomaticDL» no.
- **Data warehouse**: orientado a temas, integrado, variable en el tiempo y **no volátil**. Los datos **no** se actualizan ni se borran constantemente.
- **OLTP** no es una herramienta de BI: es la **fuente** de los datos.
- **Data lake**: datos en bruto y **esquema en lectura**; **data warehouse**: datos depurados y **esquema en escritura**.
- **Estrella**: dimensiones **desnormalizadas**, una tabla por dimensión. **Copo de nieve**: dimensiones **normalizadas**, más tablas y más *joins*.
- **Slice** fija **una** dimensión; **dice** filtra **varias** y devuelve un subcubo. **Pivot** solo gira la vista.
- **Roll‑up** = menos detalle (subir); **drill‑down** = más detalle (bajar).
- **MOLAP** = rápido y precalculado; **ROLAP** = sobre tablas relacionales y escalable; **HOLAP** = mezcla. «SOLAP Spiral» no existe.
- **SCD tipo 2** conserva la historia con filas nuevas; el **tipo 1** sobrescribe.
- **Cuadro de mando integral** (Kaplan y Norton): cuatro perspectivas, **financiera, cliente, procesos internos y aprendizaje y crecimiento**.
- El art. 22 RGPD no prohíbe toda automatización: da derecho a no ser objeto de decisiones **basadas únicamente** en el tratamiento automatizado con efectos jurídicos o significativos, salvo excepciones con **intervención humana**.

## Repaso rápido

- IA según el RIA: sistema basado en una máquina, con autonomía, que **infiere** cómo generar resultados de salida.
- Turing 1950; Dartmouth 1956 (McCarthy); Transformer 2017; ChatGPT 2022.
- Aprendizaje supervisado (etiquetas: clasificación y regresión), no supervisado (*clustering*, PCA, asociación) y por refuerzo (agente, recompensa, política).
- Datos de entrenamiento, validación y prueba; validación cruzada *k‑fold*; sobreajuste frente a subajuste.
- Exactitud (VP + VN)/total; precisión VP/(VP + FP); exhaustividad VP/(VP + FN); F1 = 2PR/(P + R).
- Neurona: pesos, sesgo y activación (ReLU, sigmoide, softmax); entrenamiento con retropropagación y descenso del gradiente.
- CNN para imágenes; RNN y LSTM para secuencias; Transformer con atención; GAN y difusión para generar.
- LLM: tokens, *embeddings*, ventana de contexto, temperatura, preentrenamiento, ajuste fino, RLHF, alucinación.
- RAG: indexar en una base vectorial, recuperar por similitud, aumentar el *prompt* y generar con fuentes.
- CRISP‑DM, seis fases; MLOps; vigilar la deriva de datos y de concepto y reentrenar.
- Riesgos: sesgo, opacidad, alucinación, privacidad, seguridad (envenenamiento, inyección de *prompts*), sesgo de automatización, *deepfakes*.
- IA fiable: lícita, ética y robusta; siete requisitos; ISO/IEC 42001.
- Guía para la adopción ética de la IA en las AA. PP. (MTDFP, 19‑11‑2026): riesgo, roles, contratación, supervisión humana.
- BI: datos → información → conocimiento → decisión; analítica descriptiva, diagnóstica, predictiva y prescriptiva.
- DW (Inmon): orientado a temas, integrado, variable en el tiempo y no volátil. Inmon *top‑down* frente a Kimball *bottom‑up*.
- ETL frente a ELT; data mart, ODS, data lake y lakehouse; SCD 1, 2 y 3.
- KPI SMART; cuadro de mando estratégico, táctico y operativo; cuadro de mando integral con cuatro perspectivas.
- OLTP: transacciones cortas, datos actuales, normalizado. OLAP: consultas complejas, histórico, dimensional.
- Hechos, medidas, dimensiones, jerarquías y grano; estrella, copo de nieve y constelación.
- *Roll‑up*, *drill‑down*, *slice*, *dice*, *pivot*, *drill‑across* y *drill‑through*; `ROLLUP`, `CUBE`, MDX y DAX.
- MOLAP, ROLAP y HOLAP.

## Fuentes

- [BOE‑A‑2026‑24839, convocatoria TAI 2026, anexos V y VI (BOE)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839)
- [Reglamento (UE) 2024/1689, de Inteligencia Artificial (BOE, DOUE‑L‑2024‑81079)](https://www.boe.es/buscar/doc.php?id=DOUE-L-2024-81079)
- [Reglamento (UE) 2026/1744, Ómnibus digital sobre IA (BOE, DOUE‑L‑2026‑81147)](https://www.boe.es/buscar/doc.php?id=DOUE-L-2026-81147)
- [Guía para la adopción ética de la inteligencia artificial en las Administraciones públicas, nota de prensa del MTDFP (19‑11‑2026)](https://digital.gob.es/comunicacion/notas-prensa/secretaria-digitalizacion-e-inteligencia-artificial/2026/11/publicada-la--guia-para-la-adopcion-etica-de-la-inteligencia-art)
- [Comisión Europea: Directrices éticas para una IA fiable (2019)](https://digital-strategy.ec.europa.eu/es/library/ethics-guidelines-trustworthy-ai)
- [ISO/IEC 42001:2023, sistemas de gestión de la IA](https://www.iso.org/standard/81230.html)
- [Vaswani y otros (2017), Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- [Lewis y otros (2020), Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [scikit-learn: evaluación de modelos y validación cruzada](https://scikit-learn.org/stable/modules/model_evaluation.html)
- [Ley 40/2015, de Régimen Jurídico del Sector Público, art. 41 (BOE)](https://www.boe.es/buscar/act.php?id=BOE-A-2015-10566)
- [Ley 15/2022, integral para la igualdad de trato y la no discriminación (BOE)](https://www.boe.es/buscar/act.php?id=BOE-A-2022-11589)
- [Real Decreto 729/2023, Estatuto de la AESIA (BOE)](https://www.boe.es/buscar/act.php?id=BOE-A-2023-18911)
- [MTDFP: visita al CPD de El Escorial y NubeSARA (13‑2‑2026)](https://digital.gob.es/content/dam/portal-mtdfp/comunicacion/comunicacion_ministro/2026/02/2026-02-13/NdP_CentroDatos.pdf)
