# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Texto 4 · Notas de versión de una herramienta de incidencias (5 preguntas). Autor: Eric Valls Gramunt."""

from banco.comun import q

STATEMENT = """*Texto de elaboración propia, no oficial. El producto es ficticio.*

**Lea estas notas de versión de una herramienta de gestión de incidencias y conteste a las preguntas.**

> **HelpTrack 6.3: release notes**
>
> **New features**
>
> - Tickets can now be merged when two users report the same issue.
> - Agents can attach files of up to 50 MB (previously 10 MB).
>
> **Bug fixes**
>
> - Fixed an issue that caused e-mail notifications to be sent twice.
> - The search bar no longer ignores accented characters.
>
> **Known issues**
>
> - Reports exported to PDF may display dates in the wrong time zone. As a workaround, export the report to CSV.
>
> **Deprecations and upgrade notes**
>
> - Support for Internet Explorer 11 has been removed.
> - The legacy REST API (v1) is deprecated and will be disabled in version 7.0. Customers should migrate to API v2 as soon as possible.
> - Before upgrading, make sure that your database server runs PostgreSQL 14 or later. Upgrading directly from versions earlier than 6.0 is not supported."""

CASE = {
    "title": "Texto 4 · Notas de versión de una herramienta de incidencias (no oficial)",
    "statement": STATEMENT,
    "questions": [
        q(
            "comprension-lectora",
            "What is the best translation of *«Tickets can now be merged when two users report the same issue»*?",
            (
                "Ahora se pueden fusionar las incidencias cuando dos usuarios notifican el mismo problema.",
                "Correcta: *can be merged* = se pueden fusionar; *report* = notificar; *issue* = problema.",
            ),
            [
                ("Ahora las incidencias deben cerrarse cuando dos usuarios informan del mismo asunto.", "*Can* no es obligación y *merge* no es «cerrar»."),
                ("Las incidencias se podían fusionar cuando dos usuarios publicaban la misma revista.", "Cambia el tiempo (*can now* es presente) y traduce *issue* como «número de una revista»."),
                ("Ahora se pueden migrar las incidencias cuando dos usuarios reportan la misma edición.", "*Merge* no es «migrar» y *issue* aquí no es «edición»."),
            ],
            "*Merge* = **fusionar, combinar**; *issue* = **problema, incidencia**; *report* = **notificar, comunicar**. Traducción: «**Ahora se pueden fusionar** las incidencias cuando dos usuarios notifican el mismo problema».",
            tags=("notas-de-version", "traduccion"),
        ),
        q(
            "comprension-lectora",
            "What was the problem with e-mail notifications before version 6.3?",
            ("They were sent twice.", "Correcta: *Fixed an issue that caused e-mail notifications to be sent twice*."),
            [
                ("They were not sent at all.", "El fallo era el contrario: se enviaban dos veces."),
                ("They ignored accented characters.", "Ese era el fallo de la barra de búsqueda."),
                ("They included attachments of more than 10 MB.", "El límite de 10 MB era de los adjuntos de los agentes."),
            ],
            "*Fixed an issue that caused e-mail notifications to be sent twice* → «Se ha corregido un fallo que **hacía que las notificaciones por correo se enviaran dos veces**». *Twice* = dos veces.",
            tags=("notas-de-version", "comprension"),
        ),
        q(
            "comprension-lectora",
            "According to the «Known issues» section, what can users do if dates appear in the wrong time zone?",
            ("Export the report to CSV instead of PDF.", "Correcta: es el *workaround* que propone el texto."),
            [
                ("Install a patch that fixes the time zone.", "El texto no ofrece ningún parche: es un problema conocido aún no corregido."),
                ("Change the time zone of the database server.", "El texto no propone eso."),
                ("Upgrade to version 7.0.", "La versión 7.0 se cita para la API v1, no para este problema."),
            ],
            "*Known issues* = **problemas conocidos**; *As a workaround, export the report to CSV* → «**Como solución provisional**, exporte el informe a CSV». *May display* = puede mostrar.",
            tags=("notas-de-version", "comprension"),
        ),
        q(
            "comprension-lectora",
            "*«The legacy REST API (v1) is **deprecated** and will be disabled in version 7.0.»* This means that API v1:",
            ("still works in 6.3, but it will stop working in version 7.0", "Correcta: *deprecated* = obsoleta pero aún disponible; *will be disabled* = se desactivará."),
            [
                ("has already been removed in version 6.3", "Si ya estuviera eliminada no diría *will be disabled* (futuro)."),
                ("has been improved and will be the default in version 7.0", "*Deprecated* indica lo contrario: desaconsejada y en retirada."),
                ("is only available to customers who use Internet Explorer 11", "No hay relación entre la API v1 e Internet Explorer 11."),
            ],
            "*Legacy* = **heredado, antiguo**; *deprecated* = **obsoleto, desaconsejado** (sigue existiendo); *will be disabled* = **se desactivará**. Por eso los clientes *should migrate* (**deberían migrar**) a la v2 cuanto antes.",
            tags=("notas-de-version", "comprension"),
        ),
        q(
            "comprension-lectora",
            "Which of these installations can be upgraded directly to version 6.3, according to the notes?",
            (
                "HelpTrack 6.1 with PostgreSQL 15.",
                "Correcta: parte de una versión 6.x (no anterior a la 6.0) y usa PostgreSQL 14 o posterior.",
            ),
            [
                ("HelpTrack 5.9 with PostgreSQL 16.", "*Upgrading directly from versions earlier than 6.0 is not supported*: la 5.9 es anterior a la 6.0."),
                ("HelpTrack 6.2 with PostgreSQL 13.", "Exige *PostgreSQL 14 or later*; la 13 es anterior."),
                ("HelpTrack 5.0 with PostgreSQL 12.", "Incumple los dos requisitos."),
            ],
            "Dos condiciones: *PostgreSQL 14 **or later*** (14 o posterior) y no partir de *versions **earlier than** 6.0* (anteriores a la 6.0), porque esa actualización directa *is not supported* (**no está admitida**). Solo cumple ambas la 6.1 con PostgreSQL 15.",
            tags=("notas-de-version", "comprension"),
        ),
    ],
}
