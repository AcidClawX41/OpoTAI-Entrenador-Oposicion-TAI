# Inglés técnico de IT · 1. Vocabulario por áreas, siglas y acrónimos

*Contenido de elaboración propia de OpoTAI, no oficial, a nivel B1-B2. Pensado para la parte de inglés técnico de Aena (Técnico/a de Informática TIC, IIIJ05) y el inglés B2 de las plazas de informática de Aena y ENAIRE; ver `docs/datos/aena-enaire.md` del repositorio.*

En la prueba de Aena se lee un **texto técnico en inglés** y se contestan preguntas sobre su **traducción directa al español**. Fallar no suele deberse a la gramática, sino a **no reconocer un término** o a traducirlo «por el parecido». Este capítulo recoge el vocabulario que más aparece en manuales, avisos y tickets, agrupado por áreas y con la traducción que se usa en España.

## Cómo estudiar este vocabulario

- Aprende **la palabra en su colocación**: no *disk* a secas, sino *free disk space* (espacio libre en disco) o *disk quota* (cuota de disco).
- Fíjate en las **familias**: *configure* (verbo), *configuration* (nombre), *configurable* (adjetivo), *misconfiguration* (configuración errónea).
- Distingue el **sustantivo** del **verbo frasal**: *a backup* / *to back up*; *a login* / *to log in*; *a setup* / *to set up*; *a shutdown* / *to shut down*.

## Hardware

| Inglés | Español | Ejemplo y traducción |
|---|---|---|
| *motherboard* | placa base | *Replace the motherboard battery.* → Sustituya la pila de la placa base. |
| *power supply unit (PSU)* | fuente de alimentación | *The PSU fan is noisy.* → El ventilador de la fuente hace ruido. |
| *hard drive / hard disk drive (HDD)* | disco duro | |
| *solid-state drive (SSD)* | unidad de estado sólido | |
| *RAM / memory module* | memoria RAM / módulo de memoria | *Upgrade the RAM to 16 GB.* → Amplíe la RAM a 16 GB. |
| *slot* | ranura | *an empty PCIe slot* → una ranura PCIe libre |
| *port* | puerto (conector o puerto lógico) | *USB port*, *port 443* |
| *peripheral* | periférico | |
| *printer tray* | bandeja de la impresora | *Load paper into tray 2.* → Cargue papel en la bandeja 2. |
| *toner cartridge* | cartucho de tóner | |
| *screen / display* | pantalla | *external display* → monitor externo |
| *keyboard*, *mouse* | teclado, ratón | |
| *laptop* | portátil | |
| *docking station* | base de conexión | |
| *firmware* | firmware (software grabado en el dispositivo) | *Update the firmware before installing.* |
| *rack*, *blade server* | bastidor (rack), servidor *blade* | |
| *uninterruptible power supply (UPS)* | sistema de alimentación ininterrumpida (SAI) | |
| *overheating* | sobrecalentamiento | |
| *faulty* | defectuoso, averiado | *a faulty cable* → un cable defectuoso |
| *spare part* | pieza de repuesto | |

## Redes y comunicaciones

| Inglés | Español | Ejemplo y traducción |
|---|---|---|
| *network* | red | *local area network (LAN)* → red de área local |
| *switch*, *router* | conmutador, encaminador (se usan *switch* y *router*) | |
| *gateway* | pasarela; *default gateway*: puerta de enlace predeterminada | |
| *bandwidth* | ancho de banda | |
| *throughput* | rendimiento efectivo, caudal | *Throughput dropped by 40 %.* → El caudal cayó un 40 %. |
| *latency* | latencia | |
| *packet loss* | pérdida de paquetes | |
| *IP address*, *subnet mask* | dirección IP, máscara de subred | |
| *DNS lookup* | consulta DNS, resolución de nombres | |
| *lease* (DHCP) | concesión | *The DHCP lease expired.* → La concesión DHCP caducó. |
| *wireless access point* | punto de acceso inalámbrico | |
| *firewall rule* | regla del cortafuegos | |
| *to allow / to deny / to block* | permitir / denegar / bloquear | *Deny all inbound traffic by default.* |
| *inbound / outbound* | entrante / saliente | |
| *cabling* | cableado | |
| *outage* | caída, corte del servicio | *a network outage* → una caída de la red |
| *downtime / uptime* | tiempo de inactividad / tiempo en servicio | |
| *redundant link* | enlace redundante | |
| *to ping* | hacer ping, comprobar conectividad | |
| *handshake* | negociación (TCP, TLS) | |

## Sistemas operativos y administración

| Inglés | Español | Ejemplo y traducción |
|---|---|---|
| *operating system (OS)* | sistema operativo | |
| *boot / reboot* | arranque / reinicio | *The server failed to boot.* → El servidor no arrancó. |
| *to restart* | reiniciar | |
| *user account*, *privileges* | cuenta de usuario, privilegios | *administrator privileges* → permisos de administrador |
| *file system* | sistema de archivos | |
| *folder / directory* | carpeta / directorio | |
| *path* | ruta | *full path* → ruta completa |
| *permissions* | permisos | *read-only permissions* → permisos de solo lectura |
| *process*, *service*, *daemon* | proceso, servicio, demonio | |
| *scheduled task / cron job* | tarea programada | |
| *patch* | parche | *Apply the latest security patch.* → Aplique el último parche de seguridad. |
| *update / upgrade* | actualización (menor) / actualización a una versión superior | |
| *rollback* | marcha atrás, reversión | |
| *log file* | fichero de registro (*log*) | |
| *disk space* | espacio en disco | *low disk space* → poco espacio en disco |
| *driver* | controlador | ¡No es «conductor»! |
| *shell*, *command line* | intérprete de órdenes, línea de órdenes | |
| *virtual machine (VM)*, *host*, *guest* | máquina virtual, anfitrión, invitado | |
| *container* | contenedor | |

## Bases de datos

| Inglés | Español | Ejemplo y traducción |
|---|---|---|
| *database (DB)* | base de datos | |
| *table*, *row*, *column* | tabla, fila, columna | |
| *record*, *field* | registro, campo | ¡*record* aquí no es «recuerdo»! |
| *primary key*, *foreign key* | clave primaria, clave ajena (foránea) | |
| *query* | consulta | *a slow query* → una consulta lenta |
| *index* | índice | |
| *stored procedure*, *trigger* | procedimiento almacenado, disparador | |
| *transaction*, *commit*, *rollback* | transacción, confirmación, deshacer | |
| *lock / deadlock* | bloqueo / interbloqueo | |
| *backup / restore* | copia de seguridad / restauración | |
| *replication* | replicación | |
| *schema* | esquema | |
| *data warehouse* | almacén de datos | |
| *to drop a table* | eliminar una tabla | |
| *to retrieve data* | recuperar, obtener datos | |

## Desarrollo de software

| Inglés | Español | Ejemplo y traducción |
|---|---|---|
| *source code* | código fuente | |
| *to compile*, *build* | compilar, compilación (construcción) | *The build failed.* → La compilación falló. |
| *release* | versión publicada, entrega | *release notes* → notas de la versión |
| *bug* / *fix* | error, fallo / corrección | *bug fix* → corrección de errores |
| *feature* | funcionalidad, característica | *new features* → funciones nuevas |
| *deprecated* | obsoleto, en desuso (se retirará) | *This method is deprecated.* |
| *library* | biblioteca | ¡No es «librería»! |
| *framework* | marco de trabajo | |
| *repository*, *branch*, *merge* | repositorio, rama, fusión | |
| *pull request* | solicitud de integración | |
| *unit test*, *test case* | prueba unitaria, caso de prueba | |
| *requirement* | requisito | |
| *deployment* | despliegue | |
| *to debug* | depurar | |
| *exception*, *stack trace* | excepción, traza de la pila | |
| *backward compatible* | compatible con versiones anteriores | |
| *user interface (UI)* | interfaz de usuario | |
| *API endpoint* | punto de acceso de la API | |

## Ciberseguridad

| Inglés | Español | Ejemplo y traducción |
|---|---|---|
| *threat*, *vulnerability*, *risk* | amenaza, vulnerabilidad, riesgo | |
| *exploit* | código o técnica que aprovecha una vulnerabilidad | |
| *malware*, *ransomware* | software malicioso, secuestro de datos | |
| *phishing* | suplantación (correo fraudulento) | |
| *breach* | brecha, violación (de seguridad) | *data breach* → brecha de datos |
| *password*, *passphrase* | contraseña, frase de paso | |
| *multi-factor authentication (MFA)* | autenticación multifactor | |
| *encryption / decryption* | cifrado / descifrado | |
| *certificate*, *expired certificate* | certificado, certificado caducado | |
| *access control* | control de acceso | |
| *least privilege* | mínimo privilegio | |
| *incident response* | respuesta a incidentes | |
| *to mitigate* | mitigar, atenuar | |
| *to disclose* | revelar, divulgar | *Do not disclose your password.* |
| *suspicious* | sospechoso | |
| *to report* | notificar, comunicar | ¡No siempre «reportar»! |
| *audit trail* | registro de auditoría | |
| *compliance* | cumplimiento (normativo) | |

## Cloud, virtualización e IA

| Inglés | Español | Ejemplo y traducción |
|---|---|---|
| *cloud provider* | proveedor de nube | |
| *on-premises* | en las instalaciones propias, local | |
| *scalability*, *to scale out / up* | escalabilidad, escalar horizontal / verticalmente | |
| *availability zone* | zona de disponibilidad | |
| *tenant*, *multi-tenant* | inquilino, multiinquilino | |
| *storage bucket* | contenedor de almacenamiento | |
| *workload* | carga de trabajo | |
| *pay-as-you-go* | pago por uso | |
| *machine learning*, *model*, *training* | aprendizaje automático, modelo, entrenamiento | |
| *dataset* | conjunto de datos | |
| *bias* | sesgo | |
| *prompt* | instrucción (entrada que se da al modelo) | |
| *large language model (LLM)* | gran modelo de lenguaje | |
| *hallucination* | alucinación (respuesta inventada) | |

## Servicio TI e ITIL

| Inglés | Español | Ejemplo y traducción |
|---|---|---|
| *service desk / help desk* | centro de servicio al usuario / soporte | |
| *ticket* | incidencia, ticket | *to raise / log a ticket* → abrir una incidencia |
| *incident*, *problem*, *change* | incidente, problema, cambio | |
| *service request* | petición de servicio | |
| *workaround* | solución temporal, alternativa | *A workaround is available.* → Hay una solución provisional. |
| *root cause* | causa raíz | |
| *to escalate* | escalar (pasar a un nivel superior) | |
| *service level agreement (SLA)* | acuerdo de nivel de servicio (ANS) | |
| *priority*, *impact*, *urgency* | prioridad, impacto, urgencia | |
| *resolution time* | tiempo de resolución | |
| *maintenance window* | ventana de mantenimiento | |
| *configuration item (CI)* | elemento de configuración | |
| *end user* | usuario final | |
| *on call* | de guardia | |

## Aeropuertos y navegación aérea (contexto de Aena y ENAIRE)

Los textos de las pruebas son de informática, pero el **contexto** puede ser aeroportuario. Estas palabras aparecen en avisos e incidencias de sistemas:

| Inglés | Español |
|---|---|
| *air traffic control (ATC)* | control de tránsito aéreo |
| *air navigation service provider (ANSP)* | proveedor de servicios de navegación aérea (ENAIRE lo es) |
| *control tower*, *area control centre (ACC)* | torre de control, centro de control de área |
| *flight information display system (FIDS)* | sistema de información de vuelos (pantallas) |
| *baggage handling system* | sistema de tratamiento de equipajes |
| *check-in desk*, *boarding gate* | mostrador de facturación, puerta de embarque |
| *apron*, *runway*, *terminal* | plataforma, pista, terminal |
| *airside / landside* | lado aire / lado tierra |
| *NOTAM* (*notice to airmen*) | aviso a los navegantes aéreos |
| *radar*, *surveillance* | radar, vigilancia |
| *critical system*, *24/7 operations* | sistema crítico, servicio ininterrumpido |

## Siglas y acrónimos más frecuentes

| Sigla | Desarrollo | Español |
|---|---|---|
| ACL | *Access Control List* | lista de control de acceso |
| API | *Application Programming Interface* | interfaz de programación de aplicaciones |
| BYOD | *Bring Your Own Device* | traiga su propio dispositivo |
| CPU | *Central Processing Unit* | unidad central de procesamiento |
| CVE | *Common Vulnerabilities and Exposures* | catálogo público de vulnerabilidades |
| DBMS | *Database Management System* | sistema gestor de bases de datos (SGBD) |
| DHCP | *Dynamic Host Configuration Protocol* | protocolo de configuración dinámica |
| DNS | *Domain Name System* | sistema de nombres de dominio |
| DoS / DDoS | *(Distributed) Denial of Service* | denegación de servicio (distribuida) |
| DRP | *Disaster Recovery Plan* | plan de recuperación ante desastres |
| ETA | *Estimated Time of Arrival* | hora estimada (de llegada, de resolución) |
| FAQ | *Frequently Asked Questions* | preguntas frecuentes |
| FYI | *For Your Information* | para su información |
| GUI | *Graphical User Interface* | interfaz gráfica de usuario |
| HTTPS | *Hypertext Transfer Protocol Secure* | HTTP seguro |
| IaaS / PaaS / SaaS | *Infrastructure / Platform / Software as a Service* | infraestructura / plataforma / software como servicio |
| IDS / IPS | *Intrusion Detection / Prevention System* | sistema de detección / prevención de intrusiones |
| KPI | *Key Performance Indicator* | indicador clave de rendimiento |
| MFA | *Multi-Factor Authentication* | autenticación multifactor |
| MTBF / MTTR | *Mean Time Between Failures / To Repair* | tiempo medio entre fallos / de reparación |
| NAS / SAN | *Network Attached Storage / Storage Area Network* | almacenamiento en red / red de almacenamiento |
| OS | *Operating System* | sistema operativo |
| RAID | *Redundant Array of Independent Disks* | conjunto redundante de discos |
| RFC | *Request for Comments* | documento de estándares de Internet (IETF) |
| RPO / RTO | *Recovery Point / Time Objective* | punto / tiempo de recuperación objetivo |
| SLA | *Service Level Agreement* | acuerdo de nivel de servicio |
| SSO | *Single Sign-On* | inicio de sesión único |
| TBD | *To Be Determined* | por determinar |
| UPS | *Uninterruptible Power Supply* | SAI |
| VLAN | *Virtual LAN* | red local virtual |
| VPN | *Virtual Private Network* | red privada virtual |

Cuidado con las siglas que **cambian de orden** en español: *UPS* → SAI, *DBMS* → SGBD, *SLA* → ANS, *OS* → SO.

## Errores típicos de vocabulario

- **Traducir palabra por palabra** las colocaciones: *to run a script* es «ejecutar un *script*», no «correr»; *to raise an exception* es «lanzar una excepción», no «levantar».
- **Confundir *update* y *upgrade***: *update* corrige o mejora dentro de la misma versión; *upgrade* pasa a una versión superior (*upgrade to Windows 11*).
- **Confundir *backup* (nombre) y *back up* (verbo)**: *Back up your files* → «Haga copia de sus archivos»; *The backup failed* → «La copia de seguridad falló».
- **Confundir *log in* y *log on*/*sign in***: significan lo mismo (iniciar sesión); *log out*/*sign out* es cerrar sesión.
- **Pensar que *outage* es «salida»**: es un **corte o caída** del servicio.
