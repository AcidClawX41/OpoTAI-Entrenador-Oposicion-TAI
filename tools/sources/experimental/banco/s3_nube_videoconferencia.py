# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Supuesto 3 (bloques II y IV): migración a la nube de un servicio con videoconferencia."""

from banco.comun import q

A = "assets/opotai-experimental-2027"
ENS = "Real Decreto 311/2022 (ENS)"

STATEMENT = f"""*Supuesto de elaboración propia, no oficial. Combina los bloques II (tema II.2, elementos de videoconferencia) y IV (cloud computing, redes, seguridad y administración de sistemas), con alguna cuestión del Esquema Nacional de Seguridad. El organismo es ficticio.*

El Organismo Autónomo de Formación Pública (OAFP) imparte cursos en línea al personal de las Administraciones públicas mediante **AULA-RED**, un servicio propio de aulas virtuales con videoconferencia. Hasta ahora funcionaba íntegramente en el CPD del organismo, que se ha quedado pequeño en los periodos de matrícula.

La Subdirección de Sistemas ha decidido **migrar AULA-RED a una nube pública**, manteniendo en el CPD las salas de videoconferencia físicas y el directorio activo. La arquitectura resultante es la siguiente:

![Arquitectura híbrida de AULA-RED: a la izquierda, el CPD del organismo con las salas de videoconferencia SIP y H.323, la pasarela SIP-WebRTC, el directorio activo, el router VPN y la conexión a Red SARA; a la derecha, la nube pública con la VPC 10.50.0.0/16 y sus subredes pública, de medios, de aplicación y de datos, el almacenamiento de objetos y la pasarela VPN; arriba, los participantes desde Internet; abajo, el correo y la ofimática en SaaS.]({A}/s3-nube.svg)

*Transcripción de la arquitectura:*

| Ubicación | Elemento | Detalle |
|---|---|---|
| CPD (10.20.0.0/16) | Salas de videoconferencia | Equipos SIP y H.323, cámaras PTZ alimentadas por PoE |
| CPD | Pasarela SIP ↔ WebRTC | 10.20.5.10; conecta las salas con las aulas virtuales |
| CPD | Directorio activo | Identidades e inicio de sesión único (SSO) |
| CPD | Router VPN | Túnel IPsec de sitio a sitio con la VPC; conexión a Red SARA |
| VPC, subred pública 10.50.1.0/24 | Balanceador de capa 7 | Termina TLS en el puerto 443 |
| VPC, subred pública | Servidores TURN | Puertos 3478 y 443 |
| VPC, subred de medios 10.50.10.0/23 | SFU (servidor de medios) | Máquinas virtuales gestionadas por el OAFP en un grupo de autoescalado de 2 a 12 instancias |
| VPC, subred de aplicación 10.50.20.0/24 | Aplicación web | Servicio gestionado de aplicaciones (PaaS) con contenedores Java |
| VPC, subred de datos 10.50.30.0/24 | Base de datos | PostgreSQL gestionado (PaaS), sin acceso desde Internet |
| Nube, fuera de la VPC | Almacenamiento de objetos | Grabaciones de las sesiones, accesibles por HTTPS |
| VPC | Pasarela VPN | IKEv2, puertos UDP 500 y 4500 |
| SaaS | Correo y ofimática | Contratados como servicio |

Los participantes se conectan desde el navegador con **WebRTC**. En cada sesión, cada participante envía al SFU un único flujo de vídeo y audio de **2 Mbit/s** y recibe del SFU los flujos de los demás participantes.

Tras la valoración del ENS, la información y los servicios de AULA-RED tienen nivel **MEDIO** en confidencialidad, integridad y disponibilidad y nivel **BAJO** en autenticidad y trazabilidad. La empresa proveedora de la nube presta el servicio al OAFP mediante contrato.

Usted forma parte del Servicio de Sistemas y Comunicaciones del OAFP. Responda a las cuestiones que se plantean a continuación."""

CASE = {
    "title": "Segunda parte · Supuesto 3 (bloques II y IV) · AULA-RED en la nube",
    "block": "IV",
    "statement": STATEMENT,
    "media": [],
    "questions": [
        q(
            "IV.3",
            "Según el modelo de servicio, ¿cuál de los siguientes elementos de AULA-RED es un servicio PaaS?",
            [
                "Las máquinas virtuales del SFU que administra el OAFP.",
                "El PostgreSQL gestionado de la subred de datos.",
                "El correo y la ofimática contratados como servicio.",
                "El router VPN del CPD.",
            ],
            "B",
            "En una **base de datos gestionada** el proveedor se ocupa del servidor, el sistema "
            "operativo, la instalación del SGBD, sus parches y las copias automáticas; el OAFP solo "
            "gestiona sus bases de datos, usuarios y datos: es **PaaS**. Las máquinas virtuales del SFU "
            "son **IaaS**, el correo y la ofimática, **SaaS**, y el router del CPD es infraestructura "
            "propia.",
            [
                "Son máquinas virtuales cuyo sistema operativo administra el OAFP: IaaS.",
                None,
                "Se usan como aplicación lista del proveedor: SaaS.",
                "Es equipamiento propio del CPD, no un servicio en la nube.",
            ],
            tags=["supuesto", "bloque-iv", "paas"],
        ),
        q(
            "IV.3",
            "Con la arquitectura descrita, que combina el CPD propio con la nube pública unidos por un túnel VPN, el modelo de despliegue de AULA-RED es una nube:",
            ["Híbrida.", "Comunitaria.", "Privada.", "Pública pura."],
            "A",
            "Una **nube híbrida** combina dos o más infraestructuras distintas (aquí, los recursos "
            "**propios** del CPD y la **nube pública**) que siguen siendo entidades separadas, pero "
            "están unidas por tecnología que permite mover datos y aplicaciones entre ellas.",
            [
                None,
                "Una nube comunitaria la comparten organizaciones con intereses comunes; no es el caso.",
                "Parte del servicio está en una nube pública, así que no es solo privada.",
                "El CPD sigue alojando las salas, la pasarela y el directorio activo.",
            ],
            tags=["supuesto", "bloque-iv", "nube-hibrida"],
        ),
        q(
            "IV.3",
            "El grupo de autoescalado del SFU pasa de 2 a 12 instancias en los periodos de matrícula y vuelve a 2 después, pagando solo por lo usado. ¿Qué características esenciales de la nube según el NIST ilustra?",
            [
                "Acceso amplio a la red y agrupación de recursos.",
                "Autoservicio bajo demanda y portabilidad.",
                "Elasticidad rápida y servicio medido.",
                "Multiinquilino y soberanía del dato.",
            ],
            "C",
            "La **elasticidad rápida** permite ampliar y reducir recursos, incluso automáticamente, "
            "según la demanda; el **servicio medido** factura por el consumo real. Juntas son la base "
            "del ahorro frente a dimensionar el CPD para el pico de carga.",
            [
                "Son características esenciales, pero no las que ilustra el autoescalado con pago por uso.",
                "La portabilidad no es una de las cinco características esenciales del NIST.",
                None,
                "La soberanía del dato no es una característica esencial del NIST.",
            ],
            refs=["NIST SP 800-145"],
            tags=["supuesto", "bloque-iv", "elasticidad"],
        ),
        q(
            "IV.3",
            "¿Quién debe aplicar los parches de seguridad del sistema operativo de las máquinas virtuales del SFU?",
            [
                "El proveedor de la nube, porque es su infraestructura.",
                "El OAFP, porque en IaaS el cliente administra el sistema operativo invitado.",
                "Nadie: el autoescalado sustituye las instancias y no hacen falta parches.",
                "El fabricante del software del SFU, de forma automática.",
            ],
            "B",
            "En el **modelo de responsabilidad compartida** de **IaaS**, el proveedor protege la "
            "infraestructura física, la red y el hipervisor; el **cliente** es responsable del "
            "**sistema operativo invitado**, sus parches, el software y la configuración. Con "
            "autoescalado, lo práctico es mantener una **imagen base parcheada** de la que se crean "
            "las instancias.",
            [
                "El proveedor responde de la capa física y de virtualización, no del sistema operativo invitado.",
                None,
                "Las instancias nuevas se crean desde una imagen que también hay que mantener parcheada.",
                "El fabricante publica las actualizaciones, pero aplicarlas corresponde a quien administra las máquinas.",
            ],
            tags=["supuesto", "bloque-iv", "responsabilidad-compartida"],
        ),
        q(
            "IV.7",
            "¿Cuántas direcciones IPv4 utilizables para equipos tiene la subred de medios 10.50.10.0/23, sin contar las reservas adicionales que pueda hacer el proveedor de la nube?",
            ["254", "512", "1022", "510"],
            "D",
            "Un prefijo **/23** deja 32 − 23 = **9 bits** para equipos: 2⁹ = **512** direcciones, de "
            "las que se restan la de **red** y la de **difusión**: **510** utilizables. Algunos "
            "proveedores de nube reservan además unas pocas direcciones de cada subred para sus "
            "servicios.",
            [
                "Corresponde a un /24.",
                "Es el total de direcciones del bloque, incluidas la de red y la de difusión.",
                "Corresponde a un /22.",
                None,
            ],
            tags=["supuesto", "bloque-iv", "subredes", "ipv4"],
        ),
        q(
            "IV.7",
            "¿Cuál es la dirección de difusión (broadcast) de la subred 10.50.10.0/23?",
            ["10.50.11.255", "10.50.10.255", "10.50.12.255", "10.50.255.255"],
            "A",
            "La máscara /23 es **255.255.254.0**: el tercer octeto varía en bloques de 2. La subred "
            "abarca de **10.50.10.0** a **10.50.11.255**, que es la dirección de **difusión** (todos los "
            "bits de equipo a 1). Los equipos van de 10.50.10.1 a 10.50.11.254.",
            [
                None,
                "Sería la difusión de 10.50.10.0/24; con /23 la subred incluye también 10.50.11.x.",
                "10.50.12.x ya pertenece a la subred siguiente (10.50.12.0/23).",
                "Es la difusión de 10.50.0.0/16, la VPC completa.",
            ],
            tags=["supuesto", "bloque-iv", "subredes", "broadcast"],
        ),
        q(
            "IV.7",
            "Las instancias del SFU, con direcciones 10.50.10.x, necesitan descargar actualizaciones de Internet sin poder recibir conexiones iniciadas desde fuera. ¿Qué elemento lo permite?",
            [
                "Asignar a cada instancia una dirección pública fija y abrir todos los puertos.",
                "Un servidor DHCP en la subred de datos.",
                "Una pasarela NAT de salida, porque 10.0.0.0/8 es un rango privado (RFC 1918) que no se enruta en Internet.",
                "Un registro DNS de tipo MX.",
            ],
            "C",
            "Las direcciones **10.0.0.0/8** son **privadas** (RFC 1918) y no se enrutan en Internet. "
            "Una **pasarela NAT** traduce las conexiones **salientes** a una dirección pública y "
            "devuelve las respuestas, pero no permite conexiones **entrantes** no solicitadas. El "
            "tráfico de medios de los participantes entra por los servicios publicados (balanceador, "
            "TURN).",
            [
                "Expondría todas las instancias a conexiones entrantes, en contra del mínimo privilegio.",
                "DHCP asigna direcciones dentro de la red, no da salida a Internet.",
                None,
                "Un registro MX indica los servidores de correo de un dominio.",
            ],
            refs=["RFC 1918"],
            tags=["supuesto", "bloque-iv", "nat", "rfc1918"],
        ),
        q(
            "II.2",
            "¿Para qué sirven los servidores TURN de la subred pública?",
            [
                "Para traducir los nombres de las aulas a direcciones IP.",
                "Para retransmitir el audio y el vídeo cuando el participante no puede intercambiarlos directamente por estar tras un NAT o un cortafuegos restrictivo.",
                "Para grabar las sesiones en el almacenamiento de objetos.",
                "Para autenticar a los usuarios contra el directorio activo.",
            ],
            "B",
            "En WebRTC, **ICE** prueba varias rutas para el medio: directa, la dirección pública "
            "descubierta con **STUN** y, si todo falla, un **relé TURN**, que recibe y reenvía el "
            "tráfico. Ofrecer TURN por el puerto **443** permite atravesar cortafuegos corporativos "
            "que solo dejan salir HTTPS.",
            [
                "La resolución de nombres es tarea del DNS.",
                None,
                "TURN no graba; solo retransmite el tráfico.",
                "La autenticación de usuarios se hace con el directorio activo y el SSO, no con TURN.",
            ],
            refs=["RFC 8656 (TURN)", "RFC 8445 (ICE)"],
            tags=["supuesto", "bloque-ii", "webrtc", "turn"],
        ),
        q(
            "II.2",
            "AULA-RED usa un SFU (Selective Forwarding Unit) en lugar de una MCU (Multipoint Control Unit). ¿Cuál es la diferencia?",
            [
                "El SFU solo admite audio y la MCU admite audio y vídeo.",
                "La MCU no permite más de dos participantes.",
                "El SFU cifra los flujos y la MCU nunca puede hacerlo.",
                "El SFU reenvía a cada participante los flujos de los demás sin decodificarlos ni mezclarlos, mientras que la MCU los decodifica y compone una única imagen mezclada, con mucho más consumo de CPU.",
            ],
            "D",
            "Un **SFU** actúa como un enrutador de medios: recibe el flujo de cada participante y "
            "**reenvía** selectivamente los flujos (sin transcodificar) a los demás. Consume poca CPU "
            "pero mucho ancho de banda de salida. Una **MCU** **decodifica, mezcla y recodifica** una "
            "composición única para cada participante: menos ancho de banda para el cliente, pero "
            "mucho más proceso en el servidor.",
            [
                "Ambos manejan audio y vídeo.",
                "Las MCU sirven precisamente para conferencias multipunto.",
                "Los dos pueden trabajar con flujos cifrados (SRTP); la MCU, además, necesita descifrarlos para mezclarlos.",
                None,
            ],
            tags=["supuesto", "bloque-ii", "sfu", "mcu"],
        ),
        q(
            "II.2",
            "En una sesión de 10 participantes con la cámara activada, según las condiciones del enunciado, ¿qué ancho de banda de salida necesita el SFU para esa sesión?",
            ["180 Mbit/s.", "20 Mbit/s.", "200 Mbit/s.", "18 Mbit/s."],
            "A",
            "Cada participante recibe los flujos de los **otros 9**: 9 × 2 Mbit/s = 18 Mbit/s por "
            "participante. Para los 10 participantes, el SFU envía **10 × 9 × 2 = 180 Mbit/s**. La "
            "**entrada** al SFU es solo de 10 × 2 = 20 Mbit/s. Por eso el tráfico de salida de un SFU "
            "crece aproximadamente con el cuadrado del número de participantes.",
            [
                None,
                "Es el tráfico de entrada al SFU (10 flujos de 2 Mbit/s).",
                "Supondría enviar a cada participante también su propio flujo (10 × 10 × 2).",
                "Es lo que recibe un solo participante (9 × 2 Mbit/s).",
            ],
            tags=["supuesto", "bloque-ii", "ancho-de-banda", "calculo"],
        ),
        q(
            "II.2",
            "¿Por qué hace falta la pasarela SIP ↔ WebRTC del CPD?",
            [
                "Porque los navegadores no admiten ningún códec de vídeo.",
                "Porque las cámaras PTZ necesitan una pasarela para recibir alimentación PoE.",
                "Porque los equipos de las salas usan SIP o H.323 y los navegadores usan WebRTC; la pasarela adapta la señalización y, si es necesario, los medios entre ambos mundos.",
                "Porque Red SARA solo transporta tráfico SIP.",
            ],
            "C",
            "Los equipos de sala tradicionales hablan **SIP** (IETF) o **H.323** (UIT-T), mientras que "
            "los navegadores usan **WebRTC**, con su propia señalización, ICE y medios cifrados con "
            "DTLS-SRTP. Una **pasarela** (*gateway*) interconecta ambos: traduce la señalización y, si "
            "los códecs o el cifrado no coinciden, transcodifica los medios.",
            [
                "WebRTC exige códecs de vídeo (VP8 y H.264), así que los navegadores sí los admiten.",
                "La alimentación PoE la da el conmutador o un inyector, no una pasarela de señalización.",
                None,
                "Red SARA es una red de comunicaciones entre Administraciones que transporta tráfico IP en general.",
            ],
            tags=["supuesto", "bloque-ii", "sip", "h323", "webrtc"],
        ),
        q(
            "II.2",
            "En WebRTC, el audio y el vídeo de las aulas viajan cifrados obligatoriamente mediante:",
            [
                "FTP sobre SSL (FTPS).",
                "SRTP con claves negociadas por DTLS (DTLS-SRTP).",
                "IPsec en modo transporte entre los navegadores.",
                "Ningún cifrado: WebRTC transmite los medios en claro.",
            ],
            "B",
            "WebRTC exige que los medios viajen por **SRTP** (Secure RTP), con las claves negociadas "
            "mediante un intercambio **DTLS** sobre el propio canal de medios (**DTLS-SRTP**). Los "
            "canales de datos usan SCTP sobre DTLS. No existe un modo sin cifrar.",
            [
                "FTPS es un protocolo de transferencia de ficheros.",
                None,
                "IPsec protege tráfico entre redes o equipos, pero no es el mecanismo de WebRTC.",
                "El cifrado de los medios es obligatorio en WebRTC.",
            ],
            refs=["RFC 8827 (WebRTC Security Architecture)", "RFC 5764 (DTLS-SRTP)"],
            tags=["supuesto", "bloque-ii", "webrtc", "srtp"],
        ),
        q(
            "II.2",
            "Según la Recomendación UIT-T G.114, para que una conversación interactiva por voz o videoconferencia resulte aceptable para la mayoría de los usuarios, el retardo en un sentido (boca a oído) no debería superar:",
            ["10 ms.", "1 segundo.", "500 ms.", "150 ms."],
            "D",
            "La **G.114** de la UIT-T indica que hasta unos **150 ms** de retardo en un sentido la "
            "mayoría de las aplicaciones interactivas no se ven afectadas, y que por encima de unos "
            "400 ms no es aceptable para la planificación general de redes. Por eso se colocan los "
            "servidores de medios cerca de los usuarios y se prioriza el tráfico de tiempo real.",
            [
                "Es un objetivo muy por debajo de lo que exige la conversación interactiva.",
                "Con un segundo de retardo la conversación resulta muy difícil.",
                "500 ms supera el límite de unos 400 ms que la recomendación considera inaceptable para planificar redes.",
                None,
            ],
            refs=["Recomendación UIT-T G.114"],
            tags=["supuesto", "bloque-ii", "latencia", "qos"],
        ),
        q(
            "II.2",
            "Las cámaras PTZ de las salas se alimentan por PoE desde el conmutador de planta. Si cada cámara necesita 22 W en el propio equipo, ¿qué estándar PoE debe soportar, como mínimo, el conmutador?",
            [
                "IEEE 802.3at (PoE+), hasta 30 W por puerto en el conmutador y 25,5 W en el equipo.",
                "IEEE 802.3af (PoE), hasta 15,4 W por puerto en el conmutador.",
                "IEEE 802.3u (Fast Ethernet).",
                "IEEE 802.11ac.",
            ],
            "A",
            "**IEEE 802.3af** entrega hasta **15,4 W** por puerto (unos 12,95 W útiles en el equipo), "
            "insuficiente para 22 W. **IEEE 802.3at (PoE+)** entrega hasta **30 W** por puerto y "
            "garantiza **25,5 W** en el equipo, así que basta. Para consumos mayores está **802.3bt** "
            "(60 y 90 W). Conviene revisar también el **presupuesto total de potencia** del conmutador.",
            [
                None,
                "Con 802.3af el equipo dispone de unos 12,95 W, menos de los 22 W necesarios.",
                "802.3u es la norma de Fast Ethernet (100 Mbit/s); no define alimentación.",
                "802.11ac es una norma de redes inalámbricas Wi-Fi.",
            ],
            refs=["IEEE 802.3af, 802.3at y 802.3bt"],
            tags=["supuesto", "bloque-ii", "poe", "camaras"],
        ),
        q(
            "IV.9",
            "El túnel IPsec entre el router del CPD y la pasarela VPN de la VPC usa IKEv2. ¿Qué puertos deben permitirse en los cortafuegos intermedios para establecerlo si hay NAT en el camino?",
            [
                "UDP 500 para IKE y UDP 4500 para el NAT traversal (NAT-T), que encapsula ESP en UDP.",
                "TCP 22 y TCP 23.",
                "TCP 1723 y el protocolo GRE.",
                "UDP 1194 únicamente.",
            ],
            "A",
            "**IKE** negocia las asociaciones de seguridad por **UDP 500**. Si se detecta un NAT, el "
            "tráfico pasa a **UDP 4500** (**NAT-T**) y los paquetes **ESP** se encapsulan en UDP para "
            "atravesar el NAT. Sin NAT, ESP viaja como protocolo IP número 50.",
            [
                None,
                "Son SSH y Telnet, no IPsec.",
                "Son los de PPTP, un protocolo de VPN antiguo e inseguro.",
                "Es el puerto por defecto de OpenVPN.",
            ],
            refs=["RFC 7296 (IKEv2)", "RFC 3948 (UDP Encapsulation of IPsec ESP)"],
            tags=["supuesto", "bloque-iv", "ipsec", "vpn"],
        ),
        q(
            "IV.4",
            "Para proteger la base de datos, ¿qué regla de filtrado (grupo de seguridad) es la más adecuada para la subred de datos?",
            [
                "Permitir el puerto 5432 desde cualquier dirección (0.0.0.0/0).",
                "Permitir todo el tráfico desde la VPC 10.50.0.0/16.",
                "Permitir solo el puerto 5432/TCP desde la subred de aplicación 10.50.20.0/24 y denegar el resto.",
                "Permitir el puerto 443 desde Internet para administrar la base de datos.",
            ],
            "C",
            "Aplicando el principio de **mínimo privilegio** y la **segmentación**, la base de datos "
            "solo debe aceptar conexiones al puerto de **PostgreSQL (5432/TCP)** desde quien lo "
            "necesita, la **subred de aplicación**, y denegar todo lo demás (incluido Internet y las "
            "subredes pública y de medios).",
            [
                "Expondría la base de datos a todo Internet.",
                "Es demasiado amplia: el SFU o el balanceador no necesitan acceder a la base de datos.",
                None,
                "Abriría la administración a Internet y además 443 no es el puerto de PostgreSQL.",
            ],
            tags=["supuesto", "bloque-iv", "cortafuegos", "minimo-privilegio"],
        ),
        q(
            "IV.8",
            "El balanceador de la subred pública es de capa 7 y termina TLS en el puerto 443. Esto significa que:",
            [
                "Solo reparte paquetes por dirección IP y puerto, sin ver su contenido.",
                "Descifra las conexiones HTTPS con el certificado del servicio y puede encaminar cada petición según su contenido HTTP, como la ruta o las cabeceras.",
                "Cifra el tráfico con IPsec hacia los clientes.",
                "Sustituye al servidor DNS del dominio.",
            ],
            "B",
            "Un balanceador de **capa 7** (aplicación) entiende **HTTP**: al **terminar TLS** descifra la "
            "conexión (allí está el certificado del servicio) y puede **encaminar por ruta o "
            "cabeceras**, aplicar reglas o un cortafuegos de aplicación web (WAF). Uno de **capa 4** "
            "solo reparte conexiones por IP y puerto sin ver el contenido.",
            [
                "Describe un balanceador de capa 4.",
                None,
                "Con los clientes la conexión es HTTPS (TLS), no IPsec.",
                "El balanceador no resuelve nombres; el DNS sigue siendo necesario.",
            ],
            tags=["supuesto", "bloque-iv", "balanceador", "tls"],
        ),
        q(
            "I.8",
            "La empresa proveedora de la nube presta el servicio al OAFP mediante contrato. Según el artículo 2.3 del Real Decreto 311/2022, ¿se le aplica el ENS?",
            [
                "No, el ENS solo se aplica a las Administraciones públicas.",
                "Solo si la empresa tiene su sede en España.",
                "Solo si el contrato supera el umbral de regulación armonizada.",
                "Sí: se aplica a los sistemas de las entidades del sector privado que presten servicios o provean soluciones al sector público para el ejercicio de sus competencias, incluida la obligación de tener política de seguridad.",
            ],
            "D",
            "El **art. 2.3** extiende el ENS a los sistemas de información de las **entidades del sector "
            "privado** que, en virtud de una relación contractual, **presten servicios o provean "
            "soluciones** a las entidades del sector público para el ejercicio de sus competencias, "
            "incluida la obligación de contar con una **política de seguridad**. En la práctica, se "
            "exige al proveedor la conformidad con el ENS en la categoría que corresponda.",
            [
                "El art. 2.3 lo extiende expresamente a proveedores del sector privado.",
                "El precepto no distingue según la sede de la empresa.",
                "El precepto no depende del importe del contrato.",
                None,
            ],
            refs=[f"{ENS}, art. 2.3"],
            tags=["supuesto", "ens", "proveedores"],
        ),
        q(
            "I.8",
            "Con la valoración del enunciado (MEDIO en confidencialidad, integridad y disponibilidad; BAJO en autenticidad y trazabilidad), ¿qué categoría tiene AULA-RED en el ENS y qué exige para su conformidad?",
            [
                "Categoría MEDIA; necesita una auditoría para la certificación de su conformidad.",
                "Categoría BÁSICA; basta una autoevaluación.",
                "Categoría ALTA; necesita la autorización del CCN.",
                "Categoría MEDIA; basta una autoevaluación.",
            ],
            "A",
            "La categoría la marca el **nivel más alto** de las dimensiones: hay dimensiones en **MEDIO** "
            "y ninguna en ALTO, así que es **MEDIA** (anexo I). Según el **art. 38.1**, los sistemas de "
            "categoría MEDIA o ALTA necesitan una **auditoría de certificación**; solo los de "
            "categoría BÁSICA pueden conformarse con una autoevaluación.",
            [
                None,
                "No es BÁSICA, porque varias dimensiones alcanzan el nivel MEDIO.",
                "No es ALTA, porque ninguna dimensión alcanza el nivel ALTO; y el CCN no autoriza sistemas uno a uno.",
                "La autoevaluación solo basta en la categoría BÁSICA.",
            ],
            refs=[f"{ENS}, art. 38 y anexo I"],
            tags=["supuesto", "ens", "categorias", "conformidad"],
        ),
        q(
            "IV.2",
            "Las grabaciones se consultan mucho la primera semana y casi nunca después, pero deben conservarse dos años. ¿Qué medida del almacenamiento de objetos optimiza el coste?",
            [
                "Guardarlas en la base de datos PostgreSQL como campos binarios.",
                "Copiarlas a los discos locales de las instancias del SFU.",
                "Una política de ciclo de vida que las pase a un nivel de acceso esporádico o de archivo pasado un tiempo y las borre al cumplir los dos años.",
                "Desactivar el cifrado para ocupar menos.",
            ],
            "C",
            "El almacenamiento de objetos ofrece **niveles** (frecuente, esporádico, archivo) con "
            "precios de almacenamiento y de acceso distintos. Una **política de ciclo de vida** mueve "
            "los objetos automáticamente según su antigüedad y los **elimina** al acabar el plazo de "
            "conservación, cumpliendo también la limitación del plazo de conservación del RGPD.",
            [
                "Guardar vídeo en la base de datos encarece y complica las copias; para eso está el almacenamiento de objetos.",
                "Las instancias del SFU son efímeras (autoescalado): sus discos locales no son duraderos.",
                None,
                "El cifrado apenas cambia el tamaño y su eliminación reduciría la seguridad.",
            ],
            tags=["supuesto", "bloque-iv", "almacenamiento-de-objetos", "ciclo-de-vida"],
        ),
    ],
    "reserve": [
        q(
            "IV.4",
            "En la red local del CPD, para dar prioridad al tráfico de voz de las salas de videoconferencia, se marca con el valor DSCP:",
            ["0 (Best Effort).", "46 (Expedited Forwarding, EF).", "8 (CS1, tráfico de menor prioridad).", "10 (AF11)."],
            "B",
            "El campo **DSCP** de la cabecera IP clasifica el tráfico en **DiffServ**. El valor **46 "
            "(EF, Expedited Forwarding)** se usa para el tráfico sensible al retardo, como la **voz**; "
            "el vídeo interactivo suele marcarse con clases AF4x. **0** es el servicio sin "
            "prioridad (*best effort*).",
            [
                "0 es el tráfico sin ninguna prioridad.",
                None,
                "CS1 se usa para tráfico de menor prioridad (scavenger).",
                "AF11 es una clase de reenvío asegurado de baja prioridad, no la habitual para voz.",
            ],
            refs=["RFC 3246 (Expedited Forwarding)"],
            tags=["supuesto", "bloque-iv", "qos", "dscp"],
        ),
        q(
            "IV.7",
            "Los servidores TURN escuchan en el puerto estándar 3478 y también en el 443. ¿Por qué se ofrece el 443?",
            [
                "Porque es el único puerto que admite UDP.",
                "Porque el 3478 está reservado para DNS.",
                "Porque así no hace falta certificado.",
                "Porque muchas redes corporativas solo dejan salir tráfico hacia el 443 (HTTPS), y TURN sobre TCP o TLS en ese puerto permite conectar a esos participantes.",
            ],
            "D",
            "El puerto estándar de **STUN/TURN** es el **3478** (UDP o TCP) y el de TURN sobre TLS, "
            "el **5349**. En redes con cortafuegos restrictivos que solo permiten salir al **443**, "
            "ofrecer TURN en ese puerto (sobre TCP/TLS) es la última opción para que el participante "
            "pueda unirse, a costa de algo más de latencia.",
            [
                "UDP puede usar cualquier puerto; además, el 443 se usa aquí sobre TCP/TLS.",
                "El DNS usa el puerto 53, no el 3478.",
                "Sobre TLS sí hace falta certificado.",
                None,
            ],
            refs=["RFC 8656 (TURN)"],
            tags=["supuesto", "bloque-iv", "turn", "puertos"],
        ),
        q(
            "IV.2",
            "En el plan de continuidad, se fija que, ante un desastre, el servicio debe recuperarse en 4 horas y que como mucho pueden perderse los datos de los últimos 15 minutos. Estos dos valores son, respectivamente:",
            ["El RTO y el RPO.", "El RPO y el RTO.", "El MTBF y el MTTR.", "El SLA y el SLO."],
            "A",
            "El **RTO** (*Recovery Time Objective*) es el **tiempo máximo** para restablecer el servicio "
            "tras una interrupción; el **RPO** (*Recovery Point Objective*) es la **cantidad máxima de "
            "datos**, medida en tiempo, que se acepta perder. Determinan la frecuencia de las copias o "
            "réplicas y la arquitectura de recuperación.",
            [
                None,
                "Están invertidos: 4 horas es el tiempo de recuperación (RTO) y 15 minutos, la pérdida de datos admisible (RPO).",
                "El MTBF es el tiempo medio entre fallos y el MTTR, el tiempo medio de reparación.",
                "El SLA es un acuerdo de nivel de servicio y el SLO, uno de sus objetivos.",
            ],
            tags=["supuesto", "bloque-iv", "rto", "rpo"],
        ),
        q(
            "IV.3",
            "Si la aplicación web se desplegara en un clúster Kubernetes, ¿qué objeto ajusta automáticamente el número de réplicas de los Pods según métricas como el uso de CPU?",
            ["El DaemonSet.", "El ConfigMap.", "El HorizontalPodAutoscaler (HPA).", "El Ingress."],
            "C",
            "El **HorizontalPodAutoscaler** aumenta o reduce el número de **réplicas** de un Deployment "
            "o StatefulSet según métricas (CPU, memoria o personalizadas). Es el equivalente, dentro de "
            "Kubernetes, al grupo de autoescalado de máquinas virtuales.",
            [
                "Un DaemonSet ejecuta una copia de un Pod en cada nodo, sin escalar según la carga.",
                "Un ConfigMap guarda configuración no confidencial.",
                None,
                "Un Ingress expone y encamina el tráfico HTTP hacia los Services.",
            ],
            tags=["supuesto", "bloque-iv", "kubernetes", "autoescalado"],
        ),
        q(
            "IV.8",
            "Para que los equipos SIP localicen el servidor de señalización de un dominio mediante DNS, se usan registros de tipo:",
            ["MX.", "SRV, como _sip._tcp.dominio.", "PTR.", "TXT con la clave DKIM."],
            "B",
            "Los registros **SRV** indican el **servidor y el puerto** de un servicio con la forma "
            "**_servicio._protocolo.dominio** (por ejemplo, `_sip._tcp` o `_sips._tcp`), con prioridad "
            "y peso. SIP los usa para localizar los servidores de un dominio (RFC 3263).",
            [
                "MX indica los servidores de correo del dominio.",
                None,
                "PTR sirve para la resolución inversa (de IP a nombre).",
                "Los registros TXT con DKIM sirven para firmar el correo.",
            ],
            refs=["RFC 2782 (SRV)", "RFC 3263 (SIP: Locating SIP Servers)"],
            tags=["supuesto", "bloque-iv", "dns", "srv", "sip"],
        ),
    ],
}
