# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""1.ª parte · Verbos frasales técnicos (12 preguntas). Autor: Eric Valls Gramunt."""

from banco.comun import q

QUESTIONS = [
    q(
        "phrasal-verbs",
        "*«If the new version causes errors, **roll back** the change.»* *Roll back* means:",
        ("revertir el cambio", "Correcta: *roll back* deshace un cambio y vuelve al estado previo."),
        [
            ("desplegar progresivamente", "Desplegar de forma progresiva es *roll out*."),
            ("reiniciar el equipo", "Reiniciar es *restart* o *reboot*."),
            ("documentar el cambio", "Documentar es *document*."),
        ],
        "*Roll back* = **revertir** (sustantivo: *rollback*). Traducción: «Si la nueva versión provoca errores, **revierta** el cambio». No confundir con *roll out* (desplegar).",
    ),
    q(
        "phrasal-verbs",
        "*«The new e-mail client will be **rolled out** to all departments in March.»* means:",
        ("El nuevo cliente de correo se desplegará en todos los departamentos en marzo.", "Correcta: *roll out* = desplegar o implantar (a menudo por fases)."),
        [
            ("El nuevo cliente de correo se retirará de todos los departamentos en marzo.", "Retirar es *phase out* o *withdraw*."),
            ("El nuevo cliente de correo se revertirá en todos los departamentos en marzo.", "Revertir es *roll back*."),
            ("El nuevo cliente de correo se probó en todos los departamentos en marzo.", "Probar es *test* y además cambia el tiempo (*will be* es futuro)."),
        ],
        "*Roll out* = **desplegar, implantar** (sustantivo: *rollout*). Traducción: «El nuevo cliente de correo **se desplegará** en todos los departamentos en marzo».",
    ),
    q(
        "phrasal-verbs",
        "Complete: *«Before you install the update, ___ all your files to the network drive.»*",
        ("back up", "Correcta: el verbo es *back up* (separado); el sustantivo es *a backup*."),
        [
            ("backup", "*Backup* junto es el sustantivo (*a backup*) o el adjetivo (*backup copy*), no el verbo."),
            ("back off", "*Back off* es retroceder o echarse atrás."),
            ("back down", "*Back down* es ceder en una discusión."),
        ],
        "Verbo frasal ***back up*** = **hacer copia de seguridad**: *Before you install the update, back up all your files to the network drive* → «Antes de instalar la actualización, haga copia de todos sus ficheros en la unidad de red».",
    ),
    q(
        "phrasal-verbs",
        "*«The server **ran out of** memory and the service stopped.»* means:",
        ("El servidor se quedó sin memoria y el servicio se detuvo.", "Correcta: *run out of* = agotar, quedarse sin."),
        [
            ("El servidor liberó memoria y el servicio se detuvo.", "Liberar es *free up* o *release*."),
            ("El servidor salió de la memoria y el servicio se detuvo.", "Traducción literal sin sentido."),
            ("El servidor ejecutó la memoria y el servicio se detuvo.", "Confunde *run* (ejecutar) con el verbo frasal *run out of*."),
        ],
        "*Run out of* = **quedarse sin, agotar**. Traducción: «El servidor **se quedó sin memoria** y el servicio se detuvo».",
    ),
    q(
        "phrasal-verbs",
        "Which phrasal verb means *«apagar de forma ordenada un equipo o un sistema»*?",
        ("shut down", "Correcta: *shut down* = apagar (sustantivo: *shutdown*)."),
        [
            ("shut up", "*Shut up* es «callarse» (y es descortés)."),
            ("set down", "*Set down* es dejar algo o poner por escrito."),
            ("break down", "*Break down* es averiarse o desglosar."),
        ],
        "*Shut down* = **apagar** un equipo o un sistema (*Shut down the server before replacing the disk* → Apague el servidor antes de cambiar el disco). *Break down* = averiarse.",
    ),
    q(
        "phrasal-verbs",
        "*«The request **timed out** after 30 seconds.»* means:",
        ("Se agotó el tiempo de espera de la petición a los 30 segundos.", "Correcta: *time out* = agotar el tiempo de espera (sustantivo: *timeout*)."),
        [
            ("La petición se programó para dentro de 30 segundos.", "Programar es *schedule*."),
            ("La petición tardó 30 segundos en completarse correctamente.", "*Timed out* indica que **no** se completó."),
            ("La petición se pausó durante 30 segundos.", "Pausar es *pause*."),
        ],
        "*Time out* = **agotar el tiempo de espera**. Traducción: «**Se agotó el tiempo de espera** de la petición a los 30 segundos».",
    ),
    q(
        "phrasal-verbs",
        "*«Please **fill in** the attached form and send it back.»* means:",
        ("Rellene el formulario adjunto y devuélvalo.", "Correcta: *fill in* (o *fill out*) = rellenar."),
        [
            ("Archive el formulario adjunto y reenvíelo.", "Archivar es *file*; reenviar es *forward*."),
            ("Imprima el formulario adjunto y fírmelo.", "Imprimir es *print*; firmar es *sign*."),
            ("Descargue el formulario adjunto y bórrelo.", "Descargar es *download*; borrar es *delete*."),
        ],
        "*Fill in / fill out* = **rellenar**; *send back* = **devolver**. Traducción: «Rellene el formulario adjunto y devuélvalo».",
    ),
    q(
        "phrasal-verbs",
        "Which sentence is grammatically correct?",
        ("Back them up every night.", "Correcta: con un pronombre, el verbo frasal separable lo lleva en medio."),
        [
            ("Back up them every night.", "Con pronombre objeto, la partícula va detrás del pronombre: *back them up*."),
            ("Backup them every night.", "*Backup* junto es el sustantivo, y el pronombre debería ir en medio."),
            ("Back every night them up.", "El complemento de tiempo no puede separar el pronombre del verbo así."),
        ],
        "Los verbos frasales **separables** admiten *back up the files* y *back the files up*, pero con **pronombre** solo *back **them** up*. Traducción: «Haga copia de ellos cada noche».",
    ),
    q(
        "phrasal-verbs",
        "*«Our technicians will **look into** the problem and **get back to** you today.»* means:",
        ("Nuestros técnicos investigarán el problema y le responderán hoy.", "Correcta: *look into* = investigar; *get back to someone* = volver a contactar con alguien."),
        [
            ("Nuestros técnicos mirarán dentro del equipo y le devolverán el equipo hoy.", "Traducción literal: *look into* aquí es investigar y *get back to you* es responderle."),
            ("Nuestros técnicos buscarán el problema y se lo enviarán hoy.", "No conserva el sentido de ninguno de los dos verbos frasales."),
            ("Nuestros técnicos ignorarán el problema y le llamarán mañana.", "Cambia el sentido y el momento."),
        ],
        "*Look into* = **investigar, estudiar**; *get back to someone* = **responder, volver a contactar**. Traducción: «Nuestros técnicos **investigarán** el problema y **le responderán** hoy».",
    ),
    q(
        "phrasal-verbs",
        "*«Windows 10 is being **phased out** across the organization.»* means:",
        ("Windows 10 se está retirando progresivamente en toda la organización.", "Correcta: *phase out* = retirar por fases."),
        [
            ("Windows 10 se está implantando progresivamente en toda la organización.", "Implantar por fases es *phase in* o *roll out*."),
            ("Windows 10 se está actualizando en toda la organización.", "Actualizar es *update* o *upgrade*."),
            ("Windows 10 se ha bloqueado en toda la organización.", "Bloquear es *block*, y cambia el tiempo verbal."),
        ],
        "*Phase out* = **retirar de forma progresiva**; *phase in* = implantar de forma progresiva. Traducción: «Windows 10 **se está retirando progresivamente** en toda la organización».",
    ),
    q(
        "phrasal-verbs",
        "*«The faulty update **brought down** the airline check-in system for two hours.»* means:",
        ("La actualización defectuosa dejó fuera de servicio el sistema de facturación durante dos horas.", "Correcta: *bring down* = tirar, hacer caer (un sistema)."),
        [
            ("La actualización defectuosa ralentizó un poco el sistema de facturación durante dos horas.", "Ralentizar es *slow down*; *bring down* implica la caída del servicio."),
            ("La actualización defectuosa trajo el sistema de facturación de vuelta durante dos horas.", "Traer de vuelta es *bring back*."),
            ("La actualización defectuosa redujo el precio del sistema de facturación.", "Interpreta *bring down* como «bajar un precio», que no encaja con el contexto."),
        ],
        "*Bring down* = **tirar, dejar fuera de servicio** un sistema; *go down* = **caerse**. *Faulty* = defectuoso; *check-in* = facturación. Traducción: «La actualización defectuosa **tiró** el sistema de facturación durante dos horas».",
    ),
    q(
        "phrasal-verbs",
        "Complete the e-mail: *«I am writing to ___ on ticket #4512, which is still open.»* (= *hacer el seguimiento*)",
        ("follow up", "Correcta: *follow up on something* = hacer el seguimiento de algo."),
        [
            ("follow down", "No existe con ese sentido."),
            ("look up", "*Look up* es buscar o consultar un dato."),
            ("carry on", "*Carry on* es continuar haciendo algo."),
        ],
        "*Follow up (on)* = **hacer el seguimiento**; sustantivo *follow-up*. Traducción: «Le escribo para **hacer el seguimiento** de la incidencia n.º 4512, que sigue abierta».",
    ),
]
