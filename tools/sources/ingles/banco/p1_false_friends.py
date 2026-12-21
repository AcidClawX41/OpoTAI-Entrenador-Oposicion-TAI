# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""1.ª parte · False friends (13 preguntas). Autor: Eric Valls Gramunt."""

from banco.comun import q

QUESTIONS = [
    q(
        "false-friends",
        "Translate: *«The **actual** size of the file is smaller than the size shown in the folder.»*",
        (
            "El tamaño real del fichero es menor que el que aparece en la carpeta.",
            "Correcta: *actual* significa «real, efectivo».",
        ),
        [
            ("El tamaño actual del fichero es menor que el que aparece en la carpeta.", "Falso amigo: «actual» se dice *current*."),
            ("El tamaño del fichero actual es menor que el de la carpeta.", "Cambia el sentido: *actual* califica a *size*, no a *file*, y no significa «actual»."),
            ("El tamaño actualizado del fichero es menor que el que aparece en la carpeta.", "«Actualizado» es *updated*."),
        ],
        "*Actual* = **real**; *actually* = **en realidad**. «Actual» se dice *current* y «actualmente», *currently*. Traducción: «El tamaño **real** del fichero es menor que el que aparece en la carpeta».",
    ),
    q(
        "false-friends",
        "*«The migration was slow, but **eventually** all the mailboxes were moved.»* *Eventually* means:",
        ("finalmente, al final", "Correcta: *eventually* indica que algo acaba ocurriendo."),
        [
            ("eventualmente, quizá", "Falso amigo: «eventualmente» (posiblemente) se dice *possibly*."),
            ("de vez en cuando", "«De vez en cuando» es *occasionally* o *from time to time*."),
            ("inmediatamente", "«Inmediatamente» es *immediately*."),
        ],
        "*Eventually* = **finalmente, al final**. Traducción: «La migración fue lenta, pero **al final** se trasladaron todos los buzones».",
    ),
    q(
        "false-friends",
        "In *«The program uses an open-source **library** to read PDF files»*, *library* is translated as:",
        ("biblioteca", "Correcta: en programación, *library* es una biblioteca de código."),
        [
            ("librería", "Falso amigo: una librería (tienda de libros) es una *bookshop* o *bookstore*."),
            ("licencia", "Licencia es *licence* (británico) o *license* (estadounidense)."),
            ("lector", "Lector es *reader*."),
        ],
        "*Library* = **biblioteca** (de código). Traducción: «El programa usa una **biblioteca** de código abierto para leer ficheros PDF». Aunque se oiga a menudo «librería», la traducción correcta es biblioteca.",
    ),
    q(
        "false-friends",
        "*«Internet Explorer is no longer **supported**.»* The best translation is:",
        ("Internet Explorer ya no tiene soporte.", "Correcta: *supported* significa aquí que el fabricante ya no lo mantiene ni lo admite."),
        [
            ("Internet Explorer ya no se soporta.", "Calco de *support*: «soportar» en español es aguantar (*to bear*, *to stand*)."),
            ("Internet Explorer ya no está instalado.", "«Instalado» es *installed*."),
            ("Internet Explorer ya no funciona más lento.", "No tiene relación con el original."),
        ],
        "*To support* = **dar soporte, admitir, ser compatible con**. Traducción: «Internet Explorer **ya no tiene soporte**». Igual: *supported browsers* → navegadores compatibles.",
    ),
    q(
        "false-friends",
        "*«All users are **advised** to change their password.»* means:",
        ("Se recomienda a todos los usuarios que cambien su contraseña.", "Correcta: *to advise* = aconsejar, recomendar."),
        [
            ("Se avisa a todos los usuarios de que su contraseña ha cambiado.", "Falso amigo (*advise* no es «avisar») y además cambia el contenido."),
            ("Todos los usuarios están obligados a cambiar su contraseña.", "Una obligación se expresaría con *must* o *are required to*."),
            ("Todos los usuarios han cambiado su contraseña.", "Cambia el sentido y el tiempo verbal."),
        ],
        "*To advise* = **aconsejar, recomendar** (a veces, informar formalmente). «Avisar» se dice *to warn* o *to notify*. Traducción: «**Se recomienda** a todos los usuarios que cambien su contraseña».",
    ),
    q(
        "false-friends",
        "Choose the correct translation: *«The new configuration **prevents** users from installing software.»*",
        (
            "La nueva configuración impide que los usuarios instalen software.",
            "Correcta: *prevent from* + -ing = impedir que.",
        ),
        [
            ("La nueva configuración previene a los usuarios antes de instalar software.", "Falso amigo: *prevent* no es «prevenir» en el sentido de avisar (*to warn*)."),
            ("La nueva configuración permite a los usuarios instalar software.", "«Permitir» es *allow*; es justo lo contrario."),
            ("La nueva configuración obliga a los usuarios a instalar software.", "«Obligar» es *force* o *require*."),
        ],
        "*To prevent somebody from doing something* = **impedir que alguien haga algo**. Traducción: «La nueva configuración **impide** que los usuarios instalen software».",
    ),
    q(
        "false-friends",
        "Which word should be used in *«Please ___ your PIN and press OK.»* (= *introduzca*)?",
        ("enter", "Correcta: *enter* = introducir (datos)."),
        [
            ("introduce", "Falso amigo: *introduce* es presentar o implantar (*introduce a new policy*), no teclear datos."),
            ("record", "*Record* es grabar o registrar."),
            ("execute", "*Execute* es ejecutar."),
        ],
        "Para teclear datos se usa *enter* (o *type*, *input*): *Please enter your PIN and press OK* → «Introduzca su PIN y pulse Aceptar». *Introduce* significa presentar o implantar.",
    ),
    q(
        "false-friends",
        "*«This form contains **sensitive** data.»* The correct translation is:",
        ("Este formulario contiene datos sensibles.", "Correcta: *sensitive* = sensible, confidencial."),
        [
            ("Este formulario contiene datos sensatos.", "Falso amigo inverso: «sensato» es *sensible*."),
            ("Este formulario contiene datos sencillos.", "«Sencillo» es *simple*."),
            ("Este formulario contiene datos sensoriales.", "«Sensorial» es *sensory*."),
        ],
        "*Sensitive* = **sensible** (datos sensibles, *case-sensitive*: distingue mayúsculas y minúsculas). *Sensible* = **sensato**. Traducción: «Este formulario contiene **datos sensibles**».",
    ),
    q(
        "false-friends",
        "*«We **realized** that the backup had failed.»* means:",
        ("Nos dimos cuenta de que la copia de seguridad había fallado.", "Correcta: *realize* = darse cuenta."),
        [
            ("Realizamos la copia de seguridad, que había fallado.", "Falso amigo: «realizar» es *carry out* o *perform*."),
            ("Comprobamos que la copia de seguridad se había completado.", "Cambia el sentido: *failed* es «falló»."),
            ("Reparamos la copia de seguridad que había fallado.", "«Reparar» es *repair* o *fix*."),
        ],
        "*To realize* = **darse cuenta**; «realizar» = *to carry out*, *to perform*. Traducción: «**Nos dimos cuenta** de que la copia de seguridad había fallado».",
    ),
    q(
        "false-friends",
        "In *«The function takes two **arguments**»*, *arguments* are:",
        ("parámetros de la función", "Correcta: en programación, *argument* es el valor que recibe una función."),
        [
            ("razonamientos de un debate", "Es el sentido de *argument* en un debate, no en programación."),
            ("tramas de una historia", "La trama de una historia es *plot*."),
            ("errores de compilación", "Un error de compilación es un *compilation error*."),
        ],
        "*Argument* = **parámetro o argumento** de una función. Traducción: «La función recibe **dos parámetros**». En una discusión, *argument* es «discusión» o «razonamiento».",
    ),
    q(
        "false-friends",
        "*«The service will **record** every login attempt.»* means:",
        ("El servicio registrará cada intento de inicio de sesión.", "Correcta: *record* = registrar, grabar."),
        [
            ("El servicio recordará cada intento de inicio de sesión.", "Falso amigo: «recordar» es *remember*."),
            ("El servicio rechazará cada intento de inicio de sesión.", "«Rechazar» es *reject* o *deny*."),
            ("El servicio repetirá cada intento de inicio de sesión.", "«Repetir» es *repeat* o *retry*."),
        ],
        "*To record* = **registrar, grabar** (*record* como nombre: registro). Traducción: «El servicio **registrará** cada intento de inicio de sesión».",
    ),
    q(
        "false-friends",
        "The service now handles **1 billion** requests per month. In Spanish, that is:",
        ("mil millones de peticiones al mes", "Correcta: *billion* = 10⁹ = mil millones."),
        [
            ("un billón de peticiones al mes", "Falso amigo: un billón español (10¹²) es un *trillion*."),
            ("un millón de peticiones al mes", "Un millón es *a million*."),
            ("cien millones de peticiones al mes", "Cien millones es *a hundred million*."),
        ],
        "En inglés, ***billion*** = **mil millones** (10⁹) y ***trillion*** = **billón** (10¹²). Es un error frecuente al traducir cifras de tráfico o de almacenamiento.",
    ),
    q(
        "false-friends",
        "*«Make sure the file names are **consistent** across all the folders.»* means:",
        ("Asegúrese de que los nombres de los ficheros sean coherentes en todas las carpetas.", "Correcta: *consistent* = coherente, uniforme."),
        [
            ("Asegúrese de que los nombres de los ficheros sean consistentes, es decir, sólidos y resistentes.", "Falso amigo: «consistente» (sólido) se diría *solid* o *robust*."),
            ("Asegúrese de que los nombres de los ficheros sean cortos en todas las carpetas.", "«Corto» es *short*."),
            ("Asegúrese de que los nombres de los ficheros sean distintos en todas las carpetas.", "«Distinto» es *different* o *unique*; es casi lo contrario."),
        ],
        "*Consistent* = **coherente, uniforme, que sigue siempre el mismo criterio**. Traducción: «Asegúrese de que los nombres de los ficheros sigan un **criterio coherente** en todas las carpetas».",
    ),
]
