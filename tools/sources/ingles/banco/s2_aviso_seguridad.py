# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Texto 2 · Aviso de seguridad: campaña de phishing (5 preguntas). Autor: Eric Valls Gramunt."""

from banco.comun import q

STATEMENT = """*Texto de elaboración propia, no oficial. La organización y los datos son ficticios.*

**Lea este aviso de seguridad enviado al personal de un aeropuerto y conteste a las preguntas.**

> **SECURITY ALERT: phishing campaign targeting airport staff**
>
> Over the last 48 hours, several employees have received e-mails that appear to come from the IT Service Desk. The messages claim that the recipient's mailbox is almost full and ask them to click a link to "verify their account". The link leads to a fake login page designed to steal corporate credentials.
>
> The IT Service Desk will never ask you to provide your password by e-mail or through a link. If you receive one of these messages, do not click the link and do not reply. Report it immediately using the **Report phishing** button in your mail client and then delete it.
>
> If you have already entered your password on the fake page, change it at once from a trusted device and call the Service Desk on extension 4000, even outside office hours. Multi-factor authentication has prevented any unauthorized access so far, but attackers may try other techniques in the coming days."""

CASE = {
    "title": "Texto 2 · Aviso de seguridad: campaña de phishing (no oficial)",
    "statement": STATEMENT,
    "questions": [
        q(
            "comprension-lectora",
            "What is the best translation of *«e-mails that appear to come from the IT Service Desk»*?",
            (
                "correos que parecen proceder del centro de soporte informático",
                "Correcta: *appear to* = parecer; *come from* = proceder de.",
            ),
            [
                ("correos que aparecen en el centro de soporte informático", "Traduce *appear* como «aparecer» y pierde el sentido de *appear to come from*."),
                ("correos que proceden realmente del centro de soporte informático", "Es lo contrario: los correos son falsos y solo **parecen** proceder de soporte."),
                ("correos que se envían al centro de soporte informático", "Cambia la dirección: *come from* es «venir de», no «ir a»."),
            ],
            "*Appear to* + infinitivo = **parecer**. Traducción: «correos que **parecen proceder** del centro de soporte informático». El matiz es clave: los correos son una suplantación.",
            tags=("seguridad", "traduccion"),
        ),
        q(
            "comprension-lectora",
            "What is the purpose of the fake login page?",
            ("To steal employees' corporate credentials.", "Correcta: *a fake login page designed to steal corporate credentials*."),
            [
                ("To free up space in the employees' mailboxes.", "Es el pretexto del correo, no el objetivo real de la página."),
                ("To verify the employees' accounts for the IT Service Desk.", "Es lo que dice el mensaje fraudulento, no su propósito real."),
                ("To install multi-factor authentication on the employees' devices.", "El texto no dice eso; la autenticación multifactor es la defensa que ha funcionado."),
            ],
            "*The link leads to a fake login page designed to steal corporate credentials* → «El enlace lleva a una **página de inicio de sesión falsa** diseñada para **robar las credenciales** corporativas».",
            tags=("seguridad", "comprension"),
        ),
        q(
            "comprension-lectora",
            "According to the alert, what should you do if you receive one of these messages?",
            (
                "Report it with the «Report phishing» button, then delete it.",
                "Correcta: es lo que indica el segundo párrafo (sin pulsar el enlace ni responder).",
            ),
            [
                ("Reply to the sender and ask for more information.", "El texto dice *do not reply*."),
                ("Click the link to check whether the page is fake.", "El texto dice *do not click the link*."),
                ("Delete it and then report it by phone to the Service Desk.", "El orden y el canal son otros: primero se notifica con el botón del cliente de correo y después se borra."),
            ],
            "*Do not click the link and do not reply. Report it immediately using the Report phishing button in your mail client and then delete it* → «No pulse el enlace ni responda. **Notifíquelo** de inmediato con el botón *Report phishing* y **después** bórrelo». Ojo: *report* = notificar.",
            tags=("seguridad", "comprension"),
        ),
        q(
            "comprension-lectora",
            "*«change it **at once** from a **trusted device**»* means:",
            ("cámbiela inmediatamente desde un dispositivo de confianza", "Correcta: *at once* = inmediatamente; *trusted device* = dispositivo de confianza."),
            [
                ("cámbiela una vez desde un dispositivo verificado por soporte", "*At once* no es «una vez» (*once*), sino «de inmediato»."),
                ("cámbiela de una vez por todas en el dispositivo afectado", "Hay que usar un dispositivo de confianza, no el que pudo verse comprometido."),
                ("cámbiela a la vez en todos los dispositivos", "*At once* aquí no significa «a la vez» en varios dispositivos; el contexto pide urgencia."),
            ],
            "*At once* = **inmediatamente** (también puede ser «a la vez», pero aquí el contexto pide urgencia). *Trusted device* = **dispositivo de confianza**.",
            tags=("seguridad", "traduccion"),
        ),
        q(
            "comprension-lectora",
            "Which statement is **true** according to the last paragraph?",
            (
                "So far, multi-factor authentication has stopped the attackers from gaining access.",
                "Correcta: *Multi-factor authentication has prevented any unauthorized access so far*.",
            ),
            [
                ("Attackers have accessed several mailboxes in spite of multi-factor authentication.", "Es lo contrario: la MFA ha impedido todo acceso no autorizado."),
                ("The campaign is over and no further attacks are expected.", "El texto avisa de que podrían intentar otras técnicas en los próximos días."),
                ("Employees can only call extension 4000 during office hours.", "El texto dice *even outside office hours* (incluso fuera del horario de oficina)."),
            ],
            "*Has prevented* = **ha impedido** (falso amigo: no es «prevenido»); *so far* = **hasta ahora**. Traducción: «La autenticación multifactor **ha impedido** hasta ahora cualquier acceso no autorizado, pero los atacantes **podrían** intentar otras técnicas en los próximos días».",
            tags=("seguridad", "comprension"),
        ),
    ],
}
