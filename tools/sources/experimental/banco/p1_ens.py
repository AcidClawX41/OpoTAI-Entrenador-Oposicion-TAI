# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""1.ª parte · Tema I.8: Esquema Nacional de Seguridad y guías CCN-STIC de la serie 800.

Texto del ENS verificado en el consolidado del Real Decreto 311/2022 (BOE-A-2022-7191) a 21/12/2026.
"""

from banco.comun import q

T = "I.8"
ENS = "Real Decreto 311/2022 (ENS)"

QUESTIONS = [
    q(
        T,
        "Según el Real Decreto 311/2022, por el que se regula el Esquema Nacional de Seguridad, ¿qué organismo elabora y difunde las guías de seguridad de las tecnologías de la información y la comunicación (guías CCN-STIC), particularmente las de la serie 800?",
        [
            "El Instituto Nacional de Ciberseguridad (INCIBE).",
            "La Agencia Española de Protección de Datos (AEPD).",
            "El Centro Criptológico Nacional (CCN).",
            "La Secretaría General de Administración Digital (SGAD).",
        ],
        "C",
        "La **disposición adicional segunda** del RD 311/2022 establece que el **CCN**, en el "
        "ejercicio de sus competencias, elaborará y difundirá las **guías CCN-STIC**, "
        "«particularmente de la **serie 800**», que se incorporan al conjunto documental de las "
        "**auditorías de seguridad**. Las **instrucciones técnicas de seguridad**, en cambio, son de "
        "obligado cumplimiento y las aprueba el Ministerio para la Transformación Digital y de la "
        "Función Pública.",
        [
            "INCIBE atiende a ciudadanía y empresas; no elabora las guías CCN-STIC.",
            "La AEPD es la autoridad de protección de datos; no elabora las guías del ENS.",
            None,
            "La SGAD impulsa la administración digital, pero las guías CCN-STIC son del CCN.",
        ],
        refs=[f"{ENS}, disposición adicional segunda"],
        tags=["ens", "ccn-stic"],
    ),
    q(
        T,
        "¿Qué guía de la serie CCN-STIC 800 trata la valoración de los sistemas, es decir, cómo determinar los niveles de seguridad de cada dimensión y la categoría del sistema en el ENS?",
        ["CCN-STIC 803.", "CCN-STIC 817.", "CCN-STIC 800.", "CCN-STIC 815."],
        "A",
        "La **CCN-STIC 803** («Valoración de los sistemas») desarrolla el anexo I del ENS: cómo "
        "valorar el impacto en cada **dimensión** y deducir la **categoría** (BÁSICA, MEDIA o "
        "ALTA). Otras guías de la serie: **800** (glosario de términos y abreviaturas), **804** "
        "(medidas de implantación), **815** (métricas e indicadores) y **817** (gestión de "
        "ciberincidentes).",
        [
            None,
            "La CCN-STIC 817 trata la gestión de ciberincidentes.",
            "La CCN-STIC 800 es el glosario de términos y abreviaturas del ENS.",
            "La CCN-STIC 815 trata las métricas e indicadores del ENS.",
        ],
        refs=["Guía CCN-STIC 803", "Guía CCN-STIC 800"],
        tags=["ccn-stic", "caducable"],
    ),
    q(
        T,
        "La guía CCN-STIC 817 del Esquema Nacional de Seguridad está dedicada a:",
        [
            "La política de seguridad de la información.",
            "La gestión de ciberincidentes.",
            "La valoración de los sistemas.",
            "El glosario de términos y abreviaturas.",
        ],
        "B",
        "La **CCN-STIC 817** es la guía de **gestión de ciberincidentes** del ENS: clasificación y "
        "peligrosidad de los incidentes, niveles de impacto, notificación y respuesta. El ENS "
        "articula la respuesta a incidentes en el sector público en torno al **CCN-CERT** "
        "(art. 33 del RD 311/2022).",
        [
            "La política de seguridad es el objeto de la CCN-STIC 805.",
            None,
            "La valoración de los sistemas es el objeto de la CCN-STIC 803.",
            "El glosario es la CCN-STIC 800.",
        ],
        refs=["Guía CCN-STIC 817", f"{ENS}, art. 33"],
        tags=["ccn-stic", "ciberincidentes", "caducable"],
    ),
    q(
        T,
        "¿Cuál de las siguientes NO es una de las dimensiones de la seguridad que el anexo I del ENS tiene en cuenta para determinar la categoría de un sistema?",
        ["Trazabilidad.", "Autenticidad.", "No repudio.", "Disponibilidad."],
        "C",
        "El **anexo I, apartado 2**, del RD 311/2022 enumera cinco dimensiones: **confidencialidad "
        "[C], integridad [I], trazabilidad [T], autenticidad [A] y disponibilidad [D]**. El no "
        "repudio es una propiedad de la firma electrónica, pero no es una dimensión del ENS.",
        [
            "Es la dimensión [T] del anexo I.",
            "Es la dimensión [A] del anexo I.",
            None,
            "Es la dimensión [D] del anexo I.",
        ],
        refs=[f"{ENS}, anexo I, apartado 2"],
        tags=["ens", "dimensiones", "pregunta-negativa"],
    ),
    q(
        T,
        "Un sistema de información del ENS tiene nivel BAJO en confidencialidad, integridad, trazabilidad y autenticidad, y nivel MEDIO en disponibilidad. ¿Cuál es su categoría de seguridad?",
        [
            "BÁSICA, porque la mayoría de sus dimensiones tienen nivel BAJO.",
            "MEDIA, porque alguna dimensión alcanza el nivel MEDIO y ninguna uno superior.",
            "ALTA, porque la disponibilidad es la dimensión más crítica.",
            "No puede determinarse sin una auditoría de certificación.",
        ],
        "B",
        "Según el **anexo I, apartado 4**, la categoría la marca la **dimensión con el nivel más "
        "alto**: es **ALTA** si alguna dimensión alcanza el nivel ALTO; **MEDIA** si alguna alcanza "
        "el MEDIO y ninguna uno superior; y **BÁSICA** si alguna alcanza el BAJO y ninguna uno "
        "superior. No se promedia: basta una dimensión en MEDIO para que el sistema sea de "
        "categoría MEDIA.",
        [
            "La categoría no se decide por mayoría, sino por la dimensión de nivel más alto.",
            None,
            "Para ser ALTA alguna dimensión debería alcanzar el nivel ALTO.",
            "La categoría la determina el responsable de la seguridad a partir de las valoraciones, sin necesidad de auditoría.",
        ],
        refs=[f"{ENS}, anexo I, apartado 4"],
        tags=["ens", "categorias"],
    ),
    q(
        T,
        "Según el artículo 31 del Real Decreto 311/2022, los sistemas de información sujetos al ENS serán objeto de una auditoría regular ordinaria:",
        [
            "Al menos cada año.",
            "Al menos cada tres años.",
            "Solo cuando se produzca un incidente grave.",
            "Al menos cada dos años, y con carácter extraordinario cuando haya modificaciones sustanciales que puedan repercutir en las medidas de seguridad.",
        ],
        "D",
        "El **art. 31.1** exige una **auditoría regular ordinaria al menos cada dos años** y una "
        "**extraordinaria** siempre que haya **modificaciones sustanciales** que puedan repercutir "
        "en las medidas de seguridad; esta última reinicia el cómputo de los dos años. El plazo "
        "puede extenderse **tres meses** por fuerza mayor no imputable a la entidad.",
        [
            "El ENS no exige una auditoría anual (sí reevaluar la categoría anualmente, según el anexo I).",
            "El plazo es de dos años, no de tres.",
            "La auditoría es periódica; no depende de que se produzca un incidente.",
            None,
        ],
        refs=[f"{ENS}, art. 31.1"],
        tags=["ens", "auditoria"],
    ),
    q(
        T,
        "Según el artículo 38 del Real Decreto 311/2022, para determinar su conformidad con el ENS, un sistema de categoría BÁSICA:",
        [
            "Solo requiere una autoevaluación para su declaración de conformidad, aunque puede someterse igualmente a una auditoría de certificación.",
            "Requiere siempre una auditoría de certificación realizada por una entidad acreditada.",
            "Está exento de cualquier procedimiento de conformidad.",
            "Requiere la aprobación expresa del Centro Criptológico Nacional.",
        ],
        "A",
        "El **art. 38.1** distingue: los sistemas de categoría **MEDIA o ALTA** necesitan una "
        "**auditoría para la certificación** de su conformidad, mientras que los de categoría "
        "**BÁSICA** solo requieren una **autoevaluación** para la **declaración de conformidad**, "
        "sin perjuicio de someterse voluntariamente a una auditoría. Las declaraciones y "
        "certificaciones se publican en los portales o sedes electrónicas (art. 38.2).",
        [
            None,
            "La auditoría de certificación es obligatoria para las categorías MEDIA y ALTA, no para la BÁSICA.",
            "Todos los sistemas del ámbito del ENS siguen un proceso de determinación de la conformidad.",
            "El CCN no aprueba uno a uno los sistemas; la conformidad se declara o certifica.",
        ],
        refs=[f"{ENS}, art. 38"],
        tags=["ens", "conformidad"],
    ),
    q(
        T,
        "Según el artículo 41 del Real Decreto 311/2022, ¿a quién corresponde determinar la categoría de seguridad del sistema a partir de las valoraciones de la información y los servicios?",
        [
            "Al responsable de la información.",
            "Al responsable del servicio.",
            "Al responsable del sistema.",
            "Al responsable de la seguridad.",
        ],
        "D",
        "El **art. 41** reparte las facultades: **valorar** la información y los servicios "
        "corresponde a sus **responsables** (de la información y del servicio), y **determinar la "
        "categoría** del sistema a partir de esas valoraciones corresponde al **responsable de la "
        "seguridad**. Es una aplicación del principio de **diferenciación de responsabilidades** "
        "(art. 11).",
        [
            "Valora la información (sus niveles de seguridad), pero no determina la categoría del sistema.",
            "Valora los servicios, pero no determina la categoría del sistema.",
            "El responsable del sistema implanta y opera la seguridad; no determina la categoría.",
            None,
        ],
        refs=[f"{ENS}, arts. 11 y 41"],
        tags=["ens", "roles"],
    ),
]
