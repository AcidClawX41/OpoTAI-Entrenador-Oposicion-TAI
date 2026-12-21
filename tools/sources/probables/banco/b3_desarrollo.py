# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Bloque III · Desarrollo de sistemas (36 preguntas)."""

from banco.comun import q

QUESTIONS = [
    # --- III.1 Modelado de datos ---------------------------------------------------------------
    q(
        "III.1",
        "Una relación está en segunda forma normal (2FN) si está en primera forma normal y además:",
        [
            "Todo atributo no primo depende de forma completa de cada clave candidata, es decir, no depende solo de una parte de una clave compuesta.",
            "No hay dependencias transitivas de atributos no primos respecto de la clave.",
            "Todo determinante es clave candidata.",
            "No contiene dependencias multivaluadas no triviales.",
        ],
        "A",
        "La **2FN** elimina las **dependencias parciales**: ningún atributo no primo (que no forma "
        "parte de una clave candidata) puede depender solo de **una parte** de una clave "
        "compuesta. Si la clave es simple y está en 1FN, ya está en 2FN. La **3FN** elimina además "
        "las dependencias **transitivas**; la **FNBC** exige que todo **determinante** sea clave "
        "candidata; y la **4FN** elimina las dependencias **multivaluadas**.",
        [
            "Correcta: la 2FN prohíbe las dependencias parciales de una clave compuesta.",
            "Es la condición adicional de la tercera forma normal (3FN).",
            "Es la definición de la forma normal de Boyce-Codd (FNBC).",
            "Es la condición de la cuarta forma normal (4FN).",
        ],
        refs=["Codd (1971): formas normales; diseño lógico relacional"],
        tags=["normalizacion", "formas-normales"],
        freq="media",
    ),
    q(
        "III.1",
        "En el modelo entidad-relación, una entidad débil por identificación es aquella que:",
        [
            "No tiene ningún atributo propio.",
            "No puede identificarse solo con sus propios atributos y necesita la clave de la entidad fuerte de la que depende.",
            "Participa en una relación con cardinalidad máxima N.",
            "Solo tiene atributos derivados.",
        ],
        "B",
        "Una **entidad débil** depende de otra (**fuerte**). Es débil **por existencia** si no "
        "puede existir sin ella y **por identificación** si, además, sus atributos no bastan para "
        "identificarla y su clave se forma con la **clave de la entidad fuerte** más un "
        "**discriminador** (p. ej., LÍNEA de una FACTURA: número de factura + número de línea). En "
        "el paso a tablas, la clave de la fuerte entra en la clave primaria de la débil.",
        [
            "Una entidad débil sí tiene atributos propios (por ejemplo, su discriminador).",
            "Correcta: su clave incluye la de la entidad fuerte de la que depende.",
            "La cardinalidad N la tienen muchas entidades fuertes; no define la debilidad.",
            "Los atributos derivados se calculan a partir de otros y no tienen relación con la debilidad.",
        ],
        refs=["Chen (1976): modelo entidad-relación"],
        tags=["modelo-er", "entidad-debil"],
        freq="alta",
    ),
    q(
        "III.1",
        "Al pasar al modelo relacional una relación N:M entre ALUMNO y ASIGNATURA que tiene el atributo «nota», lo correcto es:",
        [
            "Añadir la clave de ASIGNATURA como clave ajena en ALUMNO, junto con la nota.",
            "Añadir la clave de ALUMNO como clave ajena en ASIGNATURA, junto con la nota.",
            "Crear una tabla nueva (p. ej., MATRÍCULA) cuya clave primaria combine las claves de ALUMNO y de ASIGNATURA, que son a la vez claves ajenas, e incluya la nota.",
            "Fusionar ALUMNO y ASIGNATURA en una sola tabla.",
        ],
        "C",
        "Una relación **N:M** siempre genera una **tabla intermedia** cuya **clave primaria** es la "
        "combinación de las claves de las entidades que relaciona (cada una, **clave ajena** a su "
        "tabla) y que recoge los **atributos de la relación** (aquí, la nota). Propagar una clave "
        "ajena a una de las tablas solo sirve en las relaciones **1:N** (va al lado N) y **1:1**.",
        [
            "Un alumno cursa varias asignaturas: una sola clave ajena en ALUMNO no puede recogerlas.",
            "Una asignatura tiene varios alumnos: tampoco cabe una sola clave ajena en ASIGNATURA.",
            "Correcta: la relación N:M se transforma en una tabla con las dos claves y sus atributos.",
            "Fusionar las tablas repetiría datos y violaría la normalización.",
        ],
        refs=["Transformación del modelo E/R al modelo relacional"],
        tags=["modelo-er", "modelo-relacional", "claves"],
        freq="alta",
    ),
    q(
        "III.1",
        "Al transformar al modelo relacional un atributo multivaluado, como los varios teléfonos de contacto de un CIUDADANO:",
        [
            "Se guarda en una sola columna con los valores separados por comas.",
            "Se crea una columna por cada teléfono posible (telefono1, telefono2…).",
            "Se descarta, porque el modelo relacional no puede representarlo.",
            "Se crea una tabla nueva con la clave de CIUDADANO como clave ajena y el teléfono, y la clave primaria la forman ambos.",
        ],
        "D",
        "El modelo relacional exige **valores atómicos** (1FN). Un atributo **multivaluado** se "
        "lleva a una **tabla propia**, p. ej. TELEFONO(id_ciudadano, telefono), con "
        "**id_ciudadano** como **clave ajena** a CIUDADANO y la pareja como **clave primaria**. Así "
        "cada ciudadano puede tener cualquier número de teléfonos sin nulos ni listas.",
        [
            "Una lista en una columna rompe la atomicidad (1FN) y complica las consultas.",
            "Fija un máximo artificial de teléfonos y llena la tabla de nulos.",
            "Sí puede representarse, con una tabla aparte.",
            "Correcta: tabla propia con clave ajena al propietario.",
        ],
        refs=["Diseño lógico relacional: primera forma normal"],
        tags=["modelo-er", "modelo-relacional", "1fn"],
        freq="alta",
    ),
    # --- III.2 Programación ----------------------------------------------------------------------
    q(
        "III.2",
        "Si un subprograma recibe un parámetro por valor y modifica ese parámetro dentro de su cuerpo:",
        [
            "El cambio solo afecta a la copia local: la variable original del llamador no cambia.",
            "El cambio se refleja en la variable original del llamador.",
            "Se produce un error de compilación en cualquier lenguaje.",
            "El parámetro pasa a ser una variable global.",
        ],
        "A",
        "En el **paso por valor** el subprograma recibe una **copia** del argumento: lo que haga "
        "con ella no afecta a la variable del llamador. En el **paso por referencia** recibe su "
        "**dirección**, de modo que los cambios sí se ven fuera. En Java todo se pasa por valor, "
        "pero cuando el valor es una **referencia a un objeto**, el método puede cambiar el estado "
        "de ese objeto (no la referencia del llamador).",
        [
            "Correcta: el paso por valor trabaja sobre una copia.",
            "Eso ocurre con el paso por referencia (o salida), no por valor.",
            "Modificar un parámetro por valor está permitido en la mayoría de lenguajes.",
            "El ámbito del parámetro sigue siendo local al subprograma.",
        ],
        refs=["Lenguajes de programación: paso de parámetros"],
        tags=["programacion", "paso-de-parametros"],
        freq="alta",
    ),
    q(
        "III.2",
        "Una función recursiva bien diseñada debe tener:",
        [
            "Un bucle while que sustituya a las llamadas recursivas.",
            "Al menos un caso base que se resuelva sin una nueva llamada, y llamadas que se acerquen a él, para no desbordar la pila.",
            "Variables globales donde guardar el resultado de cada llamada.",
            "Un número de llamadas fijado en tiempo de compilación.",
        ],
        "B",
        "Una función **recursiva** se llama a sí misma con un problema **más pequeño**. Necesita "
        "un **caso base** (p. ej., factorial(0) = 1) y que cada llamada **progrese** hacia él; si "
        "no, la recursión no termina y se agota la **pila de llamadas** (*stack overflow*). Toda "
        "recursión puede reescribirse de forma iterativa, pero eso ya no es recursión.",
        [
            "Sustituir las llamadas por un bucle es convertirla en iterativa, no diseñarla bien.",
            "Correcta: caso base y progreso hacia él.",
            "No hace falta ninguna variable global; el resultado se devuelve en cada llamada.",
            "El número de llamadas depende de los datos de entrada, no se fija al compilar.",
        ],
        refs=["Lenguajes de programación: recursividad"],
        tags=["programacion", "recursividad"],
        freq="alta",
    ),
    q(
        "III.2",
        "En lenguajes con evaluación en cortocircuito, como Java, C o JavaScript, ¿qué ocurre al evaluar `(x != 0) && (10 / x > 2)` con x = 0?",
        [
            "Se produce siempre una división por cero.",
            "Se evalúan los dos operandos y el resultado es verdadero.",
            "El segundo operando no se evalúa, porque el primero es falso, y el resultado es falso sin error.",
            "El resultado es indefinido.",
        ],
        "C",
        "Con **evaluación en cortocircuito**, `&&` deja de evaluar en cuanto un operando es "
        "**falso** (el resultado ya es falso) y `||` en cuanto uno es **verdadero**. Con x = 0, "
        "`x != 0` es falso y **no se llega a dividir**. Por eso se suele escribir primero la "
        "comprobación de seguridad. En Java, los operadores `&` y `|` sobre booleanos evalúan "
        "siempre los dos lados.",
        [
            "No hay división: el primer operando falso corta la evaluación.",
            "El primer operando es falso, así que la conjunción no puede ser verdadera.",
            "Correcta: el cortocircuito evita evaluar la división.",
            "El resultado está bien definido: falso.",
        ],
        refs=["Lenguajes de programación: operadores lógicos y evaluación en cortocircuito"],
        tags=["programacion", "operadores"],
        freq="alta",
    ),
    # --- III.3 SQL ----------------------------------------------------------------------------------
    q(
        "III.3",
        "Dadas las tablas EMPLEADO y DEPARTAMENTO, ¿qué devuelve la consulta `SELECT e.nombre, d.nombre FROM EMPLEADO e LEFT OUTER JOIN DEPARTAMENTO d ON e.id_dep = d.id`?",
        [
            "Solo los empleados que tienen un departamento asignado.",
            "Todos los departamentos, tengan o no empleados.",
            "El producto cartesiano de las dos tablas.",
            "Todos los empleados y, para los que no tienen departamento, NULL en las columnas de DEPARTAMENTO.",
        ],
        "D",
        "El **LEFT OUTER JOIN** devuelve **todas las filas de la tabla de la izquierda** "
        "(EMPLEADO) y, si no hay fila que case en la derecha, rellena sus columnas con **NULL**. "
        "El **INNER JOIN** solo devuelve las filas que casan; el **RIGHT JOIN** conserva todas las "
        "de la derecha; el **FULL JOIN**, las de ambas; y el **CROSS JOIN**, el producto "
        "cartesiano.",
        [
            "Es el resultado de un INNER JOIN.",
            "Sería un RIGHT OUTER JOIN (o cambiar el orden de las tablas).",
            "El producto cartesiano es el CROSS JOIN, sin condición de combinación.",
            "Correcta: conserva todas las filas de la izquierda y rellena con NULL.",
        ],
        refs=["ISO/IEC 9075 (SQL): joined table"],
        tags=["sql", "join"],
        freq="alta",
    ),
    q(
        "III.3",
        "En SQL, la sentencia `GRANT SELECT ON expedientes TO ana WITH GRANT OPTION` permite al usuario ana:",
        [
            "Consultar la tabla expedientes y conceder a su vez ese mismo privilegio a otros usuarios.",
            "Consultar, insertar, modificar y borrar filas de expedientes.",
            "Consultar la tabla solo mientras dure su sesión actual.",
            "Crear vistas sobre cualquier tabla de la base de datos.",
        ],
        "A",
        "**GRANT** y **REVOKE** forman el **DCL** (lenguaje de control de datos). `GRANT SELECT "
        "ON expedientes TO ana` le da el privilegio de **consulta** sobre esa tabla y **WITH GRANT "
        "OPTION** le permite además **concederlo a otros**. Si después se le revoca con "
        "`REVOKE … CASCADE`, se retiran también los privilegios que ella concedió.",
        [
            "Correcta: SELECT más la facultad de concederlo a terceros.",
            "Solo se concede SELECT; INSERT, UPDATE y DELETE habría que concederlos aparte.",
            "Los privilegios concedidos persisten hasta que se revocan, no terminan con la sesión.",
            "Crear vistas exige otro privilegio (CREATE VIEW) y no afecta a todas las tablas.",
        ],
        refs=["ISO/IEC 9075 (SQL): GRANT y REVOKE"],
        tags=["sql", "dcl", "privilegios"],
        freq="alta",
    ),
    q(
        "III.3",
        "Para obtener los expedientes cuya fecha de resolución no está informada (es NULL), la condición correcta es:",
        [
            "WHERE fecha_resolucion = NULL",
            "WHERE fecha_resolucion IS NULL",
            "WHERE fecha_resolucion = ''",
            "WHERE fecha_resolucion == 0",
        ],
        "B",
        "En SQL, **NULL** significa «valor desconocido» y cualquier comparación con él (`=`, "
        "`<>`, `<`…) da **UNKNOWN**, que el WHERE trata como falso: `= NULL` no devuelve ninguna "
        "fila. Para comprobar nulos se usan los predicados **IS NULL** e **IS NOT NULL** (lógica "
        "de tres valores). La cadena vacía y el 0 son valores, no nulos.",
        [
            "Comparar con = NULL da UNKNOWN y no devuelve filas.",
            "Correcta: IS NULL es el predicado para valores nulos.",
            "La cadena vacía es un valor distinto de NULL (salvo en Oracle, que los equipara en VARCHAR2), y no es una fecha.",
            "El operador == no existe en SQL estándar y 0 no es NULL.",
        ],
        refs=["ISO/IEC 9075 (SQL): null predicate"],
        tags=["sql", "null"],
        freq="alta",
    ),
    q(
        "III.3",
        "Un disparador (trigger) definido con `AFTER UPDATE ON solicitudes FOR EACH ROW`:",
        [
            "Se ejecuta una sola vez por cada sentencia UPDATE, afecte a las filas que afecte.",
            "Se ejecuta antes de la modificación y puede cancelarla.",
            "Se ejecuta una vez por cada fila modificada, después de modificarla, y puede acceder a sus valores antiguos y nuevos.",
            "Solo se ejecuta cuando un programa lo invoca explícitamente con CALL.",
        ],
        "C",
        "Un **disparador** se ejecuta **automáticamente** ante un evento (INSERT, UPDATE, "
        "DELETE). **BEFORE/AFTER** indica si actúa antes o después del cambio, y **FOR EACH ROW** "
        "que se dispara **por cada fila afectada** (con acceso a los valores **antiguos y nuevos**, "
        "OLD y NEW), frente a **FOR EACH STATEMENT**, que se ejecuta una vez por sentencia. Lo que "
        "se invoca con **CALL** es un **procedimiento almacenado**.",
        [
            "Es el comportamiento de un disparador FOR EACH STATEMENT.",
            "Un disparador AFTER actúa después del cambio; validar y cancelar antes es lo típico de BEFORE.",
            "Correcta: se dispara después, una vez por fila, con valores antiguos y nuevos.",
            "Con CALL se invocan los procedimientos almacenados; los disparadores son automáticos.",
        ],
        refs=["ISO/IEC 9075 (SQL): trigger definition"],
        tags=["sql", "disparadores"],
        freq="alta",
    ),
    q(
        "III.3",
        "La diferencia entre UNION y UNION ALL en SQL es que:",
        [
            "UNION ALL permite combinar consultas con distinto número de columnas.",
            "UNION combina columnas y UNION ALL combina filas.",
            "UNION ALL elimina las filas duplicadas y UNION las conserva.",
            "UNION elimina las filas duplicadas del resultado y UNION ALL las conserva todas, por lo que suele ser más rápida.",
        ],
        "D",
        "Las dos **unen las filas** de dos consultas compatibles (mismo número de columnas y tipos "
        "compatibles). **UNION** elimina los **duplicados** (como un DISTINCT, lo que obliga a "
        "ordenar o a usar un hash) y **UNION ALL** los **conserva**, por lo que es más barata. "
        "INTERSECT y EXCEPT son los otros operadores de conjuntos.",
        [
            "Las dos exigen el mismo número de columnas con tipos compatibles.",
            "Ambas combinan filas; combinar columnas es lo que hace un JOIN.",
            "Es al revés: UNION elimina duplicados y UNION ALL los conserva.",
            "Correcta: UNION quita duplicados; UNION ALL no.",
        ],
        refs=["ISO/IEC 9075 (SQL): query expression (UNION)"],
        tags=["sql", "union"],
        freq="alta",
    ),
    # --- III.4 Orientación a objetos, patrones y UML --------------------------------------------
    q(
        "III.4",
        "En programación orientada a objetos, la sobrecarga (overloading) de métodos consiste en:",
        [
            "Definir en una misma clase varios métodos con el mismo nombre y distinta lista de parámetros.",
            "Redefinir en una subclase un método heredado con la misma firma.",
            "Ocultar los atributos de una clase y acceder a ellos solo mediante métodos.",
            "Heredar de varias clases a la vez.",
        ],
        "A",
        "La **sobrecarga** permite varios métodos con el **mismo nombre** y **distinto número o "
        "tipo de parámetros**; el compilador elige cuál llamar (**polimorfismo estático**). La "
        "**sobrescritura** (*overriding*) redefine en la subclase un método heredado con la "
        "**misma firma**, y se resuelve en ejecución (**ligadura dinámica**). Ocultar atributos es "
        "**encapsulación**.",
        [
            "Correcta: mismo nombre y distintos parámetros.",
            "Es la sobrescritura (override), base del polimorfismo dinámico.",
            "Es la encapsulación (ocultación de información).",
            "Es la herencia múltiple, que Java no permite entre clases.",
        ],
        refs=["Programación orientada a objetos: sobrecarga y sobrescritura"],
        tags=["poo", "sobrecarga"],
        freq="alta",
    ),
    q(
        "III.4",
        "¿Qué patrón de diseño de creación del catálogo GoF garantiza que una clase tenga una única instancia y proporciona un punto de acceso global a ella?",
        ["Factory Method.", "Singleton.", "Observer.", "Adapter."],
        "B",
        "El **Singleton** (patrón **creacional**) hace **privado el constructor** y ofrece un "
        "método estático (p. ej., `getInstance()`) que devuelve **siempre la misma instancia**. Se "
        "usa para recursos únicos (configuración, registro), con cuidado en entornos concurrentes "
        "y porque dificulta las pruebas. **Factory Method** también es creacional, pero delega en "
        "subclases qué clase instanciar.",
        [
            "Factory Method deja que las subclases decidan qué objeto crear; no limita las instancias.",
            "Correcta: una única instancia con acceso global.",
            "Observer es de comportamiento: notifica cambios a los suscriptores.",
            "Adapter es estructural: adapta una interfaz a otra.",
        ],
        refs=["Gamma, Helm, Johnson y Vlissides (1994): Design Patterns"],
        tags=["patrones", "singleton"],
        freq="alta",
    ),
    q(
        "III.4",
        "Un objeto «expediente» debe avisar automáticamente a varios objetos interesados (notificador, auditoría, estadísticas) cada vez que cambia su estado, sin conocer sus clases concretas. ¿Qué patrón GoF es el adecuado?",
        ["Decorator.", "Facade.", "Observer.", "Builder."],
        "C",
        "El **Observer** (de **comportamiento**) define una relación **uno a muchos**: el "
        "**sujeto** mantiene una lista de **observadores** que implementan una interfaz común y "
        "los **notifica** cuando cambia, sin depender de sus clases concretas (bajo acoplamiento). "
        "Es la base de los sistemas de eventos y de publicación/suscripción.",
        [
            "Decorator añade responsabilidades a un objeto envolviéndolo, sin notificar a nadie.",
            "Facade ofrece una interfaz simplificada a un subsistema.",
            "Correcta: sujeto que notifica a sus observadores.",
            "Builder separa la construcción de un objeto complejo de su representación.",
        ],
        refs=["Gamma, Helm, Johnson y Vlissides (1994): Design Patterns"],
        tags=["patrones", "observer"],
        freq="alta",
    ),
    q(
        "III.4",
        "En un diagrama de clases UML, la composición entre un todo y sus partes:",
        [
            "Se dibuja con un rombo vacío y las partes pueden existir sin el todo.",
            "Se dibuja con una flecha de punta triangular hueca hacia la superclase.",
            "Se dibuja con una línea discontinua acabada en flecha abierta.",
            "Se dibuja con un rombo relleno junto al todo y las partes no existen sin él: si se destruye el todo, se destruyen sus partes.",
        ],
        "D",
        "La **composición** es una agregación **fuerte**: **rombo relleno** en el extremo del "
        "**todo**, cada parte pertenece a un solo todo y su ciclo de vida depende de él (FACTURA y "
        "sus LÍNEAS). La **agregación** usa **rombo vacío** y las partes pueden existir por "
        "separado (EQUIPO y JUGADORES). La **generalización** es la flecha de punta triangular "
        "hueca y la **dependencia**, la línea discontinua con flecha abierta.",
        [
            "Es la agregación (débil), en la que las partes pueden existir sin el todo.",
            "Es la generalización o herencia.",
            "Es la relación de dependencia (uso).",
            "Correcta: rombo relleno y ciclo de vida ligado al todo.",
        ],
        refs=["OMG UML 2.5.1: asociaciones, agregación y composición"],
        tags=["uml", "composicion"],
        freq="alta",
    ),
    # --- III.5 Jakarta EE y .NET ------------------------------------------------------------------
    q(
        "III.5",
        "En el ciclo de vida de un servlet de Jakarta EE, el contenedor web llama:",
        [
            "A init() una vez al cargarlo, a service() en cada petición (que delega en doGet(), doPost()…) y a destroy() una vez antes de retirarlo.",
            "A main() en cada petición HTTP.",
            "A init() en cada petición y a destroy() al terminar cada respuesta.",
            "A doGet() una sola vez y guarda la respuesta en caché para siempre.",
        ],
        "A",
        "El **contenedor** (Tomcat, Jetty…) crea normalmente **una instancia** del servlet, llama "
        "a **init()** **una vez**, atiende cada petición en un **hilo** llamando a **service()** "
        "(que en `HttpServlet` delega en `doGet()`, `doPost()`, `doPut()`…) y, al retirarlo, llama "
        "a **destroy()** **una vez**. Como una instancia sirve muchas peticiones a la vez, sus "
        "atributos deben ser seguros frente a la concurrencia.",
        [
            "Correcta: init() una vez, service() por petición y destroy() una vez.",
            "Un servlet no tiene método main(): lo gestiona el contenedor.",
            "init() y destroy() se llaman una sola vez en toda la vida del servlet.",
            "doGet() se ejecuta en cada petición GET; no hay caché permanente de respuestas.",
        ],
        refs=["Jakarta Servlet Specification: ciclo de vida del servlet"],
        tags=["jakarta-ee", "servlets"],
        freq="alta",
    ),
    q(
        "III.5",
        "En Jakarta Persistence (JPA), el objeto que gestiona el contexto de persistencia y ofrece operaciones como persist(), find(), merge() y remove() sobre las entidades es:",
        ["El DataSource.", "El EntityManager.", "El ServletContext.", "El bean de sesión sin estado."],
        "B",
        "En **JPA**, el **EntityManager** gestiona el **contexto de persistencia** (las entidades "
        "**gestionadas**) y sus operaciones: **persist()** (insertar), **find()** (buscar por "
        "clave), **merge()** (actualizar una entidad separada), **remove()** (borrar) y la "
        "creación de consultas JPQL. Lo crea un **EntityManagerFactory** o lo **inyecta** el "
        "contenedor con `@PersistenceContext`. Las clases persistentes se marcan con `@Entity`.",
        [
            "El DataSource proporciona conexiones JDBC (a menudo en un pool), no gestiona entidades.",
            "Correcta: el EntityManager es la interfaz central de JPA.",
            "El ServletContext representa la aplicación web en el contenedor de servlets.",
            "Un EJB de sesión puede usar un EntityManager, pero no es el gestor de persistencia.",
        ],
        refs=["Jakarta Persistence Specification: EntityManager"],
        tags=["jakarta-ee", "jpa", "persistencia"],
        freq="alta",
    ),
    q(
        "III.5",
        "Uno de los cambios de Jakarta EE 9 respecto de Java EE 8 que obliga a modificar el código al migrar las aplicaciones es:",
        [
            "La eliminación de los servlets.",
            "La sustitución del lenguaje Java por Kotlin.",
            "El cambio del espacio de nombres de los paquetes de javax.* a jakarta.*.",
            "La desaparición de la especificación de persistencia JPA.",
        ],
        "C",
        "Al pasar Java EE de Oracle a la **Fundación Eclipse** con el nombre **Jakarta EE**, la "
        "versión **9** (2020) cambió el espacio de nombres de las API de **javax.*** a "
        "**jakarta.*** (p. ej., `javax.servlet` → `jakarta.servlet`, `javax.persistence` → "
        "`jakarta.persistence`), sin añadir funcionalidad. Por eso migrar exige cambiar las "
        "importaciones y usar servidores compatibles. Servlets y JPA siguen formando parte de la "
        "plataforma.",
        [
            "Los servlets siguen en Jakarta EE (Jakarta Servlet).",
            "Jakarta EE sigue siendo una plataforma Java.",
            "Correcta: el cambio de javax.* a jakarta.* en Jakarta EE 9.",
            "JPA continúa como Jakarta Persistence.",
        ],
        refs=["Eclipse Foundation: Jakarta EE 9 (cambio de espacio de nombres)"],
        tags=["jakarta-ee", "versiones"],
        freq="alta",
        caducable=True,
    ),
    q(
        "III.5",
        "En la plataforma .NET, el código fuente en C# se compila normalmente a:",
        [
            "Código máquina nativo, siempre en tiempo de compilación.",
            "Bytecode de la máquina virtual Java.",
            "JavaScript, que interpreta el navegador.",
            "Un lenguaje intermedio (CIL o MSIL) que el CLR convierte en código nativo, por lo general con compilación JIT al ejecutarlo.",
        ],
        "D",
        "Los compiladores de .NET (C#, VB.NET, F#) generan **CIL** (*Common Intermediate "
        "Language*, antes **MSIL**) en **ensamblados** (.dll, .exe) con metadatos. El **CLR** "
        "(*Common Language Runtime*) lo ejecuta compilándolo a nativo con el **JIT** y aporta "
        "recolección de basura, seguridad de tipos y gestión de excepciones. Existe también "
        "compilación anticipada (**Native AOT**), pero no es el modo general.",
        [
            "La compilación anticipada a nativo es una opción (Native AOT), no lo que ocurre siempre.",
            "El bytecode Java lo ejecuta la JVM; .NET usa CIL.",
            "C# no se compila a JavaScript (Blazor WebAssembly ejecuta .NET en WebAssembly).",
            "Correcta: CIL y compilación JIT por el CLR.",
        ],
        refs=["ECMA-335: Common Language Infrastructure (CLI)"],
        tags=["dotnet", "clr"],
        freq="alta",
    ),
    q(
        "III.5",
        "En .NET, Entity Framework Core es:",
        [
            "Un mapeador objeto-relacional (ORM) que permite trabajar con la base de datos mediante clases .NET y consultas LINQ.",
            "El motor de plantillas de las páginas Razor.",
            "El servidor web multiplataforma integrado en ASP.NET Core.",
            "El gestor de paquetes de la plataforma.",
        ],
        "A",
        "**Entity Framework Core** es el **ORM** de .NET: mapea clases (**entidades**) a tablas, "
        "gestiona los cambios con un **DbContext** (equivalente al EntityManager de JPA), traduce "
        "las consultas **LINQ** a SQL y permite crear y evolucionar el esquema con **migraciones**. "
        "**Razor** es la sintaxis de plantillas de ASP.NET, **Kestrel** el servidor web y "
        "**NuGet** el gestor de paquetes.",
        [
            "Correcta: EF Core es el ORM de .NET (DbContext, LINQ, migraciones).",
            "Las plantillas son Razor (.cshtml).",
            "El servidor web integrado en ASP.NET Core es Kestrel.",
            "El gestor de paquetes de .NET es NuGet.",
        ],
        refs=["Microsoft Learn: Entity Framework Core"],
        tags=["dotnet", "orm", "persistencia"],
        freq="alta",
    ),
    # --- III.6 Arquitecturas y servicios web -------------------------------------------------
    q(
        "III.6",
        "Una de las restricciones del estilo arquitectónico REST de Roy Fielding es que la comunicación sea sin estado (stateless), lo que significa que:",
        [
            "El servidor no puede guardar datos en una base de datos.",
            "Cada petición del cliente debe incluir toda la información necesaria para entenderla, sin depender de un contexto de sesión guardado en el servidor.",
            "Las respuestas no pueden almacenarse en caché.",
            "Solo se puede usar el método GET.",
        ],
        "B",
        "Las restricciones de **REST** (tesis de Fielding, 2000) son: **cliente-servidor**, **sin "
        "estado**, **caché**, **interfaz uniforme** (recursos identificados por URI, "
        "representaciones, mensajes autodescriptivos, HATEOAS), **sistema en capas** y, opcional, "
        "**código bajo demanda**. «Sin estado» se refiere al **estado de la sesión**: cada "
        "petición se entiende por sí sola (por eso se envía el token en cada una), lo que facilita "
        "escalar. El servidor sí guarda el estado de los **recursos**.",
        [
            "El estado de los recursos se guarda en el servidor; lo que no se guarda es la sesión del cliente.",
            "Correcta: cada petición es autocontenida.",
            "La caché es otra restricción de REST: las respuestas deben indicar si se pueden cachear.",
            "REST usa los métodos de HTTP (GET, POST, PUT, DELETE…) según la operación.",
        ],
        refs=["Fielding (2000): Architectural Styles and the Design of Network-based Software Architectures"],
        tags=["rest", "servicios-web"],
        freq="alta",
    ),
    q(
        "III.6",
        "En los servicios web SOAP, el documento WSDL sirve para:",
        [
            "Transportar los mensajes entre el cliente y el servidor.",
            "Cifrar los mensajes SOAP de extremo a extremo.",
            "Describir en XML la interfaz del servicio: operaciones, mensajes, tipos de datos, enlaces (bindings) y dirección del punto de acceso.",
            "Publicar el servicio en un registro de servicios para que otros lo descubran.",
        ],
        "C",
        "**WSDL** (*Web Services Description Language*, W3C) es el **contrato** del servicio en "
        "**XML**: tipos (XSD), mensajes, operaciones (portType/interface), **binding** (protocolo y "
        "formato, p. ej. SOAP sobre HTTP) y **service/port** con la URL. A partir de él se generan "
        "los clientes. Los mensajes viajan en sobres **SOAP**; su seguridad la da **WS-Security** "
        "o TLS; y el registro de servicios era **UDDI**.",
        [
            "El mensaje es el sobre SOAP, transportado normalmente por HTTP.",
            "El cifrado del mensaje lo da WS-Security (o TLS en el transporte).",
            "Correcta: WSDL describe la interfaz y la ubicación del servicio.",
            "El registro y descubrimiento de servicios era UDDI.",
        ],
        refs=["W3C: WSDL 1.1 y WSDL 2.0"],
        tags=["soap", "wsdl", "servicios-web"],
        freq="alta",
    ),
    q(
        "III.6",
        "En una arquitectura de tres capas, la capa que contiene las reglas de negocio y coordina el acceso a los datos, situada entre la interfaz de usuario y la base de datos, es la capa de:",
        ["Presentación.", "Datos.", "Transporte.", "Lógica de negocio (aplicación)."],
        "D",
        "La arquitectura de **tres capas** separa la **presentación** (interfaz: navegador, "
        "aplicación móvil), la **lógica de negocio** o de aplicación (reglas, validaciones, "
        "servicios) y la **capa de datos** (SGBD). Cada capa solo se comunica con la contigua, lo "
        "que permite escalarlas, sustituirlas y protegerlas por separado.",
        [
            "La presentación es la interfaz con el usuario.",
            "La capa de datos es el almacenamiento (SGBD), no la que aplica las reglas de negocio.",
            "«Transporte» es una capa del modelo OSI, no de la arquitectura de aplicaciones.",
            "Correcta: la capa intermedia de lógica de negocio.",
        ],
        refs=["Arquitecturas cliente/servidor y multicapa"],
        tags=["arquitectura", "tres-capas"],
        freq="media",
    ),
    # --- III.7 Web, HTML, CSS, JavaScript y XML ----------------------------------------------
    q(
        "III.7",
        "¿Qué elemento de HTML5 representa un contenido independiente y autocontenido, que tendría sentido por sí solo fuera de la página, como una noticia o una entrada de blog?",
        ["`<article>`", "`<div>`", "`<span>`", "`<aside>`"],
        "A",
        "HTML5 añadió **elementos semánticos**: `<article>` (contenido **autocontenido** y "
        "redistribuible), `<section>` (agrupación temática), `<nav>` (navegación), `<aside>` "
        "(contenido **tangencial**, como una barra lateral), `<header>`, `<footer>` y `<main>`. "
        "`<div>` (bloque) y `<span>` (en línea) son **genéricos**, sin significado. Usar la "
        "semántica correcta mejora la **accesibilidad** y el posicionamiento.",
        [
            "Correcta: `<article>` es el contenido autocontenido.",
            "`<div>` es un contenedor de bloque genérico, sin significado semántico.",
            "`<span>` es un contenedor en línea genérico.",
            "`<aside>` es contenido relacionado de forma tangencial, como una barra lateral.",
        ],
        refs=["WHATWG HTML Living Standard: elementos de sección"],
        tags=["html5", "semantica"],
        freq="alta",
    ),
    q(
        "III.7",
        "Si a un mismo párrafo le afectan las reglas CSS `p { color: black; }`, `.aviso { color: blue; }` y `#principal { color: red; }`, sin !important ni estilos en línea, el texto se mostrará en:",
        [
            "Negro, porque el selector de tipo se aplica primero.",
            "Rojo, porque el selector de identificador tiene más especificidad que el de clase y el de tipo.",
            "Azul, porque las clases siempre prevalecen.",
            "El color de la última regla escrita, sea cual sea su selector.",
        ],
        "B",
        "La **cascada** CSS resuelve los conflictos por **importancia** (!important), "
        "**especificidad** y, a igualdad, **orden** de aparición. La especificidad se cuenta como "
        "(identificadores, clases/atributos/pseudoclases, tipos/pseudoelementos): `#principal` = "
        "(1,0,0), `.aviso` = (0,1,0) y `p` = (0,0,1). Gana el **identificador**: rojo. Los estilos "
        "en línea superan a cualquier selector.",
        [
            "El selector de tipo es el de menor especificidad.",
            "Correcta: el identificador (1,0,0) gana a la clase y al tipo.",
            "La clase gana al tipo, pero pierde frente al identificador.",
            "El orden solo decide entre reglas de igual especificidad e importancia.",
        ],
        refs=["W3C CSS Cascading and Inheritance; Selectors Level 4: especificidad"],
        tags=["css", "especificidad"],
        freq="alta",
    ),
    q(
        "III.7",
        "En JavaScript, ¿cuál es el resultado de evaluar `0 == '0'` y `0 === '0'`, respectivamente?",
        ["false y false.", "false y true.", "true y false.", "true y true."],
        "C",
        "El operador **==** (igualdad **abstracta**) convierte los tipos antes de comparar: la "
        "cadena '0' pasa a número 0 y `0 == '0'` es **true**. El operador **===** (igualdad "
        "**estricta**) no convierte: número y cadena son tipos distintos, así que `0 === '0'` es "
        "**false**. Por eso se recomienda usar === y !==.",
        [
            "== sí convierte tipos y da true.",
            "Está al revés: == da true y === da false.",
            "Correcta: == convierte tipos; === no.",
            "=== compara también el tipo y da false.",
        ],
        refs=["ECMAScript Language Specification: IsLooselyEqual e IsStrictlyEqual"],
        tags=["javascript", "operadores"],
        freq="alta",
    ),
    q(
        "III.7",
        "Un documento XML válido es aquel que:",
        [
            "Se abre sin errores en cualquier navegador.",
            "Usa solo etiquetas definidas por el W3C.",
            "Tiene un único elemento raíz, aunque las etiquetas no estén bien anidadas.",
            "Además de estar bien formado, cumple las reglas de una DTD o de un esquema XSD asociado.",
        ],
        "D",
        "Un documento XML está **bien formado** si cumple la sintaxis de XML: un **único elemento "
        "raíz**, etiquetas **bien anidadas y cerradas**, atributos entre comillas, distinción de "
        "mayúsculas… Es **válido** si, además, se ajusta a una **gramática**: una **DTD** o un "
        "**esquema XSD** (o Relax NG). Todo documento válido está bien formado, pero no al revés.",
        [
            "Que un navegador lo muestre no prueba que se ajuste a una gramática.",
            "En XML las etiquetas las define cada aplicación, no el W3C.",
            "Sin un anidamiento correcto ni siquiera está bien formado.",
            "Correcta: bien formado y conforme a una DTD o XSD.",
        ],
        refs=["W3C: Extensible Markup Language (XML) 1.0"],
        tags=["xml", "dtd", "xsd"],
        freq="alta",
    ),
    q(
        "III.7",
        "La recomendación del W3C que permite transformar un documento XML en otro documento (HTML, texto u otro XML) mediante plantillas es:",
        ["XSLT.", "XPath.", "DTD.", "DOM."],
        "A",
        "**XSLT** (*XSL Transformations*) define **hojas de estilo** con **plantillas** "
        "(`xsl:template`) que se aplican a los nodos del documento de entrada para generar otro "
        "documento. Para seleccionar los nodos usa **XPath**, un lenguaje de **expresiones** de "
        "ruta. La **DTD** define la estructura válida y el **DOM** es la API para manipular el "
        "documento como árbol de objetos.",
        [
            "Correcta: XSLT transforma documentos XML mediante plantillas.",
            "XPath selecciona nodos con expresiones de ruta; lo usa XSLT, pero no transforma por sí solo.",
            "La DTD define la gramática de un tipo de documento.",
            "El DOM es una API para leer y modificar el documento como un árbol de objetos.",
        ],
        refs=["W3C: XSL Transformations (XSLT) 3.0"],
        tags=["xml", "xslt"],
        freq="alta",
    ),
    # --- III.8 Accesibilidad y seguridad en el desarrollo ------------------------------------
    q(
        "III.8",
        "Las Pautas de Accesibilidad para el Contenido Web (WCAG) 2.x se organizan en cuatro principios, según los cuales el contenido debe ser:",
        [
            "Visible, legible, navegable y compatible.",
            "Perceptible, operable, comprensible y robusto.",
            "Accesible, usable, seguro y rápido.",
            "Simple, coherente, flexible y estándar.",
        ],
        "B",
        "Las **WCAG 2.x** del W3C se estructuran en **cuatro principios** (**POUR**): "
        "**perceptible**, **operable**, **comprensible** y **robusto**; de ellos cuelgan las "
        "**pautas** y de estas los **criterios de conformidad**, con niveles **A**, **AA** y "
        "**AAA**. El sector público español debe cumplir la norma **UNE-EN 301549**, que remite a "
        "las WCAG con nivel **AA** (RD 1112/2018).",
        [
            "No son los nombres de los principios de las WCAG.",
            "Correcta: perceptible, operable, comprensible y robusto (POUR).",
            "La seguridad y la rapidez no son principios de las WCAG.",
            "Tampoco son los principios de las WCAG.",
        ],
        refs=["W3C: WCAG 2.2", "Real Decreto 1112/2018"],
        tags=["accesibilidad", "wcag"],
        freq="alta",
    ),
    q(
        "III.8",
        "Una persona ciega presenta una queja porque un formulario de la sede electrónica de un ministerio no funciona con su lector de pantalla. Según el artículo 12 del RD 1112/2018, ¿en qué plazo debe responderle la entidad?",
        ["Diez días hábiles.", "Un mes.", "Veinte días hábiles.", "Tres meses."],
        "C",
        "El **art. 12.3 del RD 1112/2018** obliga a responder a las **solicitudes de información "
        "accesible y quejas** en **veinte días hábiles**. El plazo se puede **suspender** si hay "
        "que pedir aclaraciones al interesado, que tiene **diez días hábiles** para darlas (12.4); "
        "si no se responde, se entiende no aceptada la solicitud o no considerada la queja (12.6), "
        "y cabe **reclamación** (art. 13).",
        [
            "Diez días hábiles es el plazo que tiene el interesado para aclarar su solicitud (art. 12.4).",
            "Un mes es, por ejemplo, el plazo de la Ley 19/2013 para resolver el acceso a la información.",
            "Correcta: art. 12.3 del RD 1112/2018.",
            "Tres meses es el plazo máximo supletorio de resolución de la Ley 39/2015, no el de este real decreto.",
        ],
        refs=[
            "Real Decreto 1112/2018, sobre accesibilidad de sitios web y aplicaciones móviles del sector público, arts. 12 y 13"
        ],
        tags=["accesibilidad", "rd-1112-2018", "plazos"],
        freq="alta",
        caducable=True,
    ),
    q(
        "III.8",
        "Un atacante escribe en el campo de comentarios de una web un script malicioso que la web guarda y muestra después a otros usuarios, en cuyos navegadores se ejecuta. Se trata de un ataque de:",
        [
            "Inyección SQL.",
            "Denegación de servicio.",
            "Falsificación de peticiones en sitios cruzados (CSRF).",
            "Secuencia de comandos en sitios cruzados (XSS) almacenado.",
        ],
        "D",
        "En el **XSS almacenado** (persistente), el código malicioso queda **guardado** en el "
        "servidor y se ejecuta en el navegador de **cada usuario** que ve la página, con lo que "
        "puede robar sesiones o suplantar acciones. Se previene **validando las entradas**, "
        "**codificando las salidas** según el contexto (HTML, atributos, JavaScript) y con una "
        "**política de seguridad de contenidos (CSP)**. OWASP lo incluye en la categoría de "
        "**inyección**.",
        [
            "La inyección SQL ataca la base de datos del servidor, no el navegador de otros usuarios.",
            "Una denegación de servicio busca dejar el servicio sin disponibilidad.",
            "El CSRF hace que el navegador de la víctima envíe una petición no deseada a un sitio donde está autenticada; no inyecta scripts en la página.",
            "Correcta: el script queda almacenado y se ejecuta en el navegador de otros usuarios.",
        ],
        refs=["OWASP: Cross Site Scripting (XSS)"],
        tags=["seguridad", "xss", "owasp"],
        freq="media",
    ),
    # --- III.9 Repositorios, metodologías e integración continua -----------------------------
    q(
        "III.9",
        "En Git, ¿qué orden deshace los cambios de un commit ya publicado creando un commit nuevo que los invierte, sin reescribir el historial compartido?",
        ["git revert", "git reset --hard", "git stash", "git rebase -i"],
        "A",
        "**git revert <commit>** crea un **commit nuevo** con los cambios inversos, por lo que es "
        "seguro en ramas **compartidas**. **git reset --hard** mueve la rama a otro commit y "
        "descarta los cambios (reescribe el historial: peligroso si ya se publicó). **git stash** "
        "guarda temporalmente cambios sin confirmar y **git rebase -i** reescribe commits "
        "(reordenar, unir, editar).",
        [
            "Correcta: revert invierte un commit con otro commit nuevo.",
            "reset --hard reescribe la historia de la rama y pierde cambios.",
            "stash aparta cambios no confirmados; no deshace commits.",
            "rebase -i reescribe commits, lo contrario de lo que se pide.",
        ],
        refs=["Git: git-revert(1), git-reset(1)"],
        tags=["git", "control-de-versiones"],
        freq="alta",
    ),
    q(
        "III.9",
        "En el modelo de ciclo de vida en V:",
        [
            "El software se entrega en incrementos funcionales cada dos semanas.",
            "Cada fase de desarrollo tiene su fase de pruebas correspondiente: los requisitos, las pruebas de aceptación; el diseño, las de sistema e integración; y la codificación, las unitarias.",
            "Se analizan los riesgos en cada vuelta de una espiral.",
            "No hay fase de pruebas, porque todas se automatizan.",
        ],
        "B",
        "El **modelo en V** es una variante **clásica** de la **cascada** que hace explícita la "
        "**verificación y validación**: en la rama descendente están los requisitos, el diseño y "
        "la codificación; en la ascendente, las **pruebas unitarias**, de **integración**, de "
        "**sistema** y de **aceptación**, cada una frente a la fase de la que sale su "
        "especificación. Como la cascada, es secuencial y poco flexible ante cambios.",
        [
            "Las entregas incrementales cortas son propias de las metodologías ágiles (Scrum, XP).",
            "Correcta: cada fase de desarrollo se empareja con un nivel de pruebas.",
            "El análisis de riesgos por vueltas es el modelo en espiral de Boehm.",
            "El modelo en V se centra precisamente en las pruebas.",
        ],
        refs=["Modelos de ciclo de vida: cascada, V, espiral e incremental"],
        tags=["metodologias", "modelo-en-v", "metodologias-clasicas"],
        freq="alta",
        novedad=True,
    ),
    q(
        "III.9",
        "¿Qué metodología ágil incluye entre sus prácticas la programación en parejas, el desarrollo guiado por pruebas, la integración continua y las entregas pequeñas y frecuentes?",
        ["Métrica versión 3.", "PRINCE2.", "Programación extrema (XP).", "El modelo en cascada."],
        "C",
        "La **programación extrema (XP)**, de Kent Beck, es una metodología **ágil** centrada en "
        "prácticas de ingeniería: **programación en parejas**, **TDD** (pruebas antes del código), "
        "**integración continua**, **refactorización**, **diseño simple**, **entregas pequeñas**, "
        "propiedad colectiva del código y cliente en el equipo. **Métrica v3** es la metodología "
        "clásica de la Administración española y **PRINCE2**, un método de gestión de proyectos.",
        [
            "Métrica v3 es una metodología clásica (estructurada y OO) de la Administración española.",
            "PRINCE2 es un método de gestión de proyectos basado en procesos, no una metodología de programación ágil.",
            "Correcta: son las prácticas características de XP.",
            "La cascada es un modelo secuencial clásico, no ágil.",
        ],
        refs=["Beck (1999): Extreme Programming Explained"],
        tags=["metodologias", "agil", "xp"],
        freq="alta",
        novedad=True,
    ),
    q(
        "III.9",
        "¿Cuál de las siguientes herramientas NO es un servidor o servicio de integración y entrega continuas (CI/CD)?",
        ["Jenkins.", "GitLab CI/CD.", "GitHub Actions.", "Apache Kafka."],
        "D",
        "**Jenkins** (servidor de automatización de código abierto con canalizaciones en un "
        "**Jenkinsfile**), **GitLab CI/CD** (definido en **.gitlab-ci.yml**) y **GitHub Actions** "
        "(flujos YAML en **.github/workflows**) son herramientas de **CI/CD**: construyen, prueban "
        "y despliegan automáticamente cada cambio. **Apache Kafka** es una plataforma distribuida "
        "de **transmisión de eventos** (publicación/suscripción), que se usa para integrar "
        "microservicios o canalizaciones de datos, no para CI/CD.",
        [
            "Jenkins es un servidor de automatización muy usado para CI/CD.",
            "GitLab CI/CD es el servicio de integración y entrega continuas de GitLab.",
            "GitHub Actions es el servicio de automatización y CI/CD de GitHub.",
            "Correcta (es la que no lo es): Kafka es una plataforma de transmisión de eventos.",
        ],
        refs=["Documentación de Jenkins, GitLab CI/CD, GitHub Actions y Apache Kafka"],
        tags=["ci-cd", "integracion-continua", "herramientas", "pregunta-negativa"],
        freq="alta",
        novedad=True,
    ),
]
