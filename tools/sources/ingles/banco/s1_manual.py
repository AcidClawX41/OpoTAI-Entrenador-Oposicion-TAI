# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Texto 1 · Extracto de un manual: actualización del firmware de un NAS (5 preguntas). Autor: Eric Valls Gramunt."""

from banco.comun import q

STATEMENT = """*Texto de elaboración propia, no oficial, al estilo de la prueba de inglés técnico de Aena (traducción y comprensión de un texto técnico). El producto es ficticio.*

**Lea este extracto del manual de un servidor de almacenamiento en red (NAS) y conteste a las preguntas.**

> **Updating the firmware**
>
> Firmware updates improve performance and fix known security issues. They are released every three months and can be downloaded from the support portal.
>
> Before you start, back up all critical data to an external drive. Although the update does not normally affect stored files, data loss cannot be completely ruled out if the process is interrupted.
>
> 1. Log in to the web interface with an administrator account.
> 2. Go to **Settings > System > Firmware** and click **Upload**.
> 3. Select the file you downloaded and wait until the checksum is verified.
> 4. Click **Install**. The device will restart automatically once the installation has finished.
>
> Do not turn off the device or unplug the power cable while the update is in progress. If the status LED keeps flashing orange for more than 20 minutes, contact technical support. The previous firmware version can be restored from the same menu if the device does not work properly after the update."""

CASE = {
    "title": "Texto 1 · Manual: actualización del firmware de un NAS (no oficial)",
    "statement": STATEMENT,
    "questions": [
        q(
            "comprension-lectora",
            "What is the best Spanish translation of *«They are released every three months and can be downloaded from the support portal»*?",
            (
                "Se publican cada tres meses y se pueden descargar del portal de soporte.",
                "Correcta: *are released* (pasiva de presente) = se publican; *can be downloaded* = se pueden descargar.",
            ),
            [
                ("Se liberaron hace tres meses y se descargan desde el portal de soporte.", "Cambia el tiempo (pasado) y el sentido de *every three months* (cada tres meses)."),
                ("Se publicarán dentro de tres meses y deberán descargarse del portal de soporte.", "*Are released* no es futuro y *can* no expresa obligación."),
                ("Se publican cada tres meses y solo se pueden instalar desde el portal de soporte.", "*Downloaded* es «descargar», no «instalar», y el original no dice «solo»."),
            ],
            "*Release* = **publicar** una versión; *every three months* = **cada tres meses**; *can be downloaded* = **se pueden descargar**. Traducción: «Se publican cada tres meses y se pueden descargar del portal de soporte».",
            tags=("manual", "traduccion"),
        ),
        q(
            "comprension-lectora",
            "According to the text, why should you back up critical data before the update?",
            (
                "Because data could be lost if the update process is interrupted.",
                "Correcta: el texto dice que la pérdida de datos *cannot be completely ruled out* si el proceso se interrumpe.",
            ),
            [
                ("Because the update always deletes the stored files.", "El texto dice lo contrario: *does not normally affect stored files*."),
                ("Because the support portal requires a backup before downloading the file.", "El texto no menciona ese requisito del portal."),
                ("Because the device will be reset to factory settings.", "El texto no habla de restaurar los valores de fábrica."),
            ],
            "*Although the update does not normally affect stored files, data loss cannot be completely ruled out if the process is interrupted* → «Aunque la actualización normalmente no afecta a los ficheros almacenados, **no se puede descartar por completo** la pérdida de datos si se interrumpe el proceso». *To rule out* = descartar.",
            tags=("manual", "comprension"),
        ),
        q(
            "comprension-lectora",
            "In step 3, *«wait until the checksum is verified»* means:",
            (
                "espere hasta que se compruebe la suma de verificación",
                "Correcta: *checksum* = suma de verificación; *is verified* = se comprueba (pasiva).",
            ),
            [
                ("espere mientras usted verifica la suma de comprobación", "El sujeto de la verificación no es el usuario: es una pasiva (lo hace el equipo)."),
                ("espere a que se descargue el fichero", "*Checksum* no es el fichero ni la descarga."),
                ("espere hasta que se cree la contraseña", "*Checksum* no es una contraseña (*password*)."),
            ],
            "*Checksum* = **suma de verificación** (valor que permite comprobar que el fichero no está corrupto ni alterado). *Wait until* = **espere hasta que**. Traducción: «Seleccione el fichero que ha descargado y **espere hasta que se compruebe la suma de verificación**».",
            tags=("manual", "traduccion"),
        ),
        q(
            "comprension-lectora",
            "What happens when the installation has finished?",
            (
                "The device restarts by itself.",
                "Correcta: *The device will restart automatically once the installation has finished*.",
            ),
            [
                ("The user must restart the device manually.", "El texto dice *automatically*: no hace falta reiniciarlo a mano."),
                ("The device turns off and the user must unplug the power cable.", "Desenchufar el cable está prohibido durante la actualización y no se pide después."),
                ("The status LED flashes orange for 20 minutes.", "El LED naranja durante más de 20 minutos es la señal de un problema, no lo normal."),
            ],
            "*The device will restart automatically once the installation has finished* → «El equipo **se reiniciará automáticamente** en cuanto termine la instalación». *Once* = en cuanto, una vez que.",
            tags=("manual", "comprension"),
        ),
        q(
            "comprension-lectora",
            "According to the last paragraph, which statement is **true**?",
            (
                "If the device does not work properly after the update, the previous firmware can be restored.",
                "Correcta: *The previous firmware version can be restored from the same menu…*.",
            ),
            [
                ("You can unplug the power cable if the update takes more than 20 minutes.", "El texto prohíbe desenchufarlo durante la actualización; si tarda más de 20 minutos, hay que llamar a soporte."),
                ("If the LED flashes orange for a few seconds, you must contact technical support.", "Solo hay que llamar si sigue parpadeando **más de 20 minutos**."),
                ("The previous firmware version can only be restored by technical support.", "Se puede restaurar desde el mismo menú; el texto no dice que solo lo haga soporte."),
            ],
            "*The previous firmware version can be restored from the same menu if the device does not work properly after the update* → «La versión anterior del firmware **se puede restaurar** desde el mismo menú si el equipo no funciona bien tras la actualización». *Keeps flashing* = sigue parpadeando.",
            tags=("manual", "comprension"),
        ),
    ],
}
