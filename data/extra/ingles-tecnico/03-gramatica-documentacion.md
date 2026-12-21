# Inglés técnico de IT · 3. Gramática para leer documentación técnica

*Contenido de elaboración propia de OpoTAI, no oficial, nivel B1-B2.*

La documentación técnica usa pocas estructuras, pero las repite sin parar: **pasiva**, **modales de obligación**, **condicionales**, **imperativos** y **comparativos**. Dominarlas basta para traducir con precisión un manual, una especificación o un aviso, que es lo que pide la prueba.

## 1. Voz pasiva

Se usa cuando importa **la acción**, no quién la hace: *The data **is encrypted** at rest.*

**Forma:** *be* (en el tiempo que toque) + **participio**.

| Tiempo | Ejemplo | Traducción natural |
|---|---|---|
| Presente | *Logs **are rotated** daily.* | Los registros **se rotan** a diario. |
| Pasado | *The server **was restarted** at 03:00.* | El servidor **se reinició** a las 03:00. |
| Presente perfecto | *The issue **has been fixed**.* | El problema **se ha corregido**. |
| Futuro | *Access **will be revoked**.* | **Se revocará** el acceso. |
| Con modal | *Passwords **must be changed** every 90 days.* | Las contraseñas **deben cambiarse** cada 90 días. |
| Continuo | *Your request **is being processed**.* | Su solicitud **se está tramitando**. |

- En español suele quedar mejor la **pasiva refleja** («se rotan») que la perifrástica («son rotados»).
- El agente aparece con *by*: *The patch was released **by** the vendor* → El fabricante publicó el parche.
- **Trampa:** *The file **was deleted*** (alguien lo borró) ≠ *The file **had been deleted*** (ya estaba borrado antes de otro momento pasado).

## 2. Modales en especificaciones y políticas

En normas, especificaciones y políticas, cada modal tiene un peso preciso. Las RFC lo fijan en la **RFC 2119** (aclarada por la RFC 8174): las palabras clave solo tienen ese valor cuando van **en mayúsculas**.

| Modal | Valor | Traducción | Ejemplo |
|---|---|---|---|
| ***must*** / ***shall*** / ***required*** | obligación absoluta | debe, deberá, es obligatorio | *The client MUST validate the certificate.* → El cliente debe validar el certificado. |
| ***must not*** / ***shall not*** | prohibición absoluta | no debe, está prohibido | *Passwords MUST NOT be stored in plain text.* → Las contraseñas no deben guardarse en claro. |
| ***should*** / ***recommended*** | recomendación fuerte: se puede no seguir con motivo justificado | debería, se recomienda | *Servers SHOULD use TLS 1.3.* → Los servidores deberían usar TLS 1.3. |
| ***should not*** / ***not recommended*** | desaconsejado | no debería, no se recomienda | |
| ***may*** / ***optional*** | opcional, permitido | puede, es opcional | *The server MAY close idle connections.* → El servidor puede cerrar las conexiones inactivas. |

Fuera de las RFC:

- ***can*** = capacidad o posibilidad (*The tool can export to CSV* → la herramienta puede exportar a CSV); ***cannot*** = imposibilidad.
- ***need not*** / ***don't have to*** = **no hace falta** (no es prohibición): *You don't have to restart* → No es necesario reiniciar.
- ***must not*** = **prohibido**: *You must not share your token* → No debe compartir su *token*.
- ***might*** / ***could*** = posibilidad remota: *This might cause data loss* → Esto podría provocar pérdida de datos.
- ***would*** = condicional o petición cortés: *Would you send me the logs?* → ¿Podría enviarme los registros?

**Trampa clásica:** *must not* (prohibido) frente a *don't have to* (no obligatorio). Y *should* **no** es obligación absoluta.

## 3. Condicionales en manuales

| Tipo | Forma | Uso | Ejemplo y traducción |
|---|---|---|---|
| **Cero** | *If* + presente, presente | hechos y comportamiento del sistema | *If the disk is full, the service stops.* → Si el disco está lleno, el servicio se para. |
| **Primero** | *If* + presente, *will* + infinitivo | consecuencia probable | *If you delete this key, the app will not start.* → Si borra esta clave, la aplicación no arrancará. |
| **Imperativo** | *If* + presente, imperativo | instrucción condicionada | *If the error persists, contact the service desk.* → Si el error continúa, póngase en contacto con soporte. |
| **Segundo** | *If* + pasado, *would* + infinitivo | hipótesis | *If we had more licences, we would deploy it to all users.* → Si tuviéramos más licencias, lo instalaríamos a todos. |
| **Tercero** | *If* + *had* + participio, *would have* + participio | pasado irreal | *If we had tested it, we would have found the bug.* → Si lo hubiéramos probado, habríamos encontrado el fallo. |

Otros conectores condicionales muy frecuentes:

- ***unless*** = a menos que, salvo que (**si no**): *Do not reboot unless instructed* → No reinicie a menos que se le indique.
- ***provided (that)* / *as long as*** = siempre que.
- ***in case*** = por si (acaso): *Keep a copy in case the upgrade fails* → Guarde una copia por si falla la actualización.
- ***otherwise*** = de lo contrario.
- ***Should you need*** (inversión formal) = si necesita: *Should you need assistance, call ext. 4000.*

## 4. Imperativos en procedimientos

Los procedimientos y las guías de instalación se escriben en **imperativo**: infinitivo sin *to* y sin sujeto.

```text
1. Open the Control Panel.
2. Select "Network and Internet".
3. Do not disconnect the device during the update.
4. Make sure that the firmware version is 2.4 or later.
5. Click "Apply" and wait until the LED turns green.
```

Traducción: 1. Abra el Panel de control. 2. Seleccione «Redes e Internet». 3. No desconecte el dispositivo durante la actualización. 4. Asegúrese de que la versión del firmware es la 2.4 o posterior. 5. Pulse «Aplicar» y espere hasta que el LED se ponga verde.

- El negativo es ***do not*** / ***don't*** + verbo.
- ***Make sure (that)*** / ***ensure (that)*** = asegúrese de que.
- ***Please*** suaviza: *Please restart your computer.*
- En español se traduce con **usted** (formal) o con infinitivo en listas: «Abrir el Panel de control».

## 5. Comparativos y superlativos

| Regla | Ejemplo | Traducción |
|---|---|---|
| Adjetivo corto + *-er* / *the -est* | *faster*, *the fastest* | más rápido, el más rápido |
| Adjetivo largo: *more* / *the most* | *more secure*, *the most reliable* | más seguro, el más fiable |
| Irregulares | *good → better → best*; *bad → worse → worst*; *far → further* | mejor, peor, más lejos/adicional |
| Igualdad | *as fast as* / *not as fast as* | tan rápido como / no tan rápido como |
| Menos | *less expensive than*, *fewer errors than* | menos caro que, menos errores que |
| Progresión | *the more users, the slower the system* | cuantos más usuarios, más lento el sistema |

- ***fewer*** con contables (*fewer errors*), ***less*** con incontables (*less memory*).
- ***later*** = más tarde / posterior: *version 2.4 **or later*** → la versión 2.4 **o posterior**; ***earlier*** = anterior.
- ***up to*** = hasta (como máximo): *up to 10 Gbps*; ***at least*** = al menos.

## 6. Otras estructuras útiles

- **Tiempos en notas de versión e incidencias**: *has been fixed* (presente perfecto: ya está corregido), *was reported* (pasado: se notificó), *is being investigated* (se está investigando), *will be released* (se publicará).
- **Sustantivos en cadena** (*noun stacks*): se traducen **de derecha a izquierda**: *database connection pool size* → tamaño del *pool* de conexiones de la base de datos; *user password reset request* → solicitud de restablecimiento de la contraseña del usuario.
- **Gerundio como sujeto**: *Running the script as root is not recommended* → No se recomienda ejecutar el *script* como *root*.
- ***used to*** + infinitivo = solía (*It used to work* → antes funcionaba) ≠ ***be used to*** + -ing = estar acostumbrado.
- ***since*** (desde, con un punto en el tiempo; también «ya que») ≠ ***for*** (durante, con un periodo): *since Monday* / *for three days*.
- ***while*** = mientras (o «aunque»); ***whereas*** = mientras que (contraste).
- ***either… or*** = o… o; ***neither… nor*** = ni… ni.
- ***such as*** = como (ejemplos); ***e.g.*** = por ejemplo; ***i.e.*** = es decir.

## Errores típicos de gramática

- Traducir *should* como «debe»: es **debería** (recomendación).
- Traducir *don't have to* como «no debe»: es **no hace falta**.
- Confundir *unless* con *if*: *unless* equivale a **si no**.
- Traducir las pasivas como «es/son + participio» en todos los casos: en español natural, **pasiva refleja**.
- Leer *2.4 or later* como «2.4 o más tarde»: es **o posterior** (versión).
- Traducir los *noun stacks* de izquierda a derecha.
