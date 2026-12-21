# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Texto 3 · Ticket de incidencia: pantallas de información de vuelos (5 preguntas). Autor: Eric Valls Gramunt."""

from banco.comun import q

STATEMENT = """*Texto de elaboración propia, no oficial. El aeropuerto, los equipos y las personas son ficticios.*

**Lea esta incidencia registrada en la herramienta de soporte de un aeropuerto y conteste a las preguntas.**

> **Ticket INC-20931** · Priority: **P2 (High)** · Status: **In progress**
>
> **Reported by:** Operations Control Centre, Terminal 1
>
> **Description:** Since 05:40, the flight information display screens at gates B10 to B18 have been showing a blank page. The rest of the screens in Terminal 1 are working normally. Passengers are relying on announcements over the public address system, and the information desk is receiving a high number of queries.
>
> **Update 1 (06:15, Service Desk, level 1):** The display controllers at the affected gates respond to ping, so the network link seems to be up. Restarting one of the controllers did not solve the issue. Escalated to the Infrastructure team (level 2).
>
> **Update 2 (06:50, Infrastructure, level 2):** The display controllers had been moved to a new VLAN during last night's maintenance window, but the firewall rule that allows them to reach the content server was not updated. A temporary rule has been added and the screens are recovering. A change request will be raised to make the rule permanent. Root cause analysis to be completed by Friday."""

CASE = {
    "title": "Texto 3 · Ticket de incidencia: pantallas de información de vuelos (no oficial)",
    "statement": STATEMENT,
    "questions": [
        q(
            "comprension-lectora",
            "What is the best translation of *«have been showing a blank page»*?",
            (
                "llevan mostrando una página en blanco",
                "Correcta: presente perfecto continuo = acción que empezó en el pasado y sigue ahora.",
            ),
            [
                ("mostraron una página negra", "*Blank* es «en blanco» (vacía), no «negra» (*black*), y el tiempo no es pasado simple."),
                ("han dejado de mostrar la página", "Cambia el sentido: las pantallas sí muestran algo, una página vacía."),
                ("mostrarán una página en blanco", "Es futuro; el original está en presente perfecto continuo."),
            ],
            "*Have been* + -ing (presente perfecto continuo) con *since 05:40* expresa algo que **empezó entonces y continúa**: «**Desde las 05:40** las pantallas de las puertas B10 a B18 **llevan mostrando una página en blanco**». Ojo: *blank* ≠ *black*.",
            tags=("ticket", "traduccion"),
        ),
        q(
            "comprension-lectora",
            "According to the description, how are passengers getting flight information at the affected gates?",
            ("Through announcements over the public address system.", "Correcta: *Passengers are relying on announcements over the public address system*."),
            [
                ("Through the screens of the other gates in Terminal 1.", "El texto dice que esas pantallas funcionan, pero no que los pasajeros se informen con ellas."),
                ("Through a mobile app sent by the Operations Control Centre.", "El texto no menciona ninguna aplicación."),
                ("Through printed notices placed at each gate.", "El texto no habla de avisos impresos."),
            ],
            "*To rely on* = **depender de, confiar en**; *public address system* = **megafonía**. Traducción: «Los pasajeros **dependen de los avisos por megafonía**».",
            tags=("ticket", "comprension"),
        ),
        q(
            "comprension-lectora",
            "Why did the Service Desk think that the network link was working?",
            ("Because the display controllers responded to ping.", "Correcta: *respond to ping, so the network link seems to be up*."),
            [
                ("Because restarting one controller solved the problem.", "El texto dice que reiniciar un controlador **no** lo solucionó."),
                ("Because the firewall rule had been updated.", "La regla precisamente **no** se había actualizado."),
                ("Because the other screens in Terminal 1 were blank too.", "Las demás pantallas funcionaban con normalidad."),
            ],
            "*The display controllers at the affected gates respond to ping, so the network link seems to be up* → «Los controladores responden al *ping*, así que **el enlace de red parece estar activo**». *Up* = activo; *down* = caído.",
            tags=("ticket", "comprension"),
        ),
        q(
            "comprension-lectora",
            "What was the **root cause** of the incident?",
            (
                "A firewall rule was not updated after a VLAN change.",
                "Correcta: es lo que explica la actualización 2.",
            ),
            [
                ("One of the display controllers had a hardware fault.", "El texto no habla de una avería de hardware."),
                ("The content server ran out of disk space during the night.", "El texto no menciona el espacio en disco."),
                ("The network cables at gates B10 to B18 were unplugged.", "El *ping* funcionaba, así que el enlace físico estaba activo."),
            ],
            "*The display controllers had been moved to a new VLAN… but the firewall rule that allows them to reach the content server was not updated* → «Los controladores **se habían trasladado** a una nueva VLAN durante la ventana de mantenimiento, pero **no se actualizó la regla del cortafuegos** que les permite llegar al servidor de contenidos».",
            tags=("ticket", "comprension"),
        ),
        q(
            "comprension-lectora",
            "*«A change request will be raised to make the rule permanent.»* means:",
            (
                "Se abrirá una petición de cambio para que la regla sea permanente.",
                "Correcta: *will be raised* = se abrirá (pasiva de futuro); *change request* = petición de cambio.",
            ),
            [
                ("Se ha aprobado una petición de cambio para eliminar la regla.", "Cambia el tiempo (*will be* es futuro) y la finalidad (hacerla permanente, no eliminarla)."),
                ("Se elevará la prioridad de la regla para que sea permanente.", "*Raise* con *a change request* es «abrir o registrar», no «elevar»."),
                ("Se podría solicitar un cambio para que la regla sea temporal.", "*Will* es futuro seguro (no «podría») y el objetivo es que sea permanente."),
            ],
            "En ITIL, un cambio en producción se tramita con una ***change request*** (**petición de cambio**). *Will be raised* = **se abrirá, se registrará**. Traducción: «**Se abrirá una petición de cambio** para que la regla sea permanente».",
            tags=("ticket", "itil", "traduccion"),
        ),
    ],
}
