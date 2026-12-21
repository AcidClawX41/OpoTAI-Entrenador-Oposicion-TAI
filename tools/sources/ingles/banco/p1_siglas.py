# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""1.ª parte · Siglas y acrónimos (10 preguntas). Autor: Eric Valls Gramunt."""

from banco.comun import q

QUESTIONS = [
    q(
        "siglas",
        "What does **UPS** stand for in a data centre?",
        ("Uninterruptible Power Supply", "Correcta: en español se llama SAI (sistema de alimentación ininterrumpida)."),
        [
            ("Universal Port Switch", "No existe con ese sentido; un *switch* es un conmutador de red."),
            ("Unified Processing System", "No es una sigla estándar de CPD."),
            ("User Permission Service", "No es una sigla estándar; los permisos son *permissions*."),
        ],
        "**UPS** = *Uninterruptible Power Supply*, el **SAI**. Fíjate en que la sigla cambia en español (como SLA → ANS u OS → SO).",
        tags=("hardware",),
    ),
    q(
        "siglas",
        "In ITIL, an **SLA** is:",
        ("an agreement with a customer that sets the service targets", "Correcta: *Service Level Agreement*, el acuerdo de nivel de servicio (ANS)."),
        [
            ("an internal agreement between two teams of the same provider", "Ese es el OLA (*Operational Level Agreement*)."),
            ("a contract with an external supplier that supports the service", "Ese es el contrato de soporte (*underpinning contract*)."),
            ("a list of all the services offered to customers", "Es el catálogo de servicios (*service catalogue*)."),
        ],
        "**SLA** = *Service Level Agreement*, **acuerdo de nivel de servicio** entre el proveedor y el cliente. El **OLA** es interno (entre equipos del proveedor) y el *underpinning contract*, con un proveedor externo.",
        tags=("itil", "servicio"),
    ),
    q(
        "siglas",
        "**RTO** and **RPO** are used in disaster recovery planning. **RPO** refers to:",
        ("the maximum data loss, measured in time", "Correcta: *Recovery Point Objective*, el punto de recuperación objetivo."),
        [
            ("the maximum time allowed to restore the service", "Eso es el RTO (*Recovery Time Objective*)."),
            ("the average time between two failures", "Eso es el MTBF (*Mean Time Between Failures*)."),
            ("the average time needed to repair a component", "Eso es el MTTR (*Mean Time To Repair*)."),
        ],
        "**RPO** (*Recovery Point Objective*): cuántos datos, medidos en tiempo, se pueden perder (p. ej., 4 horas → copias al menos cada 4 horas). **RTO** (*Recovery Time Objective*): en cuánto tiempo hay que recuperar el servicio.",
        tags=("sistemas", "continuidad"),
    ),
    q(
        "siglas",
        "**MFA** stands for:",
        ("Multi-Factor Authentication", "Correcta: autenticación con dos o más factores (algo que sabes, que tienes o que eres)."),
        [
            ("Master File Access", "No es una sigla estándar."),
            ("Managed Firewall Appliance", "No es el significado de MFA."),
            ("Multiple Folder Archive", "No es una sigla estándar."),
        ],
        "**MFA** = *Multi-Factor Authentication*, **autenticación multifactor**: combina factores de conocimiento (contraseña), posesión (móvil, token) e inherencia (biometría).",
        tags=("ciberseguridad",),
    ),
    q(
        "siglas",
        "Which acronym describes a system that **detects and blocks** attacks automatically?",
        ("IPS", "Correcta: *Intrusion Prevention System*, que además de detectar, bloquea."),
        [
            ("IDS", "El IDS (*Intrusion Detection System*) solo detecta y alerta; no bloquea."),
            ("ISP", "El ISP es el proveedor de acceso a Internet (*Internet Service Provider*)."),
            ("SSO", "El SSO es el inicio de sesión único (*Single Sign-On*)."),
        ],
        "**IPS** = *Intrusion Prevention System*: detecta **y bloquea** (está en línea con el tráfico). **IDS** = *Intrusion Detection System*: solo detecta y avisa.",
        tags=("ciberseguridad",),
    ),
    q(
        "siglas",
        "**SaaS** is a cloud model in which:",
        ("the provider delivers a complete application that users access, usually through a browser", "Correcta: *Software as a Service*; el cliente solo usa la aplicación."),
        [
            ("the provider delivers virtual machines, storage and networks that the customer manages", "Eso es IaaS (*Infrastructure as a Service*)."),
            ("the provider delivers a platform to develop and deploy the customer's own applications", "Eso es PaaS (*Platform as a Service*)."),
            ("the customer installs and runs the software in its own data centre", "Eso es una instalación local (*on-premises*), no un modelo de nube."),
        ],
        "**SaaS** (*Software as a Service*): el proveedor gestiona todo y el cliente usa la aplicación (correo web, ofimática en línea). **PaaS**: plataforma para desplegar aplicaciones propias. **IaaS**: máquinas, almacenamiento y redes que gestiona el cliente.",
        tags=("cloud",),
    ),
    q(
        "siglas",
        "In an e-mail, **ETA** means:",
        ("estimated time of arrival", "Correcta: en soporte se usa como hora estimada de resolución."),
        [
            ("end of technical assistance", "No es el significado de ETA."),
            ("error tracking application", "No es una sigla estándar."),
            ("extended test approval", "No es una sigla estándar."),
        ],
        "**ETA** = *Estimated Time of Arrival*; en soporte se usa como **hora estimada** de llegada o de resolución: *What is the ETA for the fix?* → «¿Para cuándo se espera la solución?».",
        tags=("servicio", "correo"),
    ),
    q(
        "siglas",
        "In a technical document, **«TBD»** means:",
        ("to be determined", "Correcta: dato pendiente de decidir."),
        [
            ("to be deleted", "No es el significado habitual de TBD."),
            ("tested before deployment", "No es una sigla estándar."),
            ("technical baseline document", "No es una sigla estándar."),
        ],
        "**TBD** = *To Be Determined* (o *decided*): **por determinar**. Parecidas: **TBC** (*to be confirmed*, por confirmar) y **N/A** (*not applicable*, no aplica).",
        tags=("documentacion",),
    ),
    q(
        "siglas",
        "**DBMS** is translated into Spanish as:",
        ("SGBD (sistema gestor de bases de datos)", "Correcta: *Database Management System*; la sigla cambia de orden en español."),
        [
            ("BDMS (base de datos del sistema)", "No existe; además, *management* se ha perdido."),
            ("SBD (servidor de bases de datos)", "Un servidor de bases de datos es un *database server*."),
            ("DMS (sistema de gestión documental)", "Un DMS es un *Document Management System*, otra cosa."),
        ],
        "**DBMS** = *Database Management System* = **SGBD**. Al traducir siglas, el orden cambia porque el adjetivo va detrás en español.",
        tags=("bases-de-datos",),
    ),
    q(
        "siglas",
        "Which of the following is a protocol that **automatically assigns IP addresses** to hosts?",
        ("DHCP", "Correcta: *Dynamic Host Configuration Protocol*."),
        [
            ("DNS", "El DNS (*Domain Name System*) traduce nombres en direcciones, no las asigna."),
            ("SNMP", "El SNMP (*Simple Network Management Protocol*) sirve para gestionar y monitorizar equipos."),
            ("NTP", "El NTP (*Network Time Protocol*) sincroniza la hora."),
        ],
        "**DHCP** (*Dynamic Host Configuration Protocol*) concede (*leases*) direcciones IP, máscara, puerta de enlace y servidores DNS a los equipos.",
        tags=("redes",),
    ),
]
