# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Predicción fundamentada (no oficial) de lo que más probablemente preguntará el examen TAI 2027.

Recorre los exámenes oficiales (``data/banks/oficiales/*.json``, todas las preguntas con su
``topic`` del programa de 2025) y el temario de la convocatoria 2026 (``data/meta/temario.json``,
34 temas) y calcula:

* preguntas por tema y bloque, en total y por año, con más peso para 2023-2025;
* las preguntas esperadas en 2027 por tema (1.ª parte de 80 y supuesto de 20), con el ajuste de
  los temas nuevos o ampliados en 2026;
* los conceptos recurrentes (agrupaciones de palabras clave dentro de cada tema) y en cuántos de
  los últimos exámenes de ingreso libre han salido;
* una prioridad de estudio de 1 a 5 por tema (preguntas esperadas y rendimiento por esfuerzo).

Escribe ``docs/datos/prediccion-2027.md`` y ``data/meta/prioridad-temas.json``.

Uso (desde ``tools/``)::

    uv run python qa/prediccion_2027.py           # escribe los dos ficheros
    uv run python qa/prediccion_2027.py --check   # no escribe; falla si la salida cambiaría

Es una estimación estadística transparente, no una filtración ni una garantía: el tribunal no
publica qué va a preguntar. Autor: Eric Valls Gramunt.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
OFICIALES = DATA / "banks" / "oficiales"
PROBABLES = DATA / "banks" / "practica" / "opotai-probables-2027.json"
OUT_MD = ROOT / "docs" / "datos" / "prediccion-2027.md"
OUT_JSON = DATA / "meta" / "prioridad-temas.json"
REVIEWED = "2026-12-21"
BLOCKS = ("I", "II", "III", "IV")

# --- Parámetros del método (se explican en el informe) ----------------------------------------
# Peso de cada examen según su año: lo reciente pesa más porque el programa, el formato (80 + 20
# desde 2021) y el estilo del tribunal actuales son los de 2023-2025.
YEAR_WEIGHT = {2015: 1.0, 2016: 1.0, 2018: 1.0, 2019: 1.0, 2021: 1.5, 2023: 3.0, 2024: 3.0, 2025: 3.0}
# Promoción interna tiene otro programa (25 temas) y menos preguntas: cuenta la mitad.
ACCESS_WEIGHT = {"libre": 1.0, "promocion_interna": 0.5}
RECENT = (2023, 2024, 2025)
PART1_QUESTIONS = 80
CASE_QUESTIONS = 20
# Hipótesis: de las 20 preguntas del supuesto (bloques II y III, o II y IV), 5 son del bloque II.
# El BOE-A-2026-24839 no fija el reparto.
CASE_BLOCK_II = 5
# Ajustes por novedad del programa 2026 (justificados con el histórico en el informe).
AMPLIADO_FACTOR = 1.25
NEW_TOPIC_MIN = 3.0
# Últimos exámenes de ingreso libre (formato y programa actuales) para medir la «presencia».
RECENT_LIBRE = ("tai-li-2023", "tai-li-2024", "tai-li-2025", "tai-li-2025-ext")

# Conceptos recurrentes: (concepto, temas donde se busca, expresión regular sobre enunciado y
# opciones). Las agrupaciones son razonables, no exhaustivas: una pregunta puede contar en varias.
CONCEPTS: list[tuple[str, tuple[str, ...], str]] = [
    # Bloque I
    (
        "CE: derechos fundamentales, garantías y amparo",
        ("I.1",),
        r"amparo|derechos? fundamental|libertades p[úu]blicas|art[íi]culo (1[4-9]|2\d|53)\b|habeas",
    ),
    (
        "CE: suspensión de derechos y estados de alarma, excepción y sitio",
        ("I.1",),
        r"estado de (alarma|excepci[óo]n|sitio)|suspen",
    ),
    (
        "CE: estructura, títulos, reforma y principios",
        ("I.1",),
        r"T[íi]tulo|reforma|Preliminar|valores superiores|principios?|art[íi]culo [1-9]\b|16[6-9]",
    ),
    (
        "CE: la Corona, funciones del Rey y refrendo",
        ("I.1",),
        r"\bRey\b|Corona|refrendo|Regen|Pr[íi]ncipe|sucesi[óo]n",
    ),
    ("Cortes Generales: Congreso y Senado", ("I.2",), r"Congreso|Senado|Cortes Generales|diputad|senador"),
    (
        "Tribunal Constitucional: composición y recursos",
        ("I.2",),
        r"Tribunal Constitucional|inconstitucionalidad|magistrad",
    ),
    ("Defensor del Pueblo", ("I.2",), r"Defensor del Pueblo"),
    (
        "Gobierno: moción de censura, cuestión de confianza, cese",
        ("I.3",),
        r"moci[óo]n de censura|cuesti[óo]n de confianza|investidura|cese|en funciones",
    ),
    (
        "Gobierno: composición y Ley 50/1997",
        ("I.3",),
        r"Ley 50/1997|Consejo de Ministros|Vicepresident|Ministr|Comisiones Delegadas|Secretari",
    ),
    (
        "TREBEP: clases de personal y situaciones administrativas",
        ("I.4",),
        r"funcionari|personal laboral|eventual|interino|situaci[óo]n(es)? administrativa|excedencia|"
        r"servicios especiales",
    ),
    (
        "TREBEP: derechos, permisos, deberes y régimen disciplinario",
        ("I.4",),
        r"permiso|vacacion|deber|falta|disciplinari|sanci[óo]n|c[óo]digo de conducta",
    ),
    ("Incompatibilidades del personal (Ley 53/1984)", ("I.4",), r"53/1984|incompatib"),
    ("Gobierno abierto", ("I.4",), r"Gobierno Abierto|OGP"),
    (
        "Transparencia y buen gobierno (Ley 19/2013)",
        ("I.4",),
        r"19/2013|transparencia|Consejo de Transparencia|acceso a la informaci[óo]n p[úu]blica|"
        r"publicidad activa",
    ),
    ("Agenda 2030 y ODS", ("I.4", "I.5", "I.6"), r"Agenda 2030|ODS|Objetivos de Desarrollo"),
    (
        "Igualdad (LO 3/2007) y violencia de género (LO 1/2004)",
        ("I.5",),
        r"3/2007|1/2004|igualdad|violencia de g[ée]nero|paridad|composici[óo]n equilibrada",
    ),
    ("Igualdad LGTBI (Ley 4/2023)", ("I.5",), r"LGTBI|4/2023|trans\b|orientaci[óo]n sexual"),
    ("Discapacidad y dependencia", ("I.5",), r"discapacidad|dependencia|39/2006|1/2013"),
    (
        "Firma electrónica, certificados y servicios de confianza (eIDAS, Ley 6/2020)",
        ("I.6",),
        r"firma|certificad|eIDAS|910/2014|6/2020|servicios? de confianza|sello",
    ),
    ("DNI electrónico", ("I.6",), r"DNI"),
    (
        "Agenda digital / España Digital / sociedad de la información",
        ("I.6",),
        r"Agenda Digital|Espa[ñn]a Digital|sociedad de la informaci[óo]n|Plan de Digitalizaci|Década Digital",
    ),
    (
        "Protección de datos: derechos del interesado y plazos",
        ("I.7",),
        r"derecho (de|a la) (acceso|rectificaci|supresi|oposici|portabilidad|limitaci|olvido)|"
        r"plazo|72 horas|un mes|consentimiento|menores|14 a[ñn]os",
    ),
    (
        "Protección de datos: principios, ámbito y licitud",
        ("I.7",),
        r"principio|[áa]mbito|licitud|legitimaci|minimizaci|exactitud|categor[íi]as especiales",
    ),
    (
        "Protección de datos: DPD, AEPD, responsable, encargado, brechas",
        ("I.7",),
        r"delegado de protecci|DPD|Agencia Espa[ñn]ola|AEPD|responsable|encargado|brecha|"
        r"evaluaci[óo]n de impacto",
    ),
    ("LOPDGDD: infracciones, sanciones y prescripción", ("I.7",), r"infracci|sanci|prescri|multa"),
    (
        "Derechos digitales (Título X LOPDGDD)",
        ("I.7",),
        r"derechos digitales|desconexi[óo]n|neutralidad|testamento digital|educaci[óo]n digital",
    ),
    (
        "Ley 39/2015: plazos, términos y silencio administrativo",
        ("I.8",),
        r"plazo|d[íi]as h[áa]biles|silencio|caducidad|tres meses|diez d[íi]as",
    ),
    (
        "Ley 39/2015: registros, notificaciones, interesados y representación",
        ("I.8",),
        r"registro|notificaci|interesad|representaci|obligad[oa]s? a relacionarse|apoderamiento",
    ),
    (
        "Ley 40/2015: sede, actuación automatizada, órganos y convenios",
        ("I.8", "I.9"),
        r"40/2015|actuaci[óo]n administrativa automatizada|[óo]rgano|sede electr|convenio",
    ),
    (
        "ENS: categorías, dimensiones, principios y medidas",
        ("I.8", "IV.5", "IV.9"),
        r"Esquema Nacional de Seguridad|\bENS\b|311/2022|categor[íi]a (b[áa]sica|media|alta)|"
        r"trazabilidad|autenticidad",
    ),
    (
        "ENI y Normas Técnicas de Interoperabilidad",
        ("I.8", "I.9"),
        r"Interoperabilidad|\bENI\b|\bNTI\b|4/2010",
    ),
    (
        "CCN-CERT, CCN-STIC y herramientas del CCN",
        ("I.8", "IV.5", "IV.9"),
        r"CCN|STIC|CERT|INES|PILAR|LUCIA|CLARA|MICROCLAUDIA|Centro Criptol",
    ),
    ("RD 203/2021 (Reglamento de actuación por medios electrónicos)", ("I.8", "I.9"), r"203/2021"),
    (
        "Servicios comunes: Cl@ve, PAGe, Carpeta, SIR, Notific@, @firma, Red SARA",
        ("I.9", "I.8"),
        r"Cl@ve|Punto de Acceso General|Carpeta Ciudadana|\bSIR\b|ORVE|Notific@|DEH|@firma|SARA|"
        r"GEISER|Representa|Habilit@|FACe|Plataforma de Intermediaci|DIR3",
    ),
    # Bloque II
    (
        "Sistemas de numeración y conversiones (binario, octal, hexadecimal)",
        ("II.1", "II.3"),
        r"binari|hexadecimal|octal|complemento a|base \d|\(2\)|\(16\)",
    ),
    (
        "Codificación de caracteres y unidades de información",
        ("II.1", "II.3"),
        r"ASCII|Unicode|UTF|EBCDIC|byte|KiB|MiB|GiB|kilobyte|bits?\b",
    ),
    (
        "CPU, memoria y arquitectura (caché, RAM, buses)",
        ("II.1",),
        r"CPU|procesador|cach[ée]|RAM|ROM|bus\b|registro|Von Neumann|ALU|n[úu]cleo",
    ),
    (
        "Interfaces y conectividad de periféricos (USB, HDMI, Thunderbolt, Bluetooth)",
        ("II.2",),
        r"USB|HDMI|DisplayPort|Thunderbolt|Bluetooth|SATA|PCI|NVMe|M\.2|DVI|VGA",
    ),
    (
        "Impresión, visualización y digitalización (ppp, resolución, tecnologías)",
        ("II.2",),
        r"impresor|tinta|l[áa]ser|ppp|dpi|ppm|resoluci|monitor|pantalla|esc[áa]ner|OLED|LCD|p[íi]xel",
    ),
    (
        "Almacenamiento (SSD, discos, ópticos, cintas)",
        ("II.2",),
        r"SSD|disco|HDD|Blu-?ray|DVD|cinta|LTO|flash|almacenamiento",
    ),
    (
        "Estructuras de datos (pilas, colas, árboles, grafos, hash)",
        ("II.3",),
        r"pila|cola|[áa]rbol|grafo|hash|lista|LIFO|FIFO|montículo|heap",
    ),
    (
        "Algoritmos de ordenación y búsqueda, complejidad",
        ("II.3",),
        r"ordenaci|quicksort|burbuja|mergesort|b[úu]squeda|complejidad|O\(|inserci[óo]n",
    ),
    (
        "Formatos de ficheros e información (imagen, audio, documentos)",
        ("II.3",),
        r"formato|JPEG|PNG|GIF|PDF|MP3|MP4|ODF|XML|JSON|CSV|extensi[óo]n|TIFF|SVG",
    ),
    (
        "Sistemas operativos: procesos, planificación, memoria e interbloqueo",
        ("II.4",),
        r"proceso|planificaci|hilo|thread|interbloqueo|sem[áa]foro|paginaci|memoria virtual|"
        r"round robin|kernel|n[úu]cleo",
    ),
    (
        "Comandos y sistema de ficheros de Linux/Unix",
        ("II.4", "IV.1"),
        r"\bls\b|chmod|chown|grep|\bps\b|kill|cron|sudo|\bcat\b|\bfind\b|/etc|bash|shell|"
        r"\bmount\b|systemctl|\btar\b|permisos|umask|Linux|Unix",
    ),
    (
        "Windows: administración, PowerShell, NTFS, registro, Active Directory",
        ("II.4", "IV.1", "IV.4"),
        r"Windows|PowerShell|NTFS|registro de Windows|regedit|Active Directory|GPO|directiva|cmd",
    ),
    ("Sistemas operativos móviles (Android, iOS)", ("II.4",), r"Android|iOS|m[óo]vil"),
    (
        "SGBD: ACID, transacciones, arquitectura ANSI/SPARC",
        ("II.5",),
        r"ACID|atomicidad|transacci|ANSI/SPARC|nivel (externo|conceptual|interno)|independencia|"
        r"diccionario",
    ),
    (
        "NoSQL (clave-valor, documentales, columnares, grafos) y CAP",
        ("II.5",),
        r"NoSQL|MongoDB|Cassandra|Redis|clave-valor|documental|CAP|grafos|Neo4j|BASE",
    ),
    (
        "IA, aprendizaje automático y BI (OLAP, almacenes de datos)",
        ("II.6", "II.3", "II.5", "III.1", "IV.2"),
        r"inteligencia artificial|aprendizaje autom|machine learning|red(es)? neuronal|OLAP|OLTP|"
        r"data warehouse|almac[ée]n de datos|data mart|cuadro de mando|miner[íi]a de datos|big data",
    ),
    # Bloque III
    (
        "Normalización y formas normales",
        ("III.1",),
        r"forma normal|normaliz|FNBC|Boyce|dependencia (funcional|transitiva|multivaluada)|\dFN",
    ),
    (
        "Modelo entidad-relación: cardinalidades, claves y entidades débiles",
        ("III.1",),
        r"entidad|cardinalidad|relaci[óo]n|clave (primaria|for[áa]nea|candidata|ajena)|d[ée]bil|atributo",
    ),
    (
        "Programación: tipos, operadores, recursividad, paso de parámetros",
        ("III.2",),
        r"recursi|par[áa]metro|referencia|valor|operador|bucle|tipo|variable|vector|array|funci[óo]n",
    ),
    (
        "SQL: SELECT, JOIN, GROUP BY / HAVING y subconsultas",
        ("III.3",),
        r"SELECT|JOIN|GROUP BY|HAVING|WHERE|UNION|subconsulta|ORDER BY|DISTINCT|EXISTS|LIKE",
    ),
    (
        "SQL: DDL, DCL, vistas, disparadores y procedimientos",
        ("III.3",),
        r"CREATE|ALTER|DROP|GRANT|REVOKE|VIEW|vista|TRIGGER|disparador|procedimiento|COMMIT|ROLLBACK|"
        r"DDL|DML|DCL|TRUNCATE|INSERT|UPDATE|DELETE",
    ),
    (
        "POO: herencia, polimorfismo, encapsulación, sobrecarga",
        ("III.4",),
        r"herencia|polimorfismo|encapsul|sobrecarga|sobrescrit|abstract|interfaz|clase|objeto|constructor",
    ),
    (
        "Patrones de diseño (GoF, MVC)",
        ("III.4", "III.5", "III.6", "III.7"),
        r"patr[óo]n|Singleton|Factory|Observer|Adapter|Decorator|Facade|Strategy|Proxy|MVC|"
        r"Composite|Builder|Prototype|Command|Iterator",
    ),
    (
        "UML: diagramas y relaciones",
        ("III.4", "III.9"),
        r"UML|diagrama|agregaci[óo]n|composici[óo]n|asociaci[óo]n|casos de uso|secuencia",
    ),
    (
        "Java EE / Jakarta EE (servlets, JSP/JSF, JPA, EJB, CDI)",
        ("III.5",),
        r"Java|Jakarta|servlet|JSP|JSF|JPA|EJB|CDI|JDBC|JNDI|Hibernate|Spring|\.war|\.jar|Maven",
    ),
    (
        ".NET (CLR, C#, ASP.NET, Entity Framework)",
        ("III.5",),
        r"\.NET|CLR|C#|ASP\.NET|Entity Framework|MSIL|CIL|Blazor|NuGet|LINQ|Visual Basic",
    ),
    (
        "Servicios web: SOAP, WSDL, REST, JSON, API",
        ("III.6", "III.7"),
        r"SOAP|WSDL|REST|UDDI|JSON|API|microservicio|gRPC|GraphQL|OpenAPI|swagger",
    ),
    (
        "Cliente/servidor y arquitecturas multicapa",
        ("III.6",),
        r"cliente|servidor|capa|middleware|n-capas|tres capas|multicapa",
    ),
    ("HTML, CSS y JavaScript", ("III.7",), r"HTML|CSS|JavaScript|DOM|etiqueta|<\w+|selector|ECMAScript"),
    ("XML y derivados (DTD, XSD, XSLT, XPath)", ("III.7",), r"XML|DTD|XSD|XSLT|XPath|XQuery|namespace"),
    (
        "Frameworks y técnicas web (AJAX, Angular, React, cookies)",
        ("III.7",),
        r"AJAX|Angular|React|Vue|jQuery|Node|cookie|framework|TypeScript|PWA|WebSocket",
    ),
    (
        "Accesibilidad: WCAG, niveles de conformidad, RD 1112/2018, UNE-EN 301549",
        ("III.8",),
        r"WCAG|accesib|1112/2018|301\s?549|AAA|perceptible|operable|comprensible|robust|"
        r"Observatorio|declaraci[óo]n de accesibilidad",
    ),
    ("Usabilidad y diseño universal", ("III.8",), r"usabilidad|Nielsen|heur[íi]stic|dise[ñn]o universal"),
    (
        "Seguridad en el desarrollo (OWASP, inyección, XSS)",
        ("III.8", "IV.9", "IV.5"),
        r"OWASP|inyecci[óo]n|XSS|cross-site|CSRF|SQL injection",
    ),
    (
        "Control de versiones (Git) y repositorios",
        ("III.9",),
        r"\bgit\b|Git|commit|merge|branch|rama|SVN|Subversion|repositorio|pull request|rebase|checkout",
    ),
    (
        "Metodologías: Métrica v3, ciclo de vida, ágiles (Scrum, Kanban, XP)",
        ("III.9",),
        r"M[ée]trica|ciclo de vida|cascada|espiral|Scrum|Kanban|XP|programaci[óo]n extrema|[áa]gil|"
        r"sprint|incremental|RUP|prototip",
    ),
    (
        "Pruebas e integración continua (CI/CD, Jenkins)",
        ("III.9",),
        r"prueba|test|integraci[óo]n continua|Jenkins|CI/CD|despliegue continuo|JUnit|TDD|SonarQube",
    ),
    # Bloque IV
    (
        "Administración Linux: usuarios, permisos, servicios y arranque",
        ("IV.1",),
        r"Linux|Unix|chmod|chown|usuario|permis|systemd|init|runlevel|cron|/etc|grupo|sudo|root",
    ),
    ("RAID", ("IV.2", "II.2"), r"RAID"),
    (
        "Copias de seguridad (completa, incremental, diferencial, 3-2-1)",
        ("IV.2",),
        r"copia|backup|incremental|diferencial|RPO|RTO|recuperaci[óo]n",
    ),
    (
        "Almacenamiento en red y virtualización (NAS, SAN, hipervisores)",
        ("IV.2",),
        r"NAS|SAN|iSCSI|Fibre Channel|virtualiza|hipervisor|VMware|Hyper-V|KVM|m[áa]quina virtual|VDI",
    ),
    (
        "Correo electrónico: SMTP, POP3, IMAP, MIME y seguridad (SPF, DKIM, DMARC)",
        ("IV.3", "IV.8"),
        r"SMTP|POP|IMAP|MIME|correo|MTA|MUA|MDA|SPF|DKIM|DMARC|S/MIME|buz[óo]n",
    ),
    (
        "Contenedores y microservicios (Docker, Kubernetes)",
        ("IV.3", "III.6"),
        r"Docker|Kubernetes|contenedor|microservicio|pod\b|imagen|orquestaci|Podman|OpenShift",
    ),
    ("Cloud computing (IaaS, PaaS, SaaS)", ("IV.3", "IV.2", "III.6"), r"nube|cloud|IaaS|PaaS|SaaS|AWS|Azure"),
    (
        "Gestión de red: SNMP, VLAN, DHCP, LDAP y monitorización",
        ("IV.4",),
        r"SNMP|VLAN|DHCP|LDAP|monitoriz|MIB|NetFlow|Nagios|syslog|802\.1Q|RMON|QoS",
    ),
    (
        "Criptografía: simétrica, asimétrica, hash y firma digital",
        ("IV.5", "IV.9", "I.6"),
        r"cifrado|criptogr|AES|RSA|DES|SHA|MD5|hash|clave (p[úu]blica|privada)|sim[ée]tric|asim[ée]tric|"
        r"firma digital|ECC|Diffie",
    ),
    (
        "Amenazas y malware (ransomware, phishing, DoS)",
        ("IV.5", "IV.9"),
        r"malware|ransomware|phishing|virus|troyano|gusano|DoS|DDoS|spoofing|ingenier[íi]a social|"
        r"botnet|keylogger|rootkit|spyware|APT",
    ),
    (
        "Seguridad física y CPD (SAI, TIER)",
        ("IV.5",),
        r"SAI|UPS|CPD|TIER|Tier|f[íi]sica|climatizaci|incendio|redundancia",
    ),
    (
        "Medios de transmisión (fibra, par trenzado, inalámbrico)",
        ("IV.6", "IV.10"),
        r"fibra|par trenzado|coaxial|Cat\s?\d|categor[íi]a \d|monomodo|multimodo|UTP|STP|FTP",
    ),
    (
        "Redes inalámbricas y móviles (Wi-Fi 802.11, 4G/5G)",
        ("IV.6", "IV.10", "IV.9"),
        r"Wi-?Fi|802\.11|WPA|inal[áa]mbric|5G|4G|LTE|GSM|UMTS|Bluetooth",
    ),
    (
        "Modelo OSI: capas y funciones",
        ("IV.7", "IV.6", "IV.10"),
        r"OSI|capa|nivel de (red|enlace|transporte|sesi|presentaci|aplicaci|f[íi]sico)",
    ),
    (
        "Direccionamiento IP, subredes, máscaras e IPv6",
        ("IV.7",),
        r"IPv4|IPv6|subred|m[áa]scara|CIDR|/\d\d\b|direcci[óo]n IP|broadcast|NAT|\d+\.\d+\.\d+\.\d+",
    ),
    ("TCP, UDP y puertos", ("IV.7", "IV.8", "IV.3", "IV.9"), r"TCP|UDP|puerto|handshake|SYN|ventana"),
    (
        "Protocolos de aplicación (DNS, HTTP y códigos, FTP, SSH)",
        ("IV.7", "IV.8"),
        r"DNS|HTTP|FTP|SSH|Telnet|c[óo]digo \d{3}|\b[1-5]\d\d\b|GET|POST|URL|URI",
    ),
    ("TLS/SSL y HTTPS", ("IV.8", "IV.9", "IV.5"), r"TLS|SSL|HTTPS|certificado"),
    (
        "Seguridad perimetral: cortafuegos, DMZ, IDS/IPS, proxy",
        ("IV.9",),
        r"cortafuegos|firewall|DMZ|IDS|IPS|proxy|WAF|bastion|SIEM|honeypot",
    ),
    ("VPN e IPsec", ("IV.9",), r"VPN|IPsec|IKE|\bAH\b|\bESP\b|t[úu]nel|L2TP|OpenVPN|WireGuard"),
    (
        "Redes locales: Ethernet 802.3, CSMA/CD, topologías y dispositivos",
        ("IV.10", "IV.6"),
        r"Ethernet|802\.3|CSMA|topolog|hub|concentrador|conmutador|switch|puente|bridge|router|"
        r"encaminador|token|anillo|bus|estrella|STP|spanning",
    ),
]

# Precedentes que justifican el ajuste por novedad: contenido que entró en el programa o en la
# normativa y la primera convocatoria en que pudo preguntarse. (concepto, regex, año de entrada,
# explicación del hito)
PRECEDENTS: list[tuple[str, str, int, str]] = [
    (
        "Igualdad LGTBI (Ley 4/2023)",
        r"LGTBI|4/2023",
        2024,
        "Se añadió al tema I.5 en el programa de la convocatoria 2024.",
    ),
    ("ENS de 2022 (RD 311/2022)", r"311/2022", 2023, "Nuevo ENS publicado en mayo de 2022."),
    (
        "Reglamento de actuación electrónica (RD 203/2021)",
        r"203/2021",
        2023,
        "Real Decreto de 30 de marzo de 2021.",
    ),
    ("Ley 6/2020 de servicios de confianza", r"6/2020", 2021, "Publicada en noviembre de 2020."),
    ("LOPDGDD (LO 3/2018)", r"3/2018|LOPDGDD", 2019, "Publicada en diciembre de 2018."),
    (
        "RGPD (aplicable desde 25/05/2018)",
        r"RGPD|2016/679|Reglamento General de Protecci",
        2018,
        "Aplicable desde mayo de 2018.",
    ),
    ("Leyes 39/2015 y 40/2015", r"39/2015|40/2015", 2016, "Publicadas en octubre de 2015."),
]

CHANGE_LABEL = {"nuevo": "nuevo", "ampliado": "ampliado"}


def topic_key(t: str) -> tuple[int, int]:
    b, n = t.split(".")
    return BLOCKS.index(b), int(n)


def load_banks() -> list[dict]:
    banks = []
    for p in sorted(OFICIALES.glob("*.json")):
        banks.append(json.loads(p.read_text(encoding="utf-8")))
    return banks


def iter_q(bank: dict):
    for s in bank["sections"]:
        for q in s["questions"] + (s.get("reserve") or []):
            yield s, q


def weight(bank: dict) -> float:
    return YEAR_WEIGHT[bank["year"]] * ACCESS_WEIGHT[bank["access"]]


def fmt(x: float, nd: int = 1) -> str:
    return f"{x:.{nd}f}".replace(".", ",")


def pct(x: float, nd: int = 1) -> str:
    return fmt(100 * x, nd) + " %"


def analyse() -> dict:
    temario = json.loads((DATA / "meta" / "temario.json").read_text(encoding="utf-8"))
    topics = {t["id"]: t for b in temario["blocks"] for t in b["topics"]}
    order = sorted(topics, key=topic_key)
    changes = {c["topic"]: c for c in temario["previous"]["changes"] if c["kind"] in CHANGE_LABEL}
    theory = json.loads((DATA / "teoria" / "index.json").read_text(encoding="utf-8"))
    minutes = {t["topic"]: t["reading_minutes"] for t in theory["topics"]}
    banks = load_banks()
    years = sorted({b["year"] for b in banks})

    total = Counter()
    recent = Counter()
    by_year: dict[str, Counter] = defaultdict(Counter)
    # Cuotas ponderadas: cada examen aporta la fracción de sus preguntas de cada tema.
    p1_share = defaultdict(float)
    p1_w = 0.0
    case_share = {"III": defaultdict(float), "IV": defaultdict(float)}
    case_w = {"III": 0.0, "IV": 0.0}
    for b in banks:
        w = weight(b)
        p1: Counter = Counter()
        cases = {"III": Counter(), "IV": Counter()}
        for s, q in iter_q(b):
            t = q["topic"]
            total[t] += 1
            by_year[t][b["year"]] += 1
            if b["year"] in RECENT:
                recent[t] += 1
            if s["kind"] == "theory":
                # 2015-2016: bloque III o IV a elegir en la 1.ª parte; cada alternativa vale media.
                p1[t] += 0.5 if s.get("block") else 1
            elif s.get("block") in cases:
                cases[s["block"]][t] += 1
        n1 = sum(p1.values())
        if n1:
            p1_w += w
            for t, n in p1.items():
                p1_share[t] += w * n / n1
        for blk, c in cases.items():
            nc = sum(c.values())
            if nc:
                case_w[blk] += w
                for t, n in c.items():
                    case_share[blk][t] += w * n / nc
    hist_p1 = {t: PART1_QUESTIONS * p1_share[t] / p1_w for t in order}

    # Ajuste del programa 2026: el II.6 nuevo recibe la media de su bloque (con un mínimo) y los
    # ampliados se multiplican por AMPLIADO_FACTOR; después se reescala a 80 preguntas.
    adj = dict(hist_p1)
    block_ii = [t for t in order if t.startswith("II.") and t in hist_p1 and hist_p1[t] > 0]
    for t, c in changes.items():
        if c["kind"] == "nuevo":
            adj[t] = max(NEW_TOPIC_MIN, sum(hist_p1[x] for x in block_ii) / len(block_ii))
        elif c["kind"] == "ampliado":
            adj[t] = hist_p1[t] * AMPLIADO_FACTOR
    scale = PART1_QUESTIONS / sum(adj.values())
    exp_p1 = {t: adj[t] * scale for t in order}

    # Supuesto: CASE_QUESTIONS - CASE_BLOCK_II del bloque dominante según el histórico de sus
    # supuestos, y CASE_BLOCK_II del bloque II según el peso de cada tema del II en la 1.ª parte.
    ii_total = sum(exp_p1[t] for t in order if t.startswith("II."))
    exp_case = {}
    for blk in ("III", "IV"):
        dom = {t: (CASE_QUESTIONS - CASE_BLOCK_II) * case_share[blk][t] / case_w[blk] for t in order}
        own = {t: v for t, v in dom.items() if t.startswith(blk + ".")}
        # Las pocas preguntas de supuesto clasificadas en otro bloque se reparten en el dominante.
        k = (CASE_QUESTIONS - CASE_BLOCK_II) / sum(own.values())
        exp_case[blk] = {t: own.get(t, 0.0) * k for t in order}
        for t in order:
            if t.startswith("II."):
                exp_case[blk][t] = CASE_BLOCK_II * exp_p1[t] / ii_total
        # El nuevo II.6 es el candidato natural del bloque II en los supuestos (datos, IA, BI).
    case_avg = {t: (exp_case["III"][t] + exp_case["IV"][t]) / 2 for t in order}
    exam_total = {t: exp_p1[t] + case_avg[t] for t in order}

    rows = []
    for t in order:
        lam = exp_p1[t]
        p1_any = 1 - math.exp(-lam)
        level = "alta" if lam >= 3 else "media" if lam >= 1.5 else "baja"
        mins = minutes.get(t, 40)
        yield_h = exam_total[t] / (mins / 60)
        rows.append(
            {
                "topic": t,
                "block": t.split(".")[0],
                "title": topics[t]["title"],
                "total": total[t],
                "recent": recent[t],
                "by_year": {str(y): by_year[t][y] for y in years},
                "hist_p1": hist_p1[t],
                "exp_p1": lam,
                "exp_case_iii": exp_case["III"][t],
                "exp_case_iv": exp_case["IV"][t],
                "exam": exam_total[t],
                "share": exam_total[t] / (PART1_QUESTIONS + CASE_QUESTIONS),
                "p_any": p1_any,
                "p_two": 1 - math.exp(-lam) * (1 + lam),
                "level": level,
                "change": changes.get(t, {}).get("kind"),
                "change_note": changes.get(t, {}).get("note"),
                "minutes": mins,
                "yield": yield_h,
            }
        )

    # Prioridad de estudio: media de dos rangos (preguntas esperadas en el ejercicio completo y
    # rendimiento por hora de lectura), en quintiles; el tema nuevo sube un punto y los ampliados
    # tienen al menos prioridad 3.
    def ranks(key: str) -> dict[str, float]:
        srt = sorted(rows, key=lambda r: r[key])
        return {r["topic"]: i / (len(srt) - 1) for i, r in enumerate(srt)}

    r_exam, r_yield = ranks("exam"), ranks("yield")
    for r in rows:
        r["score"] = 0.6 * r_exam[r["topic"]] + 0.4 * r_yield[r["topic"]]
    srt = sorted(rows, key=lambda r: (-r["score"], topic_key(r["topic"])))
    n = len(srt)
    for i, r in enumerate(srt):
        prio = 5 - min(4, i * 5 // n)
        if r["change"] == "nuevo":
            prio = min(5, prio + 1)
        elif r["change"] == "ampliado":
            prio = max(3, prio)
        r["priority"] = prio
    # Orden de estudio: por rendimiento (preguntas esperadas por hora de lectura).
    for i, r in enumerate(sorted(rows, key=lambda r: (-r["yield"], topic_key(r["topic"])))):
        r["rank"] = i + 1
    for r in rows:
        r["why"] = justification(r)

    # Conceptos.
    recent_ids = set(RECENT_LIBRE)
    concepts = []
    for name, tps, rx in CONCEPTS:
        cre = re.compile(rx, re.IGNORECASE)
        tot = rec = 0
        wsum = 0.0
        present = set()
        banks_hit = set()
        for b in banks:
            for _s, q in iter_q(b):
                if q["topic"] not in tps:
                    continue
                txt = q["text"] + " \n " + " \n ".join(q["options"])
                if cre.search(txt):
                    tot += 1
                    wsum += weight(b)
                    banks_hit.add(b["id"])
                    if b["year"] in RECENT:
                        rec += 1
                    if b["id"] in recent_ids:
                        present.add(b["id"])
        concepts.append(
            {
                "name": name,
                "topics": list(tps),
                "total": tot,
                "recent": rec,
                "banks": len(banks_hit),
                "present": len(present),
                "weighted": wsum,
            }
        )
    concepts.sort(key=lambda c: (-c["weighted"], c["name"]))

    precedents = []
    for name, rx, start, note in PRECEDENTS:
        cre = re.compile(rx, re.IGNORECASE)
        yc = Counter()
        for b in banks:
            for _s, q in iter_q(b):
                if cre.search(q["text"] + " " + " ".join(q["options"])):
                    yc[b["year"]] += 1
        first = min(yc) if yc else None
        precedents.append(
            {"name": name, "start": start, "note": note, "by_year": dict(sorted(yc.items())), "first": first}
        )

    blocks = {}
    for blk in BLOCKS:
        rs = [r for r in rows if r["block"] == blk]
        blocks[blk] = {
            "total": sum(r["total"] for r in rs),
            "recent": sum(r["recent"] for r in rs),
            "hist_p1": sum(r["hist_p1"] for r in rs),
            "exp_p1": sum(r["exp_p1"] for r in rs),
            "exam": sum(r["exam"] for r in rs),
        }
    nq = sum(total.values())
    return {
        "rows": rows,
        "concepts": concepts,
        "precedents": precedents,
        "blocks": blocks,
        "years": years,
        "banks": banks,
        "nq": nq,
        "temario": temario,
    }


def justification(r: dict) -> str:
    parts = [
        f"≈{fmt(r['exam'])} preguntas esperadas en el ejercicio ({pct(r['share'])})",
        f"{fmt(r['yield'], 2)} por hora de lectura",
    ]
    if r["change"] == "nuevo":
        n = r["total"]
        hist = (
            "sin histórico"
            if not n
            else "una sola pregunta antigua reclasificada"
            if n == 1
            else f"{n} preguntas antiguas reclasificadas"
        )
        parts.append(f"tema nuevo en 2026 ({hist}): se le supone al menos la media de su bloque")
    elif r["change"] == "ampliado":
        parts.append("ampliado en 2026: lo nuevo suele preguntarse el primer año")
    if r["recent"] and r["total"]:
        parts.append(f"{r['recent']} de sus {r['total']} preguntas oficiales son de 2023-2025")
    return "; ".join(parts) + "."


def build_json(a: dict) -> dict:
    topics = []
    for r in a["rows"]:
        topics.append(
            {
                "topic": r["topic"],
                "block": r["block"],
                "title": r["title"],
                "official_questions": {
                    "total": r["total"],
                    "recent_2023_2025": r["recent"],
                    "by_year": r["by_year"],
                },
                "exam_share_pct": round(100 * r["share"], 1),
                "expected_questions_2027": {
                    "part1": round(r["exp_p1"], 2),
                    "case_ii_iii": round(r["exp_case_iii"], 2),
                    "case_ii_iv": round(r["exp_case_iv"], 2),
                    "exercise": round(r["exam"], 2),
                },
                "probability_2027": {"level": r["level"], "value": round(r["p_any"], 3)},
                "change_2026": r["change"],
                "change_note": r["change_note"],
                "effort_minutes": r["minutes"],
                "yield_per_hour": round(r["yield"], 3),
                "study_priority": r["priority"],
                "yield_rank": r["rank"],
                "justification": r["why"],
            }
        )
    return {
        "schema_version": 1,
        "convocatoria": a["temario"]["convocatoria"],
        "generated_by": "tools/qa/prediccion_2027.py",
        "reviewed": REVIEWED,
        "official": False,
        "note": (
            "Estimación no oficial de OpoTAI a partir de los exámenes oficiales de 2015 a 2025 "
            f"({a['nq']} preguntas). probability_2027.value es la probabilidad de que salga al menos "
            "una pregunta del tema en la 1.ª parte (modelo de Poisson con las preguntas esperadas); "
            "level: alta ≥ 3 preguntas esperadas, media ≥ 1,5, baja < 1,5. study_priority: 5 = "
            "máxima. Método y límites en docs/datos/prediccion-2027.md."
        ),
        "method": {
            "year_weight": {str(k): v for k, v in YEAR_WEIGHT.items()},
            "access_weight": ACCESS_WEIGHT,
            "part1_questions": PART1_QUESTIONS,
            "case_questions": CASE_QUESTIONS,
            "case_block_ii_hypothesis": CASE_BLOCK_II,
            "ampliado_factor": AMPLIADO_FACTOR,
            "new_topic_min": NEW_TOPIC_MIN,
            "effort": "minutos de lectura del tema en data/teoria/index.json",
        },
        "topics": topics,
    }


def bank_table() -> tuple[list[str], Counter]:
    if not PROBABLES.exists():
        return [], Counter()
    bank = json.loads(PROBABLES.read_text(encoding="utf-8"))
    per = Counter()
    for s in bank["sections"]:
        for q in s["questions"] + (s.get("reserve") or []):
            per[q["topic"]] += 1
    return [], per


def build_md(a: dict) -> str:
    rows = a["rows"]
    by = {r["topic"]: r for r in rows}
    years = a["years"]
    nbanks = len(a["banks"])
    L: list[str] = []
    w = L.append
    w("# Predicción del examen TAI 2027 (no oficial)")
    w("")
    w("> Proyecto **OpoTAI** · autor: **Eric Valls Gramunt**. Fichero generado por")
    w("> `tools/qa/prediccion_2027.py` (no editar a mano; `--check` comprueba que está al día).")
    w(f"> Fecha de revisión: {REVIEWED[8:10]}/{REVIEWED[5:7]}/{REVIEWED[:4]}. Datos por tema en")
    w("> [`data/meta/prioridad-temas.json`](../../data/meta/prioridad-temas.json).")
    w("")
    w("**Nadie conoce las preguntas del examen de 2027.** Esto es una predicción estadística y")
    w("transparente: mide qué temas y conceptos ha preguntado más el tribunal, sobre todo en las")
    w("tres últimas convocatorias, y lo cruza con el programa de la convocatoria 2026")
    w("(BOE-A-2026-24839, 34 temas). Sirve para **ordenar el estudio**, no para dejar temas sin")
    w("estudiar: cualquier tema del programa puede salir.")
    w("")
    w("## 1. Datos y método")
    w("")
    w(f"- **Fuente**: los {nbanks} bancos oficiales de `data/banks/oficiales/` (16 exámenes de 2015")
    w(f"  a 2025 de ingreso libre y promoción interna, {a['nq']} preguntas con su reserva), cada una")
    w("  clasificada en un tema del programa de 2025 (`topic`). El programa de 2026 conserva todos")
    w("  los identificadores y añade el II.6.")
    w(
        "- **Peso de cada examen**: "
        + ", ".join(f"{y}: ×{fmt(v)}" for y, v in YEAR_WEIGHT.items())
        + ". Promoción interna cuenta la mitad (otro programa y menos preguntas). Así las tres"
    )
    w("  últimas convocatorias (2023, 2024 y 2025, con el formato actual de 80 + 20) pesan más.")
    w("- **Cuota de cada tema**: en cada examen se calcula qué fracción de sus preguntas de la 1.ª")
    w("  parte es de cada tema; la media ponderada de esas fracciones, por 80, da las **preguntas")
    w("  esperadas en la 1.ª parte**. En el supuesto se hace igual con los supuestos del bloque III")
    w("  y del IV.")
    w("- **Supuesto de 2027**: combina el bloque II con el III o con el IV. El BOE no fija el")
    w(f"  reparto; la hipótesis es {CASE_BLOCK_II} de 20 preguntas del bloque II (repartidas como en la")
    w(f"  1.ª parte) y {CASE_QUESTIONS - CASE_BLOCK_II} del bloque dominante (como en sus supuestos")
    w("  históricos). El «ejercicio» suma la 1.ª parte y la media de los dos supuestos.")
    w("- **Temas nuevos y ampliados** (justificación en el §4): el II.6 recibe la media de los")
    w(f"  temas del bloque II, con un mínimo de {fmt(NEW_TOPIC_MIN)} preguntas; los ampliados (I.7,")
    w(f"  I.8, II.2, III.9 y IV.3) se multiplican por {fmt(AMPLIADO_FACTOR, 2)}. Después todo se")
    w("  reescala para que la 1.ª parte siga sumando 80.")
    w("- **Probabilidad**: la de que salga al menos una pregunta del tema en la 1.ª parte, con un")
    w("  modelo de Poisson (1 − e^−λ, siendo λ las preguntas esperadas). Nivel **alta** si λ ≥ 3,")
    w("  **media** si λ ≥ 1,5 y **baja** si es menor.")
    w("- **Conceptos recurrentes**: agrupaciones de palabras clave buscadas en el enunciado y las")
    w("  opciones de las preguntas de los temas indicados. Una pregunta puede contar en varios")
    w("  conceptos. «Presencia» = en cuántos de los 4 últimos exámenes de ingreso libre (2023,")
    w("  2024, 2025 y 2025 extraordinario) aparece.")
    w("")
    w("### Límites (léelos)")
    w("")
    w("- El tribunal cambia, y con él el estilo. Un tema con pocas preguntas puede tener muchas un")
    w("  año (el IV.1 pasó de 1 pregunta en 2023 a 17 en 2025).")
    w("- Las palabras clave son aproximadas: cuentan menciones, no la dificultad, y alguna pregunta")
    w("  cae en un concepto vecino. Los conteos sirven para comparar, no como cifras exactas.")
    w("- La clasificación por tema de las preguntas antiguas es de OpoTAI; en los exámenes de 2015")
    w("  y 2016 el programa y el formato eran distintos (por eso pesan menos).")
    w("- El reparto del supuesto entre el bloque II y el III/IV es una hipótesis: el BOE no lo fija.")
    w("- El esfuerzo de estudio se aproxima con los minutos de lectura del tema en OpoTAI; un tema")
    w("  normativo exige más memoria por página que uno técnico que ya se domina.")
    w("")
    # Tabla por bloque
    w("## 2. Preguntas por bloque")
    w("")
    w(
        "| Bloque | Oficiales (total) | 2023-2025 | 1.ª parte histórica (de 80) | 1.ª parte 2027 (de 80) "
        "| Ejercicio 2027 (de 100) |"
    )
    w("|---|---:|---:|---:|---:|---:|")
    for blk, v in a["blocks"].items():
        w(
            f"| {blk} | {v['total']} | {v['recent']} | {fmt(v['hist_p1'])} | {fmt(v['exp_p1'])} "
            f"| {fmt(v['exam'])} |"
        )
    w("")
    # Tabla por tema
    w("## 3. Probabilidad por tema (programa 2026)")
    w("")
    w("«Esperadas» son preguntas esperadas; «Prob.» es la probabilidad de al menos una en la 1.ª")
    w("parte; «Prio.» la prioridad de estudio (5 = máxima, §6).")
    w("")
    w(
        "| Tema | Cambio 2026 | Oficiales | 2023-2025 | Esperadas 1.ª parte | Supuesto II+III "
        "| Supuesto II+IV | % del ejercicio | Prob. | Nivel | Prio. |"
    )
    w("|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|")
    for r in rows:
        ch = r["change"] or "—"
        w(
            f"| {r['topic']} | {ch} | {r['total']} | {r['recent']} | {fmt(r['exp_p1'])} | "
            f"{fmt(r['exp_case_iii'])} | {fmt(r['exp_case_iv'])} | {pct(r['share'])} | "
            f"{pct(r['p_any'], 0)} | {r['level']} | {r['priority']} |"
        )
    w("")
    w("### Preguntas oficiales por tema y año")
    w("")
    w("| Tema | " + " | ".join(str(y) for y in years) + " | Total |")
    w("|---|" + "---:|" * (len(years) + 1))
    for r in rows:
        w(f"| {r['topic']} | " + " | ".join(str(r["by_year"][str(y)]) for y in years) + f" | {r['total']} |")
    w("")
    w("Los años agrupan ingreso libre y promoción interna (2025 incluye el ordinario y el")
    for r in (r for r in rows if r["change"] == "nuevo"):
        if r["total"]:
            what = (
                "su única pregunta es antigua y se reclasificó"
                if r["total"] == 1
                else "sus preguntas son antiguas reclasificadas"
            )
            w(f"extraordinario de ingreso libre). El {r['topic']} es nuevo: {what} en él, así que su")
            w("previsión no sale de su histórico, sino del ajuste del §1.")
        else:
            w(f"extraordinario de ingreso libre). El {r['topic']} no tiene histórico porque es nuevo.")
    w("")
    # Precedentes
    w("## 4. ¿Sale lo nuevo el primer año? El histórico dice que sí")
    w("")
    w("Contenido que entró en el programa o en la normativa y preguntas oficiales que lo citan")
    w("expresamente, por año:")
    w("")
    w("| Novedad | Entrada | Preguntas por año | Primer examen que lo pregunta |")
    w("|---|---|---|---|")
    for p in a["precedents"]:
        ys = ", ".join(f"{y}: {n}" for y, n in p["by_year"].items()) or "—"
        w(f"| {p['name']} | {p['note']} | {ys} | {p['first'] or '—'} |")
    w("")
    w("Los años son los de la convocatoria (la de 2025 se examinó en 2026). En casi todos los casos")
    w("la novedad se preguntó en la **primera o la segunda convocatoria** posterior (el RD 203/2021,")
    w("en la tercera) y, una vez dentro, se siguió preguntando. Por eso se da más peso a los temas")
    w("ampliados y un mínimo de preguntas al II.6. Además, el formato nuevo del supuesto (bloque II")
    w("con el III o el IV) hace del II.6 (datos, IA e inteligencia de negocio) un candidato natural")
    w("para el supuesto. El banco experimental de OpoTAI (`opotai-experimental-2027`) cubre a fondo estas")
    w("novedades; el de preguntas probables (`opotai-probables-2027`) se centra en lo clásico.")
    w("")
    # Conceptos
    w("## 5. Conceptos más probables")
    w("")
    w("Ordenados por frecuencia ponderada (el mismo peso por año que los temas). «Presencia» es en")
    w("cuántos de los 4 últimos exámenes de ingreso libre ha salido.")
    w("")
    w(
        "| # | Concepto | Temas | Preguntas (total) | 2023-2025 | Exámenes con él (de 17) | Presencia (de 4) "
        "| Frecuencia ponderada |"
    )
    w("|---:|---|---|---:|---:|---:|---:|---:|")
    for i, c in enumerate(a["concepts"], start=1):
        w(
            f"| {i} | {c['name']} | {', '.join(c['topics'])} | {c['total']} | {c['recent']} | "
            f"{c['banks']} | {c['present']} | {fmt(c['weighted'])} |"
        )
    w("")
    top = [c for c in a["concepts"] if c["present"] == 4][:15]
    w(
        "**Los imprescindibles** (han salido en los 4 últimos exámenes de ingreso libre): "
        + "; ".join(c["name"] for c in top)
        + "."
    )
    w("")
    # Plan de estudio
    w("## 6. Plan de estudio recomendado")
    w("")
    w("La prioridad (1-5) combina las preguntas esperadas en el ejercicio completo (60 %) y el")
    w("**rendimiento**: preguntas esperadas por hora de lectura del tema en OpoTAI (40 %). Se reparte")
    w("en quintiles (los 7 primeros temas, prioridad 5; los 6 últimos, 1); el tema nuevo sube un")
    w("punto y los ampliados tienen al menos prioridad 3 (lo nuevo se pregunta el primer año, §4).")
    w("La tabla ordena los temas por **rendimiento** (preguntas que rinde cada hora de estudio), de")
    w("más a menos:")
    w("")
    w("| Orden | Tema | Prio. | Esperadas (ejercicio) | Lectura (min) | Preguntas por hora | Por qué |")
    w("|---:|---|---:|---:|---:|---:|---|")
    for r in sorted(rows, key=lambda r: r["rank"]):
        w(
            f"| {r['rank']} | {r['topic']} | {r['priority']} | {fmt(r['exam'])} | {r['minutes']} | "
            f"{fmt(r['yield'], 2)} | {r['why']} |"
        )
    w("")
    by_prio = sorted(rows, key=lambda r: (-r["score"], topic_key(r["topic"])))
    p5 = [r["topic"] for r in by_prio if r["priority"] == 5]
    p1 = [r["topic"] for r in by_prio if r["priority"] <= 2]
    bt = a["blocks"]
    w("### Reglas prácticas")
    w("")
    w(f"1. **Primero, prioridad 5** ({', '.join(p5)}):")
    w("   concentran el grueso de las preguntas y se aprenden rápido. Repásalos cada semana con test.")
    iii_iv = fmt(bt["III"]["exam"] + bt["IV"]["exam"], 0)
    w(f"2. **Los bloques III y IV deciden el aprobado**: suman ≈{iii_iv} de las 100 preguntas del")
    w("   ejercicio (1.ª parte más supuesto). Elige pronto el supuesto (II+III o II+IV) y profundiza")
    w("   en su bloque.")
    w("3. **El bloque II ya no es solo de la 1.ª parte**: con el formato de 2026 también entra en el")
    w("   supuesto. Domina el II.6 nuevo y lo clásico del II (SO, estructuras de datos, SGBD).")
    w(f"4. **El bloque I es memoria y rinde poco por hora** (≈{fmt(bt['I']['exam'], 0)} preguntas):")
    w("   no lo abandones (un fallo del I resta lo mismo que uno del IV), pero estúdialo con")
    w("   esquemas de plazos, órganos y artículos, y deja para el final lo que menos sale.")
    w("5. **Lo nuevo o ampliado, al menos una vuelta completa**: el histórico (§4) dice que se")
    w("   pregunta el primer año. Practica con el banco experimental 2027.")
    w(f"6. **Prioridad 1-2** ({', '.join(p1)}):")
    w("   una lectura y test de repaso; no dejes ninguno sin ver, pero no inviertas ahí las primeras")
    w("   semanas.")
    w("7. **Repasa con el banco de preguntas probables 2027 y con los exámenes oficiales**: los")
    w("   conceptos del §5 que salen en los 4 últimos exámenes son los que más se repiten.")
    w("")
    _, per = bank_table()
    if per:
        w("## 7. Reparto del banco «Preguntas probables 2027»")
        w("")
        w("El banco `opotai-probables-2027` (no oficial) reparte sus preguntas en proporción a las")
        w("preguntas esperadas en el ejercicio, con más peso en los temas clásicos más preguntados;")
        w("las novedades de 2026 están sobre todo en el banco experimental.")
        w("")
        w("| Tema | Esperadas (ejercicio) | Preguntas en el banco |")
        w("|---|---:|---:|")
        for r in rows:
            w(f"| {r['topic']} | {fmt(by[r['topic']]['exam'])} | {per.get(r['topic'], 0)} |")
        w(f"| **Total** | {fmt(sum(r['exam'] for r in rows), 0)} | {sum(per.values())} |")
        w("")
    return "\n".join(L) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="no escribe; falla si la salida cambiaría")
    args = ap.parse_args()
    a = analyse()
    md = build_md(a)
    js = json.dumps(build_json(a), ensure_ascii=False, indent=2) + "\n"
    outs = [(OUT_MD, md), (OUT_JSON, js)]
    if args.check:
        bad = [p for p, txt in outs if not p.exists() or p.read_text(encoding="utf-8") != txt]
        for p in bad:
            print(f"{p.relative_to(ROOT)} no está al día: ejecuta qa/prediccion_2027.py", file=sys.stderr)
        return 1 if bad else 0
    for p, txt in outs:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(txt, encoding="utf-8")
        print(f"escrito {p.relative_to(ROOT)}")
    top = sorted(a["rows"], key=lambda r: -r["score"])[:10]
    print("top 10:", ", ".join(f"{r['topic']} ({fmt(r['exam'])})" for r in top))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
