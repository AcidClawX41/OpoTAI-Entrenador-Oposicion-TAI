# Inglés técnico de IT · 4. Leer errores, *logs* y RFC; redactar correos e incidencias

*Contenido de elaboración propia de OpoTAI, no oficial, nivel B1-B2.*

Los textos del examen son del día a día de un técnico: un mensaje de error, un registro, una nota de versión, un aviso de seguridad o un ticket. Este capítulo enseña a **descomponerlos** y a **escribir** los propios, que también ayuda a reconocer las fórmulas al leer.

## 1. Mensajes de error

Casi todos siguen el patrón **qué falló + por qué + qué hacer**.

| Mensaje | Traducción |
|---|---|
| *Access denied. You do not have permission to perform this action.* | Acceso denegado. No tiene permiso para realizar esta acción. |
| *The specified file could not be found.* | No se ha encontrado el fichero indicado. |
| *Connection timed out.* | Se agotó el tiempo de espera de la conexión. |
| *Unable to connect to the remote server.* | No se puede conectar con el servidor remoto. |
| *Insufficient disk space. Free up at least 2 GB and try again.* | Espacio en disco insuficiente. Libere al menos 2 GB y vuelva a intentarlo. |
| *Invalid username or password.* | Usuario o contraseña no válidos. |
| *Your session has expired. Please sign in again.* | Su sesión ha caducado. Vuelva a iniciar sesión. |
| *The certificate is not trusted.* | El certificado no es de confianza. |
| *This operation cannot be undone.* | Esta operación no se puede deshacer. |
| *Are you sure you want to proceed?* | ¿Seguro que desea continuar? |
| *Service unavailable. Try again later.* | Servicio no disponible. Inténtelo más tarde. |
| *Unexpected error. Contact your administrator.* | Error inesperado. Póngase en contacto con su administrador. |
| *Out of memory.* | Memoria agotada. |
| *Device not recognized.* | Dispositivo no reconocido. |

Palabras clave: ***unable to*** (no se puede), ***failed to*** (no se pudo), ***invalid*** (no válido), ***missing*** (falta), ***not found*** (no encontrado), ***denied*** (denegado), ***expired*** (caducado), ***pending*** (pendiente), ***retry*** (reintentar).

### Códigos de estado HTTP (muy citados en tickets)

| Código | Texto | Significado |
|---|---|---|
| 200 | *OK* | correcto |
| 301 / 302 | *Moved Permanently / Found* | redirección permanente / temporal |
| 400 | *Bad Request* | petición mal formada |
| 401 | *Unauthorized* | sin autenticar (faltan credenciales o no son válidas) |
| 403 | *Forbidden* | autenticado pero **sin permiso** |
| 404 | *Not Found* | recurso no encontrado |
| 408 | *Request Timeout* | tiempo de espera de la petición agotado |
| 429 | *Too Many Requests* | demasiadas peticiones (límite de frecuencia) |
| 500 | *Internal Server Error* | error interno del servidor |
| 502 | *Bad Gateway* | la pasarela recibió una respuesta no válida |
| 503 | *Service Unavailable* | servicio no disponible (sobrecarga o mantenimiento) |
| 504 | *Gateway Timeout* | la pasarela no recibió respuesta a tiempo |

## 2. *Logs* (registros)

Una línea de *log* suele tener **fecha y hora**, **nivel de gravedad**, **origen** y **mensaje**:

```text
2026-12-18 03:14:07 WARN  backup-agent  Disk usage at 91% on /var (threshold 90%)
2026-12-18 03:15:42 ERROR backup-agent  Backup job "nightly-db" failed: connection refused by 10.0.4.12:5432
2026-12-18 03:20:00 INFO  backup-agent  Retrying in 300 seconds (attempt 2 of 3)
```

Traducción: aviso, uso del disco al 91 % en `/var` (umbral del 90 %); error, la copia «nightly-db» falló porque el equipo 10.0.4.12 rechazó la conexión en el puerto 5432; información, se reintentará en 300 segundos (intento 2 de 3).

| Nivel | Significado |
|---|---|
| *DEBUG* / *TRACE* | detalle para depurar |
| *INFO* | información normal |
| *NOTICE* | normal pero significativo |
| *WARN* / *WARNING* | aviso: algo anómalo que todavía no es un fallo |
| *ERROR* | error: una operación falló |
| *CRITICAL* / *FATAL* / *EMERG* | crítico: el sistema o el servicio no puede seguir |

Expresiones típicas: ***threshold*** (umbral), ***exceeded*** (superado), ***refused*** (rechazado), ***reached*** (alcanzado), ***attempt*** (intento), ***retrying*** (reintentando), ***skipped*** (omitido), ***succeeded / completed successfully*** (se completó correctamente), ***aborted*** (abortado, interrumpido), ***deprecated*** (obsoleto).

## 3. RFC y especificaciones

Las RFC (*Request for Comments*) del IETF definen los protocolos de Internet. Claves para leerlas:

- **Palabras clave de la RFC 2119/8174** en mayúsculas (*MUST*, *SHOULD*, *MAY*): ver el capítulo 3.
- **Estructura**: *Abstract* (resumen), *Status of This Memo* (estado del documento), *Introduction*, *Terminology*, *Security Considerations* (consideraciones de seguridad), *IANA Considerations*, *References* (*normative* = obligatorias; *informative* = informativas).
- ***obsoletes*** / ***obsoleted by***: sustituye a / ha sido sustituida por; ***updates*** / ***updated by***: modifica a / modificada por.
- ***Standards Track***, ***Best Current Practice (BCP)***, ***Informational***, ***Experimental***: categorías de RFC.
- Fórmulas: *implementations MUST support…* (las implementaciones deben admitir…), *this document specifies…* (este documento especifica…), *for the purposes of this document* (a los efectos de este documento).

## 4. Redactar un correo o una incidencia de soporte

**Estructura** de un ticket: **asunto claro**, **qué pasa**, **desde cuándo**, **impacto**, **pasos para reproducirlo**, **qué se ha probado** y **qué se pide**.

```text
Subject: Unable to print from the check-in desks in Terminal 2

Hello Service Desk team,

Since 07:30 this morning, none of the six check-in desks in Terminal 2
(desks 201-206) have been able to print boarding passes. The printers show
"Ready", but jobs stay in the queue with the status "Error - Printing".

Impact: passengers are being checked in manually, which is causing delays.

Steps taken so far:
- Restarted two of the printers and one workstation: no change.
- Printing a test page from the printer panel works.

Could you please look into this as a priority? I can be reached on ext. 4521.

Kind regards,
Laura Gómez
Airport IT Support, Terminal 2
```

Fórmulas útiles:

| Para | Inglés |
|---|---|
| Abrir | *Hello / Dear Service Desk team,* · *I am writing to report…* |
| Describir | *Since [hora], …* · *The issue occurs when…* · *The following error appears: …* |
| Impacto | *This is affecting [n] users.* · *Critical operations are affected.* |
| Lo probado | *I have already tried…* · *Restarting the service did not solve the issue.* |
| Pedir | *Could you please…?* · *I would appreciate it if you could…* |
| Adjuntar | *Please find attached the log file.* · *I have attached a screenshot.* |
| Seguimiento | *Any update on this ticket?* · *I am following up on ticket #4512.* |
| Cerrar | *Thank you in advance.* · *Kind regards / Best regards,* |
| Respuesta de soporte | *We are looking into it.* · *The issue has been resolved.* · *Please confirm that you can now print.* · *We will close the ticket if we do not hear from you within 48 hours.* |

## Errores típicos

- Escribir *I have a doubt* (calco de «tengo una duda»): mejor *I have a question*.
- Usar *actual* por «actual» en un correo: *the **current** version*.
- Confundir *401* (sin autenticar) con *403* (autenticado sin permiso).
- Leer *WARN* como un fallo: es un **aviso**; el fallo es *ERROR*.
- Traducir *connection refused* como «conexión rehusada por el usuario»: es que el **equipo remoto rechazó** la conexión (no hay nada escuchando en ese puerto o un cortafuegos la rechaza activamente).
