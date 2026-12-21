# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Bloque I · Organización del Estado y Administración electrónica (22 preguntas).

Datos normativos comprobados en los textos consolidados del BOE y en las publicaciones del DOUE
en boe.es a 21/12/2026.
"""

from banco.comun import q

QUESTIONS = [
    # --- I.1 Constitución -------------------------------------------------------------------
    q(
        "I.1",
        "Una reforma de la Constitución que afecte al Título II, «De la Corona», debe seguir el procedimiento agravado del artículo 168 CE, que exige:",
        [
            "Mayoría de tres quintos de cada Cámara y referéndum solo si lo solicita una décima parte de los miembros de cualquiera de ellas.",
            "Aprobación del principio por mayoría de dos tercios de cada Cámara, disolución inmediata de las Cortes, ratificación y aprobación del nuevo texto por dos tercios de las nuevas Cámaras y referéndum obligatorio.",
            "Mayoría absoluta del Congreso y del Senado y sanción del Rey en el plazo de quince días.",
            "Iniciativa exclusiva del Gobierno y aprobación por dos tercios del Congreso, sin intervención del Senado.",
        ],
        "B",
        "El **art. 168 CE** (revisión total o parcial que afecte al **Título preliminar**, a la "
        "**Sección 1.ª del Capítulo II del Título I** o al **Título II**) exige: aprobación del "
        "principio por **dos tercios de cada Cámara** y **disolución inmediata** de las Cortes; las "
        "Cámaras elegidas **ratifican** la decisión y aprueban el nuevo texto por **dos tercios**; y "
        "**referéndum obligatorio**. El procedimiento ordinario del **art. 167** pide tres quintos "
        "de cada Cámara y referéndum solo si lo pide una décima parte de los miembros de una Cámara "
        "en los quince días siguientes.",
        [
            "Es el procedimiento ordinario del art. 167 CE, que no sirve para reformar el Título II.",
            "Correcta: son los requisitos del art. 168 CE para la reforma agravada.",
            "La mayoría absoluta (propia de las leyes orgánicas) y la sanción en quince días (art. 91 CE) no son el procedimiento de reforma constitucional.",
            "La iniciativa de reforma no es exclusiva del Gobierno (art. 166 CE) y el Senado siempre interviene.",
        ],
        refs=["Constitución Española, arts. 167 y 168"],
        tags=["constitucion", "reforma-constitucional"],
        freq="media",
    ),
    q(
        "I.1",
        "Según el artículo 53.2 CE, además de los derechos del artículo 14 y de la Sección 1.ª del Capítulo II del Título I, el recurso de amparo ante el Tribunal Constitucional protege:",
        [
            "El derecho a la propiedad privada y a la herencia (artículo 33).",
            "El derecho al trabajo y a la libre elección de profesión u oficio (artículo 35).",
            "El derecho a la protección de la salud (artículo 43).",
            "La objeción de conciencia reconocida en el artículo 30.",
        ],
        "D",
        "El **art. 53.2 CE** permite recabar la tutela de los derechos del **art. 14** y de la "
        "**Sección 1.ª del Capítulo II** (arts. 15-29) ante los tribunales ordinarios por un "
        "procedimiento preferente y sumario y, en su caso, mediante el **recurso de amparo**, que "
        "«será aplicable a la **objeción de conciencia** reconocida en el artículo 30». Los derechos "
        "de la Sección 2.ª tienen la garantía del art. 53.1 y los principios rectores del Capítulo "
        "III, la del art. 53.3.",
        [
            "El art. 33 está en la Sección 2.ª: se protege por ley que respete su contenido esencial (art. 53.1), no por amparo.",
            "El art. 35 también es de la Sección 2.ª y no tiene recurso de amparo.",
            "El art. 43 es un principio rector del Capítulo III (art. 53.3): solo se alega según las leyes que lo desarrollen.",
            "Correcta: el art. 53.2 extiende expresamente el amparo a la objeción de conciencia del art. 30.",
        ],
        refs=["Constitución Española, art. 53"],
        tags=["constitucion", "derechos-fundamentales", "amparo"],
        freq="media",
    ),
    # --- I.2 Cortes, Tribunal Constitucional y Defensor del Pueblo -------------------------------
    q(
        "I.2",
        "Según la Ley Orgánica 3/1981, del Defensor del Pueblo, las Cortes Generales lo eligen para un periodo de:",
        [
            "Cuatro años, coincidiendo con la legislatura.",
            "Tres años, renovable una sola vez.",
            "Nueve años, sin posibilidad de reelección.",
            "Cinco años.",
        ],
        "D",
        "El **art. 2.1 de la LO 3/1981** dispone que el Defensor del Pueblo «será elegido por las "
        "Cortes Generales para un periodo de **cinco años**». Lo elige el Pleno del Congreso por "
        "**tres quintos** y lo ratifica el Senado por la misma mayoría en un plazo máximo de veinte "
        "días; si no se alcanzan, basta después la mayoría absoluta del Senado (art. 2.4 y 2.5). Su "
        "mandato, por tanto, no coincide con la legislatura.",
        [
            "Su mandato es de cinco años precisamente para no coincidir con la legislatura de cuatro.",
            "No existe un mandato de tres años para el Defensor del Pueblo.",
            "Nueve años es el mandato de los magistrados del Tribunal Constitucional (art. 159.3 CE).",
            "Correcta: art. 2.1 de la LO 3/1981.",
        ],
        refs=["Ley Orgánica 3/1981, del Defensor del Pueblo, art. 2"],
        tags=["defensor-del-pueblo"],
        freq="media",
        caducable=True,
    ),
    q(
        "I.2",
        "De los doce miembros del Tribunal Constitucional, el Senado propone, según el artículo 159 CE:",
        [
            "Dos, por mayoría de tres quintos de sus miembros.",
            "Cuatro, por mayoría absoluta de sus miembros.",
            "Cuatro, por mayoría de tres quintos de sus miembros.",
            "Seis, por mayoría de dos tercios de sus miembros.",
        ],
        "C",
        "El **art. 159.1 CE**: el Tribunal Constitucional tiene **12 miembros** nombrados por el "
        "Rey: **cuatro a propuesta del Congreso** por mayoría de **tres quintos**, **cuatro a "
        "propuesta del Senado** con idéntica mayoría, **dos a propuesta del Gobierno** y **dos del "
        "CGPJ**. Se designan por **nueve años** y se renuevan **por terceras partes cada tres** "
        "(art. 159.3).",
        [
            "Dos son los que proponen el Gobierno y el CGPJ, no el Senado.",
            "El número es correcto, pero la mayoría exigida es de tres quintos, no la absoluta.",
            "Correcta: cuatro, por tres quintos, como el Congreso (art. 159.1 CE).",
            "Ninguna institución propone seis magistrados y la mayoría no es de dos tercios.",
        ],
        refs=["Constitución Española, art. 159"],
        tags=["tribunal-constitucional"],
        freq="media",
    ),
    # --- I.3 Gobierno ---------------------------------------------------------------------------
    q(
        "I.3",
        "Según el artículo 113 CE, la moción de censura:",
        [
            "La plantea el Presidente del Gobierno, previa deliberación del Consejo de Ministros, y se entiende otorgada por mayoría simple.",
            "Puede presentarla cualquier grupo parlamentario del Senado y se aprueba por mayoría simple del Congreso.",
            "Si no prospera, sus firmantes pueden presentar otra en el mismo periodo de sesiones siempre que propongan un candidato distinto.",
            "Debe proponerla al menos la décima parte de los Diputados, incluir un candidato a la Presidencia del Gobierno y no puede votarse hasta que transcurran cinco días desde su presentación.",
        ],
        "D",
        "El **art. 113 CE**: el Congreso exige la responsabilidad política del Gobierno con la "
        "**moción de censura**, aprobada por **mayoría absoluta**; debe proponerla al menos la "
        "**décima parte de los Diputados** e incluir un **candidato** a la Presidencia (moción "
        "constructiva); **no puede votarse hasta pasados cinco días** (en los dos primeros caben "
        "mociones alternativas) y, si no se aprueba, sus firmantes **no pueden presentar otra en el "
        "mismo periodo de sesiones**.",
        [
            "Describe la cuestión de confianza del art. 112 CE, que la plantea el Presidente.",
            "La moción de censura es exclusiva del Congreso y exige mayoría absoluta.",
            "El art. 113.4 lo prohíbe: no pueden presentar otra durante el mismo periodo de sesiones.",
            "Correcta: recoge los requisitos del art. 113.2 y 113.3 CE.",
        ],
        refs=["Constitución Española, arts. 112 y 113"],
        tags=["gobierno", "mocion-de-censura"],
        freq="media",
    ),
    # --- I.4 Empleo público, transparencia y Agenda 2030 -------------------------------------
    q(
        "I.4",
        "Según el artículo 20 de la Ley 19/2013, de transparencia, la resolución que concede o deniega el acceso a la información pública debe notificarse en el plazo máximo de:",
        [
            "Diez días hábiles, sin posibilidad de ampliación.",
            "Tres meses, y si no se notifica la solicitud se entiende estimada.",
            "Un mes desde la recepción de la solicitud por el órgano competente, ampliable por otro mes si el volumen o la complejidad de la información lo hacen necesario.",
            "Quince días naturales, ampliables por otros quince.",
        ],
        "C",
        "El **art. 20.1 de la Ley 19/2013** fija **un mes** desde la recepción de la solicitud por "
        "el órgano competente para resolver, **ampliable por otro mes** por el volumen o la "
        "complejidad de la información, previa notificación al solicitante. Si vence el plazo sin "
        "resolución expresa, la solicitud se entiende **desestimada** (art. 20.4). Contra la "
        "resolución cabe la reclamación potestativa ante el Consejo de Transparencia (art. 24) o el "
        "recurso contencioso-administrativo.",
        [
            "Diez días es el plazo de subsanación de la Ley 39/2015, no el de resolución de la Ley 19/2013.",
            "El plazo no es de tres meses y el silencio es desestimatorio (art. 20.4).",
            "Correcta: art. 20.1 de la Ley 19/2013.",
            "La ley no fija plazos de quince días naturales para resolver.",
        ],
        refs=["Ley 19/2013, de transparencia, acceso a la información pública y buen gobierno, art. 20"],
        tags=["transparencia", "plazos"],
        freq="alta",
        caducable=True,
    ),
    q(
        "I.4",
        "¿Cuál de las siguientes NO es una situación administrativa de los funcionarios de carrera según el artículo 85 del texto refundido del Estatuto Básico del Empleado Público?",
        [
            "Servicios especiales.",
            "Excedencia.",
            "Suspensión de funciones.",
            "Comisión de servicios.",
        ],
        "D",
        "El **art. 85.1 del TREBEP** enumera cinco situaciones: **servicio activo**, **servicios "
        "especiales**, **servicio en otras Administraciones Públicas**, **excedencia** y "
        "**suspensión de funciones**; las leyes de función pública pueden regular otras (art. "
        "85.2). La **comisión de servicios** es una forma de **provisión temporal** de puestos "
        "(art. 64 del RD 364/1995): el funcionario sigue en servicio activo.",
        [
            "Es la situación del art. 85.1.b TREBEP.",
            "Es la situación del art. 85.1.d TREBEP (con sus modalidades del art. 89).",
            "Es la situación del art. 85.1.e TREBEP (art. 90).",
            "Correcta: la comisión de servicios es una forma de provisión de puestos, no una situación administrativa.",
        ],
        refs=[
            "Real Decreto Legislativo 5/2015 (TREBEP), art. 85",
            "Real Decreto 364/1995, art. 64",
        ],
        tags=["trebep", "situaciones-administrativas", "pregunta-negativa"],
        freq="media",
        caducable=True,
    ),
    q(
        "I.4",
        "La Agenda 2030 para el Desarrollo Sostenible, aprobada por la Asamblea General de las Naciones Unidas en septiembre de 2015, se articula en:",
        [
            "8 Objetivos de Desarrollo del Milenio con sus metas para 2030.",
            "17 Objetivos de Desarrollo Sostenible y 169 metas.",
            "10 objetivos y 100 indicadores de seguimiento.",
            "17 objetivos y 230 metas, una por cada indicador.",
        ],
        "B",
        "La resolución **A/RES/70/1** de la Asamblea General de la ONU (25 de septiembre de 2015), "
        "«Transformar nuestro mundo: la Agenda 2030 para el Desarrollo Sostenible», contiene **17 "
        "Objetivos de Desarrollo Sostenible (ODS)** y **169 metas**, de carácter integrado e "
        "indivisible. Sustituyó a los **8 Objetivos de Desarrollo del Milenio** (2000-2015). El "
        "seguimiento se hace con un marco de indicadores, que no hay que confundir con las metas.",
        [
            "Los 8 Objetivos del Milenio fueron la agenda anterior, con horizonte 2015.",
            "Correcta: 17 ODS y 169 metas.",
            "No son 10 objetivos ni 100 indicadores.",
            "Son 169 metas; la cifra de más de 230 corresponde al marco de indicadores, no a las metas.",
        ],
        refs=["Resolución A/RES/70/1 de la Asamblea General de las Naciones Unidas (2015)"],
        tags=["agenda-2030", "ods"],
        freq="media",
    ),
    # --- I.5 Igualdad, LGTBI, discapacidad --------------------------------------------------------
    q(
        "I.5",
        "Un órgano de selección de cinco miembros lo forman tres mujeres y dos hombres. Con la definición de la Ley Orgánica 3/2007, ¿tiene una composición equilibrada?",
        [
            "No, porque la ley exige el mismo número de mujeres y de hombres.",
            "No, porque ningún sexo puede superar el 50 % del conjunto.",
            "Solo si lo preside uno de los dos hombres.",
            "Sí, porque ningún sexo supera el 60 % ni queda por debajo del 40 %.",
        ],
        "D",
        "La **disposición adicional primera de la LO 3/2007** entiende por **composición "
        "equilibrada** la presencia de mujeres y hombres de forma que las personas de cada sexo "
        "**no superen el 60 % ni sean menos del 40 %**. Con tres mujeres (**60 %**) y dos hombres "
        "(**40 %**) se cumplen los dos límites, que son inclusivos. Con cuatro mujeres y un hombre "
        "(80/20) no se cumpliría.",
        [
            "La ley no exige paridad exacta, sino la horquilla del 40-60 %.",
            "El límite superior es el 60 %, no el 50 %.",
            "La presidencia no interviene en la definición de composición equilibrada.",
            "Correcta: 60 % y 40 % están dentro de los límites de la disposición adicional primera.",
        ],
        refs=[
            "Ley Orgánica 3/2007, para la igualdad efectiva de mujeres y hombres, disposición adicional primera"
        ],
        tags=["igualdad", "composicion-equilibrada"],
        freq="media",
        caducable=True,
    ),
    q(
        "I.5",
        "Según la Ley 4/2023, para la igualdad real y efectiva de las personas trans y para la garantía de los derechos de las personas LGTBI, puede solicitar por sí misma ante el Registro Civil, sin asistencia de sus representantes, la rectificación de la mención registral relativa al sexo toda persona de nacionalidad española:",
        [
            "Mayor de doce años.",
            "Mayor de catorce años.",
            "Mayor de dieciséis años.",
            "Mayor de dieciocho años.",
        ],
        "C",
        "El **art. 43 de la Ley 4/2023** distingue por edades: los **mayores de dieciséis años** "
        "lo solicitan **por sí mismos** (43.1); los de **entre catorce y dieciséis** también, pero "
        "**asistidos por sus representantes legales** (43.2); y los de **entre doce y catorce** "
        "pueden pedir la **autorización judicial** por el procedimiento de la Ley 15/2015 de "
        "Jurisdicción Voluntaria (43.4). El tema I.5 incluye las políticas LGTBI desde el programa "
        "de 2024.",
        [
            "Entre doce y catorce años solo cabe pedir autorización judicial (art. 43.4).",
            "Entre catorce y dieciséis años pueden pedirla, pero asistidos por sus representantes legales (art. 43.2).",
            "Correcta: art. 43.1 de la Ley 4/2023.",
            "La ley no exige la mayoría de edad: basta con tener más de dieciséis años.",
        ],
        refs=["Ley 4/2023, para la igualdad real y efectiva de las personas trans y LGTBI, art. 43"],
        tags=["lgtbi", "igualdad"],
        freq="media",
        caducable=True,
    ),
    # --- I.6 Firma electrónica y DNIe ---------------------------------------------------------
    q(
        "I.6",
        "Según el Reglamento (UE) n.º 910/2014 (eIDAS), ¿qué firma electrónica tiene un efecto jurídico equivalente al de una firma manuscrita?",
        [
            "Cualquier firma electrónica, sea cual sea su tipo.",
            "La firma electrónica avanzada, aunque no se base en un certificado cualificado.",
            "La firma electrónica cualificada.",
            "Únicamente la firma realizada con el DNI electrónico.",
        ],
        "C",
        "El **art. 25.2 del Reglamento eIDAS** dice que «una **firma electrónica cualificada** "
        "tendrá un efecto jurídico equivalente al de una firma manuscrita», y el 25.3 que la basada "
        "en un certificado cualificado de un Estado miembro se reconoce en todos los demás. La "
        "cualificada es una firma **avanzada** creada con un **dispositivo cualificado** de creación "
        "de firma y basada en un **certificado cualificado** (art. 3.12). A las demás firmas no se "
        "les pueden negar efectos jurídicos solo por ser electrónicas (art. 25.1), pero no tienen "
        "esa equivalencia automática.",
        [
            "El art. 25.1 solo impide negar efectos a una firma por ser electrónica; la equivalencia es exclusiva de la cualificada.",
            "La avanzada (art. 26) no basta: le faltan el certificado y el dispositivo cualificados.",
            "Correcta: art. 25.2 del Reglamento eIDAS.",
            "El DNIe permite firma cualificada, pero no es el único medio: vale cualquier certificado cualificado con dispositivo cualificado.",
        ],
        refs=["Reglamento (UE) n.º 910/2014 (eIDAS), arts. 3.12 y 25"],
        tags=["firma-electronica", "eidas"],
        freq="alta",
        caducable=True,
    ),
    q(
        "I.6",
        "Con las definiciones del Reglamento eIDAS, el sello electrónico, que garantiza el origen y la integridad de unos datos, se diferencia de la firma electrónica en que quien lo crea es:",
        [
            "Una persona jurídica.",
            "Siempre una persona física, que actúa en nombre propio.",
            "Un prestador cualificado de servicios de confianza, en nombre del interesado.",
            "Una autoridad de sellado de tiempo.",
        ],
        "A",
        "El **art. 3 del Reglamento eIDAS** define la **firma electrónica** como la que usa el "
        "**firmante**, que es una **persona física**, y el **sello electrónico** como los datos "
        "que garantizan el **origen y la integridad** de otros datos, cuyo **creador** es una "
        "**persona jurídica**; el certificado de sello vincula los datos de validación a esa persona "
        "jurídica. En España, la Administración usa el **sello electrónico** de órgano para la "
        "**actuación administrativa automatizada** (art. 42 de la Ley 40/2015).",
        [
            "Correcta: el creador de un sello es una persona jurídica (art. 3 eIDAS).",
            "La persona física es el firmante de una firma electrónica, no el creador de un sello.",
            "El prestador expide el certificado de sello, pero no crea el sello en nombre del titular.",
            "El sello de tiempo es otro servicio de confianza: prueba que unos datos existían en un momento dado.",
        ],
        refs=["Reglamento (UE) n.º 910/2014 (eIDAS), art. 3", "Ley 40/2015, art. 42"],
        tags=["sello-electronico", "eidas"],
        freq="alta",
        caducable=True,
    ),
    q(
        "I.6",
        "Según el Real Decreto 1553/2005, que regula la expedición del DNI y sus certificados de firma electrónica, el DNI de una persona que ha cumplido los treinta años y no ha alcanzado los setenta tiene, con carácter general, una validez de:",
        [
            "Cinco años.",
            "Validez permanente.",
            "Diez años.",
            "Quince años.",
        ],
        "C",
        "El **art. 6.1 del RD 1553/2005** fija la validez del DNI desde su expedición o "
        "renovación: **dos años** si el titular no ha cumplido cinco; **cinco años** de los cinco a "
        "los treinta; **diez años** de los treinta a los setenta; y **permanente** desde los "
        "setenta. Excepcionalmente es permanente para mayores de treinta que acrediten la condición "
        "de gran inválido (art. 6.2).",
        [
            "Cinco años corresponde a quien tiene entre cinco y treinta años.",
            "La validez permanente es para quien ha cumplido setenta años (o gran inválido mayor de treinta).",
            "Correcta: art. 6.1.c del RD 1553/2005.",
            "El RD 1553/2005 no prevé una validez de quince años.",
        ],
        refs=[
            "Real Decreto 1553/2005, por el que se regula el DNI y sus certificados de firma electrónica, art. 6"
        ],
        tags=["dni-electronico"],
        freq="media",
        caducable=True,
    ),
    # --- I.7 Protección de datos y Reglamento de IA -----------------------------------------
    q(
        "I.7",
        "Según el artículo 33 del RGPD, cuando el responsable del tratamiento sufre una violación de la seguridad de los datos personales que constituye un riesgo para los derechos de las personas, debe notificarla a la autoridad de control:",
        [
            "En el plazo de un mes, prorrogable otros dos meses.",
            "Sin dilación indebida y, de ser posible, a más tardar 72 horas después de haber tenido constancia de ella.",
            "En el plazo de diez días hábiles desde que la detecta.",
            "Solo si afecta a categorías especiales de datos, y en el plazo de 24 horas.",
        ],
        "B",
        "El **art. 33.1 RGPD** obliga a notificar la brecha a la autoridad de control (en España, "
        "la **AEPD**) **sin dilación indebida** y, de ser posible, **a más tardar 72 horas** "
        "después de tener constancia de ella, salvo que sea improbable que suponga un riesgo; si se "
        "notifica más tarde, hay que explicar el retraso. El encargado avisa al responsable sin "
        "dilación (33.2) y, si el riesgo es **alto**, también hay que comunicarlo a los "
        "**interesados** (art. 34).",
        [
            "Un mes prorrogable dos más es el plazo para responder al ejercicio de derechos (art. 12.3 RGPD).",
            "Correcta: art. 33.1 RGPD.",
            "El RGPD no fija diez días hábiles: el plazo es de 72 horas.",
            "La obligación no se limita a las categorías especiales de datos y el plazo es de 72 horas.",
        ],
        refs=["Reglamento (UE) 2016/679 (RGPD), arts. 33 y 34"],
        tags=["rgpd", "brecha-de-seguridad", "plazos"],
        freq="media",
        caducable=True,
    ),
    q(
        "I.7",
        "Una ciudadana ejerce ante un ministerio su derecho de acceso a sus datos personales. Según el artículo 12.3 del RGPD, el responsable debe informarle de las actuaciones sobre su solicitud:",
        [
            "En el plazo de un mes desde su recepción, prorrogable otros dos meses en caso necesario por su complejidad y el número de solicitudes, informando de la prórroga dentro del primer mes.",
            "En el plazo de tres meses, transcurrido el cual la solicitud se entiende estimada.",
            "En diez días hábiles, sin posibilidad de prórroga.",
            "En el plazo máximo de 72 horas.",
        ],
        "A",
        "El **art. 12.3 RGPD**: el responsable facilita la información sobre una solicitud de los "
        "arts. 15 a 22 (acceso, rectificación, supresión, limitación, portabilidad, oposición…) "
        "**en el plazo de un mes** a partir de su recepción, **prorrogable otros dos meses** según "
        "la complejidad y el número de solicitudes, y debe informar de la prórroga y sus motivos "
        "**dentro del primer mes**. Si la solicitud llega por medios electrónicos, se responde por "
        "esos medios cuando sea posible.",
        [
            "Correcta: art. 12.3 RGPD.",
            "El plazo general es de un mes y el RGPD no establece un silencio estimatorio.",
            "No son diez días hábiles y sí cabe prórroga de dos meses.",
            "Las 72 horas son el plazo para notificar una brecha a la autoridad de control (art. 33).",
        ],
        refs=["Reglamento (UE) 2016/679 (RGPD), arts. 12 y 15"],
        tags=["rgpd", "derechos-del-interesado", "plazos"],
        freq="media",
        caducable=True,
    ),
    q(
        "I.7",
        "Según su artículo 2, el Reglamento (UE) 2024/1689 de inteligencia artificial NO se aplica a los sistemas de IA que se introduzcan en el mercado, se pongan en servicio o se utilicen:",
        [
            "Por las autoridades públicas de los Estados miembros.",
            "Desde un tercer país, cuando sus resultados de salida se utilicen en la Unión.",
            "Para gestionar los recursos humanos de una Administración pública.",
            "Exclusivamente con fines militares, de defensa o de seguridad nacional.",
        ],
        "D",
        "El **art. 2.3 del Reglamento de IA** lo declara no aplicable a los sistemas de IA "
        "introducidos en el mercado, puestos en servicio o utilizados **exclusivamente con fines "
        "militares, de defensa o de seguridad nacional**, sea cual sea la entidad que los use. Sí "
        "se aplica a las autoridades públicas como **responsables del despliegue** (art. 2.1.b), a "
        "los proveedores de terceros países cuyos resultados de salida se usan en la Unión (art. "
        "2.1.c), y el empleo y la gestión de trabajadores es un ámbito de **alto riesgo** (anexo "
        "III, punto 4). El Ómnibus de 2026 no cambió esta exclusión.",
        [
            "Las autoridades públicas están sujetas como responsables del despliegue (art. 2.1.b).",
            "El art. 2.1.c lo aplica a proveedores y responsables de terceros países si la salida se usa en la Unión.",
            "Al contrario: el empleo y la gestión de trabajadores es un ámbito de alto riesgo del anexo III, punto 4.",
            "Correcta: exclusión del art. 2.3 del Reglamento de IA.",
        ],
        refs=[
            "Reglamento (UE) 2024/1689 de inteligencia artificial, art. 2 y anexo III",
            "Reglamento (UE) 2026/1744 (Ómnibus digital sobre IA)",
        ],
        tags=["ria", "ambito-de-aplicacion"],
        freq="media",
        caducable=True,
        novedad=True,
    ),
    q(
        "I.7",
        "Un ministerio va a usar un sistema de IA de alto riesgo. Según el artículo 14 del Reglamento de IA, sobre supervisión humana, estos sistemas deben diseñarse y desarrollarse de modo que:",
        [
            "Puedan ser vigilados de manera efectiva por personas físicas durante el periodo en que estén en uso, con herramientas de interfaz humano-máquina adecuadas.",
            "Funcionen de forma totalmente autónoma, sin intervención humana, para evitar los sesgos de las personas.",
            "Solo puedan manejarlos personas con una certificación oficial en IA expedida por la AESIA.",
            "Su código fuente se publique en abierto para que cualquier ciudadano pueda auditarlo.",
        ],
        "A",
        "El **art. 14.1 del Reglamento de IA** exige **supervisión humana**: los sistemas de alto "
        "riesgo deben poder ser **vigilados de manera efectiva por personas físicas** mientras se "
        "usan, con interfaces humano-máquina adecuadas. El objetivo es prevenir o reducir los "
        "riesgos para la salud, la seguridad o los derechos fundamentales (14.2), y las personas "
        "supervisoras deben poder entender el sistema, ser conscientes del **sesgo de "
        "automatización**, interpretar los resultados, desatenderlos o invalidarlos y detener el "
        "sistema (14.4).",
        [
            "Correcta: art. 14.1 del Reglamento de IA.",
            "Es lo contrario de lo que exige el art. 14: supervisión humana efectiva.",
            "El Reglamento no exige una certificación oficial de la AESIA a los usuarios; sí, alfabetización en IA (art. 4).",
            "El Reglamento no obliga a publicar el código fuente de los sistemas de alto riesgo.",
        ],
        refs=["Reglamento (UE) 2024/1689 de inteligencia artificial, art. 14"],
        tags=["ria", "supervision-humana", "alto-riesgo"],
        freq="media",
        caducable=True,
        novedad=True,
    ),
    # --- I.8 Procedimiento, ENS y CCN-STIC 800 -------------------------------------------------
    q(
        "I.8",
        "Si una solicitud de iniciación no reúne los requisitos exigidos, el artículo 68 de la Ley 39/2015 dispone que se requiera al interesado para que subsane la falta en un plazo de:",
        [
            "Cinco días, con indicación de que, si no lo hace, se archivará sin más trámite.",
            "Diez días, con indicación de que, si no lo hace, se le tendrá por desistido de su petición, previa resolución.",
            "Quince días, transcurridos los cuales se produce la caducidad del procedimiento.",
            "Un mes, ampliable a petición del interesado en cualquier procedimiento.",
        ],
        "B",
        "El **art. 68.1 de la Ley 39/2015** fija **diez días** para subsanar o acompañar los "
        "documentos preceptivos, advirtiendo de que, si no se hace, se tendrá al interesado **por "
        "desistido**, previa resolución del art. 21. El plazo puede **ampliarse hasta cinco días** "
        "(68.2), salvo en los **procedimientos selectivos o de concurrencia competitiva**. Y si un "
        "obligado a relacionarse electrónicamente presenta la solicitud en papel, se le requiere "
        "que la subsane presentándola por vía electrónica (68.4).",
        [
            "Cinco días es la ampliación posible del art. 68.2, y la consecuencia es el desistimiento, no el archivo directo.",
            "Correcta: art. 68.1 de la Ley 39/2015.",
            "La caducidad (art. 95) es otra figura: paralización por causa del interesado durante tres meses.",
            "El plazo es de diez días y la ampliación no cabe en procedimientos selectivos ni de concurrencia competitiva.",
        ],
        refs=["Ley 39/2015, del Procedimiento Administrativo Común, art. 68"],
        tags=["ley-39-2015", "subsanacion", "plazos"],
        freq="media",
        caducable=True,
    ),
    q(
        "I.8",
        "Cuando la notificación por medios electrónicos es obligatoria o la ha elegido el interesado, el artículo 43 de la Ley 39/2015 la entiende rechazada si:",
        [
            "Transcurren diez días naturales desde su puesta a disposición sin que se acceda a su contenido.",
            "Transcurren diez días hábiles desde su envío sin que el interesado firme el acuse de recibo.",
            "El interesado no accede en las 72 horas siguientes al aviso enviado a su correo electrónico.",
            "Pasa un mes sin acceso, momento en que debe practicarse en papel.",
        ],
        "A",
        "El **art. 43.2 de la Ley 39/2015**: la notificación electrónica se entiende practicada "
        "**cuando se accede a su contenido** y, si es obligatoria o elegida, se entiende "
        "**rechazada** cuando pasan **diez días naturales** desde la **puesta a disposición** sin "
        "acceso. Se practica por comparecencia en la sede electrónica, en la dirección electrónica "
        "habilitada única o por ambas (43.1). El aviso al correo electrónico (art. 41.6) es "
        "informativo: su falta no impide que la notificación sea válida.",
        [
            "Correcta: art. 43.2 de la Ley 39/2015 (días naturales desde la puesta a disposición).",
            "Los diez días son naturales, no hábiles, y cuentan desde la puesta a disposición.",
            "El aviso por correo no abre ningún plazo de 72 horas ni condiciona la validez.",
            "La ley no prevé un mes ni pasar al papel tras el rechazo: el trámite se da por efectuado.",
        ],
        refs=["Ley 39/2015, del Procedimiento Administrativo Común, arts. 41 y 43"],
        tags=["ley-39-2015", "notificaciones", "plazos"],
        freq="media",
        caducable=True,
    ),
    q(
        "I.8",
        "¿Cuál de los siguientes NO figura entre los principios básicos del Esquema Nacional de Seguridad que enumera el artículo 5 del Real Decreto 311/2022?",
        [
            "Gestión de la seguridad basada en los riesgos.",
            "Existencia de líneas de defensa.",
            "Mínimo privilegio.",
            "Vigilancia continua.",
        ],
        "C",
        "El **art. 5 del RD 311/2022** enumera siete **principios básicos**: seguridad como "
        "**proceso integral**; **gestión basada en los riesgos**; **prevención, detección, "
        "respuesta y conservación**; **existencia de líneas de defensa**; **vigilancia continua**; "
        "**reevaluación periódica**; y **diferenciación de responsabilidades**. El **mínimo "
        "privilegio** es uno de los **requisitos mínimos** con los que se desarrolla la política de "
        "seguridad (arts. 12.6 y 20).",
        [
            "Es el principio del art. 5.b (desarrollado en el art. 7).",
            "Es el principio del art. 5.d (art. 9).",
            "Correcta: el mínimo privilegio es un requisito mínimo (art. 20), no un principio básico.",
            "Es el principio del art. 5.e (art. 10).",
        ],
        refs=["Real Decreto 311/2022, Esquema Nacional de Seguridad, arts. 5, 12 y 20"],
        tags=["ens", "principios-basicos", "pregunta-negativa"],
        freq="alta",
        caducable=True,
    ),
    q(
        "I.8",
        "Dentro de las guías CCN-STIC de la serie 800, dedicada al Esquema Nacional de Seguridad, la guía CCN-STIC 802 trata:",
        [
            "Las responsabilidades y funciones en el ENS.",
            "La auditoría del ENS.",
            "La valoración de los sistemas en el ENS.",
            "La política de seguridad de la información.",
        ],
        "B",
        "La serie **800** de las guías **CCN-STIC** del Centro Criptológico Nacional desarrolla el "
        "**ENS**. La **802** es la **guía de auditoría** (cumplimiento frente a auditoría técnica, "
        "equipo auditor, fases); la **801** trata las **responsabilidades y funciones**; la "
        "**803**, la **valoración** de los sistemas; y la **805**, la **política de seguridad**. "
        "Según la disposición adicional segunda del RD 311/2022, el CCN las elabora y forman parte "
        "del conjunto documental de las auditorías. Las guías se reeditan: comprueba la edición "
        "vigente.",
        [
            "Es la CCN-STIC 801.",
            "Correcta: la CCN-STIC 802 es la guía de auditoría del ENS.",
            "Es la CCN-STIC 803.",
            "Es la CCN-STIC 805.",
        ],
        refs=[
            "CCN-CERT, guías CCN-STIC de la serie 800 (ENS)",
            "Real Decreto 311/2022, disposición adicional segunda",
        ],
        tags=["ccn-stic", "ens", "auditoria"],
        freq="media",
        caducable=True,
        novedad=True,
    ),
    # --- I.9 Servicios comunes ----------------------------------------------------------------------
    q(
        "I.9",
        "La infraestructura que permite intercambiar electrónicamente asientos registrales entre las oficinas de registro de las distintas Administraciones públicas, sea cual sea la aplicación de registro que use cada una, es:",
        [
            "El Sistema de Interconexión de Registros (SIR).",
            "La Plataforma de Intermediación de Datos (PID).",
            "Notific@.",
            "La Carpeta Ciudadana.",
        ],
        "A",
        "El **SIR** interconecta las oficinas de registro de la AGE, las comunidades autónomas y "
        "las entidades locales para **intercambiar asientos registrales** (con sus documentos "
        "digitalizados) de forma **electrónica** y segura, conforme a la **Norma Técnica de "
        "Interoperabilidad de Modelo de Datos para el Intercambio de asientos entre las Entidades "
        "Registrales (SICRES)**. Hace "
        "posible la interconexión de registros que exige el art. 16.4 de la Ley 39/2015 y elimina "
        "el traslado de papel entre Administraciones.",
        [
            "Correcta: el SIR intercambia asientos registrales entre oficinas de distintas Administraciones.",
            "La PID permite consultar datos de otras Administraciones para no pedírselos al ciudadano.",
            "Notific@ es la plataforma que gestiona las notificaciones electrónicas.",
            "La Carpeta Ciudadana es el área personal del ciudadano para ver sus expedientes y datos.",
        ],
        refs=["Ley 39/2015, art. 16.4", "Portal de Administración Electrónica (PAe): SIR"],
        tags=["servicios-comunes", "registro", "sir"],
        freq="media",
    ),
]
