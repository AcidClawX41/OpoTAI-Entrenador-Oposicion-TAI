# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Texto 5 · Extracto de una política TIC de acceso remoto (5 preguntas). Autor: Eric Valls Gramunt."""

from banco.comun import q

STATEMENT = """*Texto de elaboración propia, no oficial. La organización es ficticia. Las palabras en mayúsculas siguen el sentido de la RFC 2119.*

**Lea este extracto de la política de acceso remoto de una organización y conteste a las preguntas.**

> **Remote Access Policy (extract)**
>
> **3.1** Remote access to internal systems SHALL be provided only through the corporate VPN. Multi-factor authentication is REQUIRED for every VPN connection.
>
> **3.2** Users MUST NOT share their credentials or allow other people, including family members, to use their corporate devices.
>
> **3.3** Corporate laptops SHOULD be connected to the VPN at least once a week so that security updates can be installed.
>
> **3.4** Users MAY use their own printers at home, provided that no confidential documents are printed.
>
> **3.5** Any loss or theft of a corporate device shall be reported to the Service Desk within 24 hours. Failure to comply with this policy may result in disciplinary action."""

RFC2119 = "RFC 2119 y RFC 8174 (palabras clave de requisitos)"

CASE = {
    "title": "Texto 5 · Política TIC de acceso remoto (no oficial)",
    "statement": STATEMENT,
    "questions": [
        q(
            "comprension-lectora",
            "According to section 3.1, multi-factor authentication for VPN connections is:",
            ("mandatory", "Correcta: *REQUIRED* equivale a *MUST*: requisito absoluto."),
            [
                ("recommended", "Eso sería *SHOULD* o *RECOMMENDED*."),
                ("optional", "Eso sería *MAY* u *OPTIONAL*."),
                ("forbidden", "Eso sería *MUST NOT* o *SHALL NOT*."),
            ],
            "En la RFC 2119, *REQUIRED* = *MUST* = *SHALL*: **obligatorio**. Traducción: «La autenticación multifactor **es obligatoria** en toda conexión VPN».",
            tags=("politica", "modales", "comprension"),
            refs=(RFC2119,),
        ),
        q(
            "comprension-lectora",
            "What is the best translation of section 3.2?",
            (
                "Los usuarios no deben compartir sus credenciales ni permitir que otras personas, incluidos sus familiares, usen sus dispositivos corporativos.",
                "Correcta: *MUST NOT* = prohibición absoluta; *allow* = permitir.",
            ),
            [
                (
                    "Los usuarios no tienen por qué compartir sus credenciales ni permitir que otras personas, incluidos sus familiares, usen sus dispositivos corporativos.",
                    "«No tienen por qué» es *need not* / *don't have to*: no recoge la prohibición.",
                ),
                (
                    "Los usuarios no deberían compartir sus credenciales, salvo con sus familiares, que pueden usar sus dispositivos corporativos.",
                    "*MUST NOT* no es «no deberían» y *including family members* incluye a los familiares en la prohibición.",
                ),
                (
                    "Los usuarios deben compartir sus credenciales solo con las personas autorizadas por sus familiares.",
                    "Invierte el sentido: compartir las credenciales está prohibido.",
                ),
            ],
            "*MUST NOT* = **no deben** (prohibido); *including family members* = **incluidos los familiares**. Traducción: «Los usuarios **no deben** compartir sus credenciales ni permitir que otras personas, **incluidos sus familiares**, usen sus dispositivos corporativos».",
            tags=("politica", "modales", "traduccion"),
            refs=(RFC2119,),
        ),
        q(
            "comprension-lectora",
            "Why SHOULD corporate laptops connect to the VPN at least once a week?",
            ("So that security updates can be installed.", "Correcta: *so that security updates can be installed*."),
            [
                ("So that users can print confidential documents at home.", "Imprimir documentos confidenciales en casa no está permitido."),
                ("So that the Service Desk can check that they have not been stolen.", "El texto no da esa razón."),
                ("So that users do not need multi-factor authentication.", "La autenticación multifactor es obligatoria siempre."),
            ],
            "*So that* = **para que**. Traducción: «Los portátiles corporativos **deberían** conectarse a la VPN al menos una vez por semana **para que se puedan instalar las actualizaciones de seguridad**». *SHOULD* = recomendación fuerte.",
            tags=("politica", "comprension"),
        ),
        q(
            "comprension-lectora",
            "According to section 3.4, which statement is **true**?",
            (
                "They may print at home, except confidential documents.",
                "Correcta: *MAY* = permitido, con la condición *provided that no confidential documents are printed*.",
            ),
            [
                ("Users must buy their own printers to work from home.", "*MAY* no es una obligación."),
                ("Users may print any document at home if they use the VPN.", "La condición es no imprimir documentos confidenciales; la VPN no la cambia."),
                ("Users are not allowed to use printers at home.", "El texto lo permite (*MAY*)."),
            ],
            "*MAY* = **pueden** (opcional); *provided that* = **siempre que**. Traducción: «Los usuarios **pueden** usar sus propias impresoras en casa, **siempre que** no impriman documentos confidenciales».",
            tags=("politica", "condicionales", "comprension"),
            refs=(RFC2119,),
        ),
        q(
            "comprension-lectora",
            "*«Failure to comply with this policy may result in disciplinary action.»* means:",
            (
                "El incumplimiento de esta política puede dar lugar a medidas disciplinarias.",
                "Correcta: *failure to comply* = incumplimiento; *may result in* = puede dar lugar a.",
            ),
            [
                ("Un fallo de esta política provocará siempre acciones disciplinarias.", "*Failure to comply* no es «un fallo de la política» y *may* no es «siempre»."),
                ("El cumplimiento de esta política puede dar lugar a una recompensa.", "Invierte el sentido: *failure to comply* es «no cumplir»."),
                ("Si la política falla, la organización tomará medidas técnicas.", "No habla de que falle la política ni de medidas técnicas."),
            ],
            "*Failure to* + infinitivo = **el hecho de no** hacer algo: *failure to comply* = **incumplimiento**. *May result in* = **puede dar lugar a**. Traducción: «El incumplimiento de esta política **puede dar lugar a** medidas disciplinarias».",
            tags=("politica", "traduccion"),
        ),
    ],
}
