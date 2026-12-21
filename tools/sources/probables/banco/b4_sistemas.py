# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Bloque IV · Sistemas y comunicaciones (35 preguntas)."""

from banco.comun import q

QUESTIONS = [
    # --- IV.1 Administración del sistema operativo ----------------------------------------------
    q(
        "IV.1",
        "En un servidor Linux con systemd, ¿qué orden hace que el servicio nginx arranque automáticamente en cada inicio del sistema, sin arrancarlo en ese momento?",
        [
            "systemctl start nginx",
            "systemctl enable nginx",
            "systemctl restart nginx",
            "systemctl mask nginx",
        ],
        "B",
        "**systemctl enable** crea los enlaces de la unidad en el *target* correspondiente para "
        "que el servicio **arranque al iniciar** el sistema, pero no lo inicia ahora; **systemctl "
        "start** lo arranca **ahora** sin dejarlo habilitado. Para las dos cosas a la vez: "
        "`systemctl enable --now nginx`. **mask** enlaza la unidad a /dev/null para que **no "
        "pueda arrancarse** de ninguna forma.",
        [
            "start arranca el servicio en ese momento, pero no lo habilita para el arranque.",
            "Correcta: enable lo habilita para los siguientes arranques.",
            "restart para y vuelve a arrancar el servicio; no cambia si arranca al iniciar.",
            "mask impide que el servicio se pueda arrancar, ni manualmente ni como dependencia.",
        ],
        refs=["systemctl(1), documentación de systemd"],
        tags=["linux", "systemd", "servicios"],
        freq="alta",
    ),
    q(
        "IV.1",
        "En Linux, el directorio /tmp suele tener los permisos drwxrwxrwt. ¿Qué indica la «t» final?",
        [
            "El bit pegajoso (sticky bit): cualquiera puede crear ficheros, pero solo su propietario, el del directorio o root pueden borrarlos o renombrarlos.",
            "Que el directorio es temporal y se vacía automáticamente al reiniciar.",
            "El bit setuid: los programas del directorio se ejecutan con los permisos de su propietario.",
            "Que el directorio está oculto para los usuarios sin privilegios.",
        ],
        "A",
        "Hay tres **bits especiales**: **setuid** (4000, «s» en el propietario: el ejecutable se "
        "ejecuta con el UID de su dueño, como `passwd`), **setgid** (2000, «s» en el grupo) y "
        "**sticky** (1000, «t» en otros). En un directorio, el **sticky bit** impide que un "
        "usuario borre o renombre ficheros **ajenos** aunque tenga permiso de escritura en el "
        "directorio. Se pone con `chmod +t` o `chmod 1777`.",
        [
            "Correcta: es el sticky bit, que protege los ficheros ajenos en un directorio compartido.",
            "Que /tmp se vacíe al reiniciar depende de la configuración (p. ej., tmpfs), no de la «t».",
            "El setuid se muestra como «s» en los permisos del propietario, no como «t» al final.",
            "Los ficheros ocultos en Linux son los que empiezan por punto; no hay un permiso de ocultación.",
        ],
        refs=["chmod(1): bits especiales setuid, setgid y sticky"],
        tags=["linux", "permisos", "sticky-bit"],
        freq="alta",
    ),
    q(
        "IV.1",
        "En Windows, ¿qué herramienta comprueba la integridad de los ficheros protegidos del sistema operativo y sustituye los dañados por una copia correcta?",
        ["chkdsk /f", "gpupdate /force", "sfc /scannow", "ipconfig /flushdns"],
        "C",
        "El **Comprobador de archivos de sistema** (**sfc /scannow**, como administrador) analiza "
        "los ficheros protegidos de Windows y **repara** los dañados con la copia del almacén de "
        "componentes; si ese almacén también está dañado, antes se repara con **DISM /Online "
        "/Cleanup-Image /RestoreHealth**. **chkdsk** revisa el **sistema de ficheros** y el disco.",
        [
            "chkdsk /f revisa y corrige errores del sistema de ficheros del volumen, no los ficheros del sistema operativo.",
            "gpupdate /force vuelve a aplicar las directivas de grupo.",
            "Correcta: sfc /scannow repara los ficheros protegidos del sistema.",
            "ipconfig /flushdns vacía la caché de resolución DNS del equipo.",
        ],
        refs=["Microsoft Learn: System File Checker (sfc)"],
        tags=["windows", "mantenimiento", "reparacion"],
        freq="alta",
    ),
    # --- IV.2 Almacenamiento, virtualización y copias -------------------------------------------
    q(
        "IV.2",
        "Un RAID 5 con cinco discos de 4 TB ofrece una capacidad útil aproximada de:",
        [
            "20 TB, sin tolerancia a fallos.",
            "12 TB, y tolera el fallo simultáneo de dos discos.",
            "8 TB, porque la mitad de los discos se dedica a espejo.",
            "16 TB, y tolera el fallo de un disco.",
        ],
        "D",
        "**RAID 5** reparte datos y **paridad distribuida** entre todos los discos y dedica a la "
        "paridad el equivalente a **un disco**: capacidad útil = (n − 1) × tamaño = 4 × 4 TB = "
        "**16 TB**, y soporta el **fallo de un disco** (mínimo, tres discos). **RAID 0** suma toda "
        "la capacidad sin redundancia, **RAID 6** usa doble paridad (n − 2, tolera dos fallos) y "
        "**RAID 1/10** dedican la mitad a espejo.",
        [
            "20 TB sin redundancia es un RAID 0 con los cinco discos.",
            "12 TB tolerando dos fallos correspondería a un RAID 6 con cinco discos.",
            "Dedicar la mitad a espejo es propio de RAID 1 o RAID 10.",
            "Correcta: (5 − 1) × 4 TB = 16 TB y tolera un fallo.",
        ],
        refs=["Patterson, Gibson y Katz (1988): niveles RAID"],
        tags=["raid", "almacenamiento", "calculo"],
        freq="media",
    ),
    q(
        "IV.2",
        "Frente a un NAS, una red de área de almacenamiento (SAN):",
        [
            "Ofrece a los servidores almacenamiento a nivel de bloque, con protocolos como Fibre Channel o iSCSI, que el servidor ve como discos propios.",
            "Comparte ficheros por la red local con protocolos como NFS o SMB.",
            "Es un disco conectado directamente a un servidor por USB o SAS.",
            "Solo sirve para hacer copias de seguridad en cinta.",
        ],
        "A",
        "Un **NAS** comparte **ficheros** por la LAN (**NFS**, **SMB/CIFS**): el propio NAS "
        "gestiona el sistema de ficheros. Una **SAN** es una **red dedicada** que ofrece "
        "**bloques** (LUN) a los servidores mediante **Fibre Channel**, **iSCSI** o FCoE; el "
        "servidor los formatea con su sistema de ficheros como si fueran discos locales. El **DAS** "
        "es el almacenamiento conectado directamente al servidor.",
        [
            "Correcta: la SAN da acceso a bloques por una red dedicada.",
            "Es el funcionamiento de un NAS (acceso a ficheros).",
            "Es almacenamiento de conexión directa (DAS).",
            "Una SAN sirve para cualquier almacenamiento de servidores, no solo para copias.",
        ],
        refs=["SNIA Dictionary: SAN, NAS y DAS"],
        tags=["san", "nas", "almacenamiento"],
        freq="alta",
    ),
    q(
        "IV.2",
        "Un hipervisor de tipo 1 (bare metal), como VMware ESXi o Microsoft Hyper-V:",
        [
            "Se instala como una aplicación más sobre un sistema operativo anfitrión, como VirtualBox.",
            "Se ejecuta directamente sobre el hardware y gestiona las máquinas virtuales sin un sistema operativo anfitrión de propósito general por debajo.",
            "Es un motor de contenedores que comparte el núcleo del sistema anfitrión.",
            "Emula por software una arquitectura de CPU distinta, como un emulador de consolas.",
        ],
        "B",
        "El hipervisor de **tipo 1** (nativo o *bare metal*) corre **directamente sobre el "
        "hardware** y reparte CPU, memoria y E/S entre las máquinas virtuales, con mejor "
        "rendimiento y aislamiento: es el de los CPD (**ESXi**, **Hyper-V**, **KVM**, Xen). El de "
        "**tipo 2** (alojado) es una aplicación sobre un sistema operativo anfitrión "
        "(**VirtualBox**, VMware Workstation). Los **contenedores** no virtualizan hardware: "
        "comparten el núcleo del anfitrión.",
        [
            "Es un hipervisor de tipo 2 (alojado).",
            "Correcta: el tipo 1 se ejecuta directamente sobre el hardware.",
            "Los contenedores (Docker, Podman) comparten el núcleo; no son hipervisores.",
            "La emulación de otra arquitectura (p. ej., QEMU sin aceleración) es otra técnica, más lenta.",
        ],
        refs=["Popek y Goldberg (1974); clasificación de hipervisores"],
        tags=["virtualizacion", "hipervisor"],
        freq="alta",
    ),
    q(
        "IV.2",
        "Una instantánea (snapshot) de un volumen o de una máquina virtual:",
        [
            "Es siempre una copia completa e independiente guardada en otro centro de datos.",
            "Solo puede hacerse en volúmenes configurados en RAID 1.",
            "Captura el estado de los datos en un instante, normalmente con copia en escritura (copy-on-write), y se crea en segundos, pero por sí sola no sustituye a una copia de seguridad porque suele depender del mismo almacenamiento.",
            "Hace innecesarias las copias de seguridad, porque nunca puede perderse.",
        ],
        "C",
        "Una **instantánea** congela el estado de un volumen, un sistema de ficheros o una MV en "
        "un momento dado. Con **copia en escritura** (o redirección en escritura) solo guarda los "
        "**bloques que cambian después**, así que se crea casi al instante y ocupa poco. Es útil "
        "para volver atrás antes de una actualización o para obtener una imagen coherente que "
        "luego se copia, pero **no es una copia de seguridad**: si falla o se cifra el "
        "almacenamiento original (ransomware), se pierden también las instantáneas. De ahí la "
        "regla **3-2-1**, con copias en otro soporte y fuera del sitio.",
        [
            "Una instantánea no es una copia completa en otro sitio: suele residir en el mismo almacenamiento.",
            "Las instantáneas no dependen del nivel de RAID; las ofrecen los sistemas de ficheros, las cabinas y los hipervisores.",
            "Correcta: estado en un instante, rápido de crear, pero no sustituye a la copia de seguridad.",
            "Si falla el almacenamiento que las contiene, las instantáneas se pierden con él.",
        ],
        refs=["SNIA Dictionary: snapshot y copy-on-write"],
        tags=["backup", "snapshot", "almacenamiento"],
        freq="alta",
    ),
    # --- IV.3 Correo, contenedores y nube --------------------------------------------------------
    q(
        "IV.3",
        "Los puertos TCP estándar de IMAP con TLS implícito (IMAPS) y de POP3 con TLS implícito (POP3S) son, respectivamente:",
        ["143 y 110.", "465 y 587.", "25 y 993.", "993 y 995."],
        "D",
        "**IMAP** usa el **143** (y STARTTLS) e **IMAPS** el **993**; **POP3** usa el **110** y "
        "**POP3S** el **995**. Para enviar: **SMTP** entre servidores en el **25**, envío desde el "
        "cliente (*submission*) en el **587** con STARTTLS y en el **465** con TLS implícito. La "
        "RFC 8314 recomienda el TLS implícito para el acceso de los clientes al correo.",
        [
            "143 y 110 son IMAP y POP3 sin TLS implícito (pueden usar STARTTLS).",
            "465 y 587 son puertos de envío (submission) de SMTP.",
            "25 es SMTP entre servidores; 993 sí es IMAPS.",
            "Correcta: IMAPS 993 y POP3S 995.",
        ],
        refs=["RFC 8314 (TLS para el acceso al correo)", "Registro de puertos de la IANA"],
        tags=["correo", "puertos", "imap", "pop3"],
        freq="alta",
    ),
    q(
        "IV.3",
        "Para dificultar la suplantación de su dominio en el correo, un organismo publica en el DNS un registro de texto que indica qué servidores están autorizados a enviar correo en nombre de ese dominio. Este mecanismo es:",
        ["SPF.", "DKIM.", "DMARC.", "S/MIME."],
        "A",
        "**SPF** (*Sender Policy Framework*, RFC 7208) publica en un registro **TXT** del DNS la "
        "lista de **servidores autorizados** a enviar correo del dominio. **DKIM** (RFC 6376) "
        "**firma** los mensajes con una clave cuya parte pública está en el DNS. **DMARC** (RFC "
        "7489) publica la **política** que deben aplicar los receptores si fallan SPF o DKIM "
        "(none, quarantine, reject) y pide **informes**. **S/MIME** firma o cifra el mensaje con "
        "certificados del usuario.",
        [
            "Correcta: SPF enumera en el DNS los servidores autorizados a enviar.",
            "DKIM firma cada mensaje; no enumera servidores autorizados.",
            "DMARC define la política ante fallos de SPF o DKIM y la recepción de informes.",
            "S/MIME es firma y cifrado de extremo a extremo con certificados, no un registro DNS.",
        ],
        refs=["RFC 7208 (SPF)", "RFC 6376 (DKIM)", "RFC 7489 (DMARC)"],
        tags=["correo", "spf", "seguridad"],
        freq="alta",
    ),
    q(
        "IV.3",
        "En Docker, la diferencia entre una imagen y un contenedor es que:",
        [
            "La imagen es una máquina virtual completa con su propio núcleo y el contenedor es su fichero de configuración.",
            "La imagen es una plantilla de solo lectura formada por capas y el contenedor es una instancia en ejecución de esa imagen, con una capa de escritura propia.",
            "Son sinónimos: los dos términos designan lo mismo.",
            "La imagen solo puede estar en Docker Hub y el contenedor, en el equipo local.",
        ],
        "B",
        "Una **imagen** (construida con un **Dockerfile**: FROM, RUN, COPY…) es una **plantilla "
        "inmutable** hecha de **capas** de solo lectura. Un **contenedor** es una **instancia** de "
        "la imagen (`docker run`) con una **capa de escritura** propia, que se pierde al borrarlo "
        "si no se usan **volúmenes**. De una imagen pueden arrancarse muchos contenedores, que "
        "comparten el **núcleo** del anfitrión.",
        [
            "Ni la imagen ni el contenedor llevan núcleo propio: comparten el del anfitrión.",
            "Correcta: plantilla de capas frente a instancia en ejecución.",
            "No son sinónimos: de una imagen salen muchos contenedores.",
            "Las imágenes pueden estar en cualquier registro (público o privado) y en local.",
        ],
        refs=["Docker Docs: images and containers"],
        tags=["docker", "contenedores"],
        freq="alta",
    ),
    q(
        "IV.3",
        "Según la definición del NIST (SP 800-145), una nube privada:",
        [
            "Debe estar obligatoriamente en las instalaciones de la organización y gestionarla su propio personal.",
            "Es la que comparten varias organizaciones con intereses o requisitos comunes.",
            "Es una infraestructura aprovisionada para uso exclusivo de una sola organización, que puede ser propiedad de ella, de un tercero o de ambos, y estar dentro o fuera de sus instalaciones.",
            "Es la que se ofrece abierta al público en general.",
        ],
        "C",
        "El **NIST SP 800-145** define cuatro **modelos de despliegue**: **privada** (uso "
        "**exclusivo de una organización**, que la puede gestionar ella misma o un tercero, **on "
        "premises** u **off premises**), **comunitaria** (para una comunidad de organizaciones con "
        "intereses comunes), **pública** (para el público en general) e **híbrida** (combinación "
        "de dos o más infraestructuras distintas unidas por tecnología que permite la portabilidad "
        "de datos y aplicaciones).",
        [
            "La nube privada puede estar fuera de las instalaciones y gestionarla un tercero.",
            "Es la nube comunitaria.",
            "Correcta: uso exclusivo de una organización, con cualquier propietario o ubicación.",
            "Es la nube pública.",
        ],
        refs=["NIST SP 800-145: The NIST Definition of Cloud Computing"],
        tags=["cloud", "nube-privada", "nist"],
        freq="media",
        novedad=True,
    ),
    q(
        "IV.3",
        "Un organismo contrata servicios de cómputo a dos proveedores distintos de nube pública para no depender de uno solo, sin combinarlos con infraestructura propia. Esta estrategia se denomina:",
        [
            "Multinube (multicloud).",
            "Nube híbrida.",
            "Nube comunitaria.",
            "Computación en el borde (edge computing).",
        ],
        "A",
        "La **multinube** usa servicios de **varios proveedores de nube** (normalmente públicos) "
        "para evitar la **dependencia de un proveedor** (*vendor lock-in*), aprovechar lo mejor de "
        "cada uno o mejorar la resiliencia. La **nube híbrida** (NIST) combina infraestructuras de "
        "**distinto modelo**, típicamente una **privada** (o el CPD propio) con una **pública**, "
        "integradas. Una estrategia puede ser a la vez híbrida y multinube.",
        [
            "Correcta: varios proveedores de nube pública.",
            "La híbrida combina modelos distintos (privada y pública), y aquí no hay infraestructura propia.",
            "La comunitaria es una infraestructura compartida por varias organizaciones afines.",
            "El edge computing procesa los datos cerca de donde se generan, no es contratar a varios proveedores.",
        ],
        refs=["NIST SP 800-145 (modelos de despliegue)"],
        tags=["cloud", "multicloud"],
        freq="media",
        novedad=True,
    ),
    # --- IV.4 Administración de redes locales ----------------------------------------------------
    q(
        "IV.4",
        "El estándar que define el etiquetado de tramas Ethernet para transportar varias VLAN por un mismo enlace troncal, con una etiqueta de 4 bytes que incluye un identificador de VLAN de 12 bits, es:",
        ["IEEE 802.1X.", "IEEE 802.1Q.", "IEEE 802.3ad.", "IEEE 802.11."],
        "B",
        "**IEEE 802.1Q** inserta en la trama una **etiqueta de 4 bytes** (TPID 0x8100 y TCI con "
        "prioridad **802.1p** de 3 bits y **VID de 12 bits**), lo que permite **4094 VLAN** "
        "utilizables. Los puertos **troncales** transportan tramas etiquetadas de varias VLAN y los "
        "de **acceso**, de una sola sin etiquetar. Para comunicar VLAN distintas hace falta un "
        "**router** o un conmutador de capa 3.",
        [
            "802.1X es el control de acceso a la red basado en puertos (autenticación con RADIUS).",
            "Correcta: 802.1Q define las VLAN etiquetadas.",
            "802.3ad (hoy 802.1AX) es la agregación de enlaces con LACP.",
            "802.11 es la familia de redes inalámbricas Wi-Fi.",
        ],
        refs=["IEEE 802.1Q: Bridges and Bridged Networks"],
        tags=["vlan", "802-1q", "redes-locales"],
        freq="alta",
    ),
    q(
        "IV.4",
        "Frente a SNMPv1 y SNMPv2c, que se autentican con una cadena de comunidad que viaja en claro, SNMPv3 aporta:",
        [
            "El uso de TCP en lugar de UDP como transporte obligatorio.",
            "Las notificaciones (traps), que no existían en las versiones anteriores.",
            "Un puerto distinto, el 443, para cifrar con HTTPS.",
            "Seguridad basada en usuarios (USM), con autenticación e integridad de los mensajes y cifrado opcional, y control de acceso basado en vistas (VACM).",
        ],
        "D",
        "**SNMPv3** añade el **modelo de seguridad basado en usuarios (USM**, RFC 3414), con "
        "niveles noAuthNoPriv, **authNoPriv** (autenticación e integridad con HMAC) y "
        "**authPriv** (además, **cifrado**), y el **control de acceso basado en vistas (VACM**, "
        "RFC 3415). Sigue usando **UDP** (161 para consultas y 162 para traps). Las **traps** ya "
        "existían en SNMPv1.",
        [
            "SNMP sigue usando UDP (puertos 161 y 162).",
            "Las traps existen desde SNMPv1; v2c añadió además los informs.",
            "SNMPv3 no usa HTTPS ni el puerto 443.",
            "Correcta: USM (autenticación y cifrado) y VACM.",
        ],
        refs=["RFC 3411-3418 (SNMPv3)", "RFC 3414 (USM)", "RFC 3415 (VACM)"],
        tags=["snmp", "gestion-de-red", "seguridad"],
        freq="alta",
    ),
    q(
        "IV.4",
        "¿En qué orden se intercambian los mensajes con los que un cliente obtiene una dirección IP de un servidor DHCP?",
        [
            "REQUEST, OFFER, DISCOVER, ACK.",
            "DISCOVER, REQUEST, OFFER, ACK.",
            "DISCOVER, OFFER, REQUEST, ACK.",
            "OFFER, DISCOVER, ACK, REQUEST.",
        ],
        "C",
        "El proceso **DORA** (RFC 2131): el cliente difunde un **DHCPDISCOVER**; los servidores "
        "responden con un **DHCPOFFER**; el cliente elige una oferta y la pide con un "
        "**DHCPREQUEST** (también por difusión, para que los demás servidores sepan que no han "
        "sido elegidos); y el servidor confirma con un **DHCPACK** (o lo rechaza con DHCPNAK). Usa "
        "**UDP**, puerto **67** el servidor y **68** el cliente.",
        [
            "El cliente no puede pedir (REQUEST) una oferta que aún no ha recibido.",
            "La oferta (OFFER) llega antes de la petición (REQUEST).",
            "Correcta: DISCOVER, OFFER, REQUEST y ACK (DORA).",
            "El primer mensaje lo envía siempre el cliente (DISCOVER).",
        ],
        refs=["RFC 2131 (DHCP)"],
        tags=["dhcp", "gestion-de-red"],
        freq="alta",
    ),
    q(
        "IV.4",
        "Los puertos estándar de LDAP y de LDAP sobre TLS implícito (LDAPS) son, respectivamente:",
        ["389 y 636.", "53 y 853.", "88 y 464.", "3268 y 3269."],
        "A",
        "**LDAP** escucha en el **389** (TCP, y se puede proteger con **StartTLS**) y **LDAPS** en "
        "el **636** con TLS implícito. En **Active Directory**, el **catálogo global** usa el "
        "**3268** (y 3269 con TLS) y **Kerberos** el **88** (464 para el cambio de contraseña). "
        "**DNS** usa el **53** y DNS sobre TLS el **853**.",
        [
            "Correcta: LDAP 389 y LDAPS 636.",
            "53 y 853 son DNS y DNS sobre TLS (DoT).",
            "88 y 464 son Kerberos y su cambio de contraseña (kpasswd).",
            "3268 y 3269 son el catálogo global de Active Directory, sin y con TLS.",
        ],
        refs=["RFC 4511 (LDAP)", "Registro de puertos de la IANA"],
        tags=["ldap", "puertos", "directorio"],
        freq="alta",
    ),
    # --- IV.5 Seguridad y criptografía ------------------------------------------------------------
    q(
        "IV.5",
        "El algoritmo AES, estándar de cifrado del NIST (FIPS 197):",
        [
            "Es asimétrico y se usa sobre todo para la firma digital.",
            "Es simétrico, cifra bloques de 128 bits y admite claves de 128, 192 o 256 bits.",
            "Es una función resumen que produce 256 bits.",
            "Es un cifrador de flujo con clave de 56 bits.",
        ],
        "B",
        "**AES** (*Advanced Encryption Standard*, algoritmo **Rijndael**, FIPS 197, 2001) es un "
        "cifrador **simétrico de bloque** de **128 bits** con claves de **128, 192 o 256 bits** "
        "(10, 12 o 14 rondas). Sustituyó a **DES** (bloque de 64 bits y clave efectiva de 56) y a "
        "3DES. Se combina con modos de operación como **GCM** (cifrado autenticado), el habitual "
        "en TLS.",
        [
            "Los algoritmos asimétricos típicos de firma son RSA, ECDSA o EdDSA.",
            "Correcta: simétrico, bloque de 128 bits y claves de 128, 192 o 256.",
            "Las funciones resumen de 256 bits son, por ejemplo, SHA-256 o SHA3-256.",
            "La clave de 56 bits es la de DES, que además es de bloque, no de flujo.",
        ],
        refs=["NIST FIPS 197: Advanced Encryption Standard (AES)"],
        tags=["criptografia", "aes", "cifrado-simetrico"],
        freq="alta",
    ),
    q(
        "IV.5",
        "Para firmar digitalmente un documento con criptografía asimétrica, el firmante:",
        [
            "Cifra el documento con la clave pública del destinatario.",
            "Cifra el resumen del documento con su propia clave pública.",
            "Envía su clave privada junto con el documento para que se pueda verificar.",
            "Calcula un resumen (hash) del documento y lo cifra con su propia clave privada; el receptor lo comprueba con la clave pública del firmante.",
        ],
        "D",
        "La **firma digital** garantiza **autenticidad**, **integridad** y **no repudio**: se "
        "calcula el **hash** del documento y se transforma con la **clave privada del firmante**; "
        "el receptor calcula el hash y verifica la firma con la **clave pública** del firmante, "
        "normalmente contenida en un **certificado**. Para la **confidencialidad**, en cambio, se "
        "cifra con la **clave pública del destinatario** (en la práctica, una clave simétrica de "
        "sesión).",
        [
            "Cifrar con la clave pública del destinatario da confidencialidad, no firma.",
            "Con la clave pública cualquiera podría generar la «firma»: debe usarse la privada.",
            "La clave privada nunca se comparte; si se revela, se pierde la seguridad.",
            "Correcta: hash cifrado con la clave privada y verificado con la pública.",
        ],
        refs=["Criptografía asimétrica: firma digital (p. ej., RSA, ECDSA)"],
        tags=["criptografia", "firma-digital"],
        freq="alta",
    ),
    q(
        "IV.5",
        "Un correo fraudulento dirigido específicamente a la jefa de un servicio, con su nombre, su cargo y referencias a un expediente real, para que abra un adjunto malicioso, es un ejemplo de:",
        [
            "Correo basura (spam) masivo.",
            "Ataque de fuerza bruta.",
            "Phishing dirigido (spear phishing).",
            "Denegación de servicio distribuida.",
        ],
        "C",
        "El **spear phishing** es un **phishing personalizado**: el atacante investiga a la víctima "
        "(redes sociales, web del organismo) y prepara un mensaje creíble para que abra un adjunto "
        "o entregue credenciales. Si va dirigido a **altos cargos** se llama ***whaling***. Es la "
        "vía de entrada más habitual de muchas campañas de **ransomware** y **APT**; se combate "
        "con **concienciación**, filtrado de correo y **autenticación multifactor**.",
        [
            "El spam es masivo e indiscriminado, no personalizado.",
            "La fuerza bruta prueba contraseñas de forma sistemática.",
            "Correcta: phishing personalizado contra una víctima concreta.",
            "Un DDoS satura un servicio con tráfico de muchos orígenes.",
        ],
        refs=["CCN-CERT: guías de buenas prácticas sobre ingeniería social"],
        tags=["amenazas", "phishing", "ingenieria-social"],
        freq="alta",
    ),
    q(
        "IV.5",
        "Según la clasificación por niveles (Tier) de Uptime Institute para centros de proceso de datos, el Tier III se caracteriza por:",
        [
            "Ser mantenible de forma concurrente: cualquier componente puede retirarse para mantenimiento sin parar la carga, gracias a componentes y rutas de distribución redundantes.",
            "No tener redundancia de componentes ni de rutas.",
            "Ser tolerante a fallos: soporta cualquier fallo aislado sin afectar a la carga.",
            "Tener componentes de capacidad redundantes, pero una única ruta de distribución sin mantenimiento concurrente.",
        ],
        "A",
        "Los niveles de **Uptime Institute**: **Tier I**, capacidad básica sin redundancia; **Tier "
        "II**, **componentes de capacidad redundantes** con una sola ruta de distribución; **Tier "
        "III**, **mantenible de forma concurrente** (rutas redundantes, de modo que cualquier "
        "componente o ruta puede retirarse sin parar la carga); y **Tier IV**, **tolerante a "
        "fallos**, que resiste un fallo aislado sin afectar a la carga.",
        [
            "Correcta: el Tier III es mantenible de forma concurrente.",
            "Es el Tier I (capacidad básica).",
            "Es el Tier IV (tolerante a fallos).",
            "Es el Tier II (componentes redundantes, una ruta).",
        ],
        refs=["Uptime Institute: Tier Standard: Topology"],
        tags=["cpd", "seguridad-fisica", "tier"],
        freq="media",
    ),
    # --- IV.6 Comunicaciones ------------------------------------------------------------------------
    q(
        "IV.6",
        "Frente a la fibra óptica multimodo, la fibra monomodo:",
        [
            "Tiene un núcleo más grueso (50 o 62,5 µm) y se usa en distancias cortas con fuentes LED o VCSEL.",
            "Tiene un núcleo muy fino (unos 9 µm) por el que se propaga un solo modo, con menor dispersión, lo que permite enlaces de muchos kilómetros con fuentes láser.",
            "Transmite señales eléctricas en lugar de luz.",
            "Solo admite velocidades inferiores a 100 Mbit/s.",
        ],
        "B",
        "En la fibra **monomodo** (OS1/OS2, núcleo de unos **9 µm**) la luz viaja en **un solo "
        "modo**: no hay dispersión modal, por lo que alcanza **decenas de kilómetros** con "
        "**láser** (1310 y 1550 nm); se usa en redes troncales y operadores. La **multimodo** "
        "(OM1-OM5, núcleo de **50 o 62,5 µm**) admite varios modos, es más barata y se usa en "
        "**distancias cortas** (CPD, edificios) con LED o **VCSEL** a 850 nm.",
        [
            "Describe la fibra multimodo.",
            "Correcta: núcleo fino, un solo modo, largas distancias con láser.",
            "Toda fibra óptica transmite luz; las señales eléctricas son propias del cobre.",
            "La monomodo admite velocidades de 100 Gbit/s y superiores.",
        ],
        refs=["UIT-T G.652 (fibra monomodo)", "ISO/IEC 11801 (OM y OS)"],
        tags=["fibra-optica", "medios-de-transmision"],
        freq="media",
    ),
    q(
        "IV.6",
        "La denominación comercial Wi-Fi 6 de la Wi-Fi Alliance corresponde al estándar:",
        ["IEEE 802.11n.", "IEEE 802.11ac.", "IEEE 802.11be.", "IEEE 802.11ax."],
        "D",
        "La **Wi-Fi Alliance** numeró las generaciones: **Wi-Fi 4** = 802.11**n**, **Wi-Fi 5** = "
        "802.11**ac**, **Wi-Fi 6** = 802.11**ax** (OFDMA, MU-MIMO en subida y bajada, 1024-QAM; "
        "**Wi-Fi 6E** lo extiende a la banda de **6 GHz**) y **Wi-Fi 7** = 802.11**be**.",
        [
            "802.11n es Wi-Fi 4.",
            "802.11ac es Wi-Fi 5.",
            "802.11be es Wi-Fi 7.",
            "Correcta: Wi-Fi 6 es 802.11ax.",
        ],
        refs=["Wi-Fi Alliance: generaciones Wi-Fi", "IEEE 802.11ax-2021"],
        tags=["wifi", "802-11"],
        freq="alta",
    ),
    q(
        "IV.6",
        "De los escenarios de uso de 5G (IMT-2020), el orientado a comunicaciones ultrafiables y de muy baja latencia, como el control industrial o la conducción asistida, es:",
        [
            "eMBB (banda ancha móvil mejorada).",
            "mMTC (comunicaciones masivas de tipo máquina).",
            "URLLC.",
            "LTE-M.",
        ],
        "C",
        "La **Recomendación UIT-R M.2083** (IMT-2020) define tres escenarios para 5G: **eMBB** "
        "(*enhanced Mobile Broadband*, alta velocidad), **mMTC** (*massive Machine Type "
        "Communications*, muchísimos dispositivos IoT de bajo consumo) y **URLLC** (*Ultra-"
        "Reliable Low-Latency Communications*, latencias de pocos milisegundos y altísima "
        "fiabilidad). **LTE-M** es una tecnología de IoT de 4G.",
        [
            "eMBB busca velocidades muy altas para usuarios móviles.",
            "mMTC busca conectar un número masivo de dispositivos de bajo consumo.",
            "Correcta: URLLC es el escenario de baja latencia y alta fiabilidad.",
            "LTE-M es una tecnología de IoT celular de 4G, no un escenario de uso de 5G.",
        ],
        refs=["Recomendación UIT-R M.2083 (IMT-2020)"],
        tags=["5g", "comunicaciones-moviles"],
        freq="alta",
    ),
    # --- IV.7 Modelo OSI y TCP/IP -------------------------------------------------------------------
    q(
        "IV.7",
        "En el modelo OSI, la capa responsable de la representación de los datos (su sintaxis), con funciones como la conversión de formatos, la compresión y el cifrado, es la capa de:",
        ["Presentación (6).", "Sesión (5).", "Transporte (4).", "Aplicación (7)."],
        "A",
        "Las siete capas de **OSI** (ISO/IEC 7498-1), de abajo arriba: física, enlace, red, "
        "transporte, **sesión** (diálogo y sincronización), **presentación** (sintaxis y "
        "representación: codificación, **compresión**, **cifrado**) y **aplicación** (servicios "
        "para las aplicaciones). En TCP/IP, las tres superiores se agrupan en la capa de "
        "aplicación.",
        [
            "Correcta: la capa 6 se ocupa de la representación de los datos.",
            "La capa de sesión gestiona el diálogo, los turnos y los puntos de sincronización.",
            "La capa de transporte da comunicación extremo a extremo (TCP, UDP).",
            "La capa de aplicación ofrece los servicios de red a las aplicaciones.",
        ],
        refs=["ISO/IEC 7498-1: modelo de referencia OSI"],
        tags=["osi", "capas"],
        freq="alta",
    ),
    q(
        "IV.7",
        "¿Cuál es la forma abreviada correcta de la dirección IPv6 2001:0db8:0000:0000:0000:ff00:0042:8329?",
        [
            "2001:db8::ff:42:8329",
            "2001:db8::ff00:42:8329",
            "2001:db8::ff00::42:8329",
            "2001:db8:ff00:42:8329",
        ],
        "B",
        "Una dirección **IPv6** tiene **128 bits** en ocho grupos de 16 bits en hexadecimal. Se "
        "abrevia **quitando los ceros a la izquierda** de cada grupo (0db8 → db8, 0042 → 42, pero "
        "**ff00 se mantiene**) y sustituyendo **una sola** secuencia de grupos a cero por **::** "
        "(RFC 4291 y RFC 5952): **2001:db8::ff00:42:8329**.",
        [
            "ff00 no puede abreviarse a ff: solo se quitan los ceros a la izquierda.",
            "Correcta: ceros a la izquierda suprimidos y un único «::».",
            "«::» solo puede aparecer una vez; si no, la dirección es ambigua.",
            "Sin «::» faltan tres grupos: la dirección tendría solo cinco.",
        ],
        refs=["RFC 4291 (arquitectura de direcciones IPv6)", "RFC 5952 (representación textual)"],
        tags=["ipv6", "direccionamiento"],
        freq="alta",
    ),
    q(
        "IV.7",
        "¿A qué subred pertenece el equipo con dirección 192.168.10.77/26?",
        ["192.168.10.0/26", "192.168.10.32/26", "192.168.10.64/26", "192.168.10.76/26"],
        "C",
        "Una **/26** deja **6 bits** para equipos: bloques de **64** direcciones en el último "
        "octeto (**0, 64, 128 y 192**). 77 cae en el bloque **64-127**: la **red** es "
        "**192.168.10.64**, la **difusión** 192.168.10.127 y los equipos van de la **.65** a la "
        "**.126** (62 asignables). Con la máscara 255.255.255.192: 77 AND 192 = 64.",
        [
            "192.168.10.0/26 abarca de la .0 a la .63; la .77 queda fuera.",
            "En una /26 las subredes empiezan en múltiplos de 64; la .32 no es un inicio de subred válido.",
            "Correcta: 77 AND 192 = 64; la red es 192.168.10.64/26.",
            "La dirección de red no puede ser la de un equipo: tiene a cero los 6 bits de equipo.",
        ],
        refs=["RFC 950 y RFC 4632 (subredes y CIDR)"],
        tags=["subredes", "ipv4", "calculo"],
        freq="alta",
    ),
    q(
        "IV.7",
        "¿Cuál de las siguientes direcciones IPv4 pertenece a uno de los rangos privados de la RFC 1918?",
        ["172.32.10.1", "192.169.1.1", "11.0.0.1", "172.20.5.9"],
        "D",
        "La **RFC 1918** reserva para redes privadas **10.0.0.0/8**, **172.16.0.0/12** (de "
        "**172.16.0.0 a 172.31.255.255**) y **192.168.0.0/16**. Estas direcciones no se encaminan "
        "en Internet y salen a ella mediante **NAT**. 172.20.5.9 está dentro de 172.16/12.",
        [
            "172.32.x.x queda fuera del bloque 172.16.0.0/12, que acaba en 172.31.255.255.",
            "El bloque privado es 192.168.0.0/16; 192.169.x.x es pública.",
            "El bloque privado es 10.0.0.0/8; 11.x.x.x es pública.",
            "Correcta: 172.20.5.9 está en 172.16.0.0/12.",
        ],
        refs=["RFC 1918: Address Allocation for Private Internets"],
        tags=["ipv4", "direcciones-privadas"],
        freq="alta",
    ),
    q(
        "IV.7",
        "El protocolo UDP, frente a TCP:",
        [
            "No está orientado a conexión ni garantiza la entrega ni el orden, pero tiene menos sobrecarga, por lo que se usa en DNS, en streaming o en voz sobre IP.",
            "Establece la conexión mediante un saludo en tres pasos.",
            "Retransmite los segmentos perdidos y controla la congestión.",
            "Funciona en la capa de red del modelo OSI.",
        ],
        "A",
        "**UDP** (RFC 768) es de **transporte**, **no orientado a conexión** y **no fiable**: no "
        "hay saludo inicial, acuses, retransmisiones ni control de flujo o congestión; su cabecera "
        "es de solo **8 bytes**. Por eso se usa donde importa más la rapidez que la fiabilidad, o "
        "donde la fiabilidad la da la aplicación: **DNS**, **DHCP**, **SNMP**, **RTP** (voz y "
        "vídeo) o **QUIC**.",
        [
            "Correcta: sin conexión ni garantías, pero ligero.",
            "El saludo en tres pasos es de TCP.",
            "Las retransmisiones y el control de congestión son de TCP.",
            "UDP es de la capa de transporte (4), no de la de red.",
        ],
        refs=["RFC 768 (UDP)", "RFC 9293 (TCP)"],
        tags=["udp", "tcp", "transporte"],
        freq="alta",
    ),
    # --- IV.8 Internet, HTTP y DNS ----------------------------------------------------------------
    q(
        "IV.8",
        "Un servidor web responde con el código de estado HTTP 403 cuando:",
        [
            "El recurso solicitado no existe.",
            "Ha entendido la petición, pero se niega a atenderla, por ejemplo porque el usuario no tiene permisos sobre el recurso.",
            "Hace falta autenticarse y no se han enviado credenciales válidas.",
            "El recurso se ha trasladado de forma permanente a otra URL.",
        ],
        "B",
        "Según la **RFC 9110**, **403 Forbidden** indica que el servidor **entendió** la petición "
        "pero **se niega a autorizarla** (autenticarse otra vez no lo arreglaría). **401 "
        "Unauthorized** pide **autenticación** (con la cabecera WWW-Authenticate), **404 Not "
        "Found** indica que el recurso no existe y **301 Moved Permanently**, un traslado "
        "permanente. Los 4xx son errores del cliente y los 5xx, del servidor.",
        [
            "Es el 404 Not Found.",
            "Correcta: 403 Forbidden, la petición se entiende pero no se autoriza.",
            "Es el 401 Unauthorized, que exige autenticarse.",
            "Es el 301 Moved Permanently.",
        ],
        refs=["RFC 9110: HTTP Semantics, códigos de estado"],
        tags=["http", "codigos-de-estado"],
        freq="alta",
    ),
    q(
        "IV.8",
        "En DNS, el tipo de registro que asocia un nombre de dominio con una dirección IPv6 es:",
        ["A.", "AAAA.", "MX.", "PTR."],
        "B",
        "Los registros **A** asocian un nombre con una dirección **IPv4** y los **AAAA** (RFC "
        "3596), con una **IPv6**. **MX** indica los servidores de **correo** del dominio, **PTR** "
        "hace la **resolución inversa** (de dirección a nombre), **CNAME** define un **alias** y "
        "**NS** los servidores de nombres autoritativos.",
        [
            "El registro A es para direcciones IPv4.",
            "Correcta: AAAA asocia un nombre con una dirección IPv6.",
            "MX indica los servidores de correo del dominio.",
            "PTR resuelve una dirección en un nombre (resolución inversa).",
        ],
        refs=["RFC 1035 (DNS)", "RFC 3596 (registros AAAA)"],
        tags=["dns", "ipv6"],
        freq="alta",
    ),
    # --- IV.9 Seguridad en redes ------------------------------------------------------------------
    q(
        "IV.9",
        "En una arquitectura de seguridad perimetral, la DMZ (zona desmilitarizada) es:",
        [
            "La red interna donde están los puestos de trabajo.",
            "Un tipo de cifrado para las conexiones VPN.",
            "Una lista negra de direcciones IP bloqueadas.",
            "Una subred intermedia, separada por cortafuegos de Internet y de la red interna, donde se sitúan los servidores accesibles desde el exterior (web, correo, DNS público).",
        ],
        "D",
        "La **DMZ** es una **red perimetral** entre Internet y la red interna. Aloja los "
        "**servicios públicos**, de modo que, si se comprometen, el atacante no está aún en la red "
        "interna: los cortafuegos permiten de Internet a la DMZ solo los servicios publicados y "
        "limitan al máximo el tráfico de la DMZ hacia dentro. Se implementa con un cortafuegos de "
        "tres patas o con dos cortafuegos en serie.",
        [
            "La red interna es la zona más protegida, precisamente separada de la DMZ.",
            "La DMZ es una zona de red, no un algoritmo de cifrado.",
            "Una lista de bloqueo es una regla de filtrado, no una zona de red.",
            "Correcta: subred perimetral para los servicios expuestos.",
        ],
        refs=["CCN-STIC: arquitecturas de seguridad perimetral"],
        tags=["seguridad-perimetral", "dmz", "cortafuegos"],
        freq="alta",
    ),
    q(
        "IV.9",
        "En IPsec, el protocolo AH (Authentication Header), a diferencia de ESP:",
        [
            "Proporciona autenticación del origen e integridad de los paquetes, pero no confidencialidad, porque no cifra.",
            "Cifra la carga útil y es el único que permite el modo túnel.",
            "Se encarga de negociar las asociaciones de seguridad y las claves.",
            "Funciona en la capa de aplicación.",
        ],
        "A",
        "**IPsec** trabaja en la **capa de red** con dos protocolos: **AH** (RFC 4302) da "
        "**autenticación del origen, integridad** (incluida parte de la cabecera IP) y protección "
        "frente a la repetición, **sin cifrar**; **ESP** (RFC 4303) da además "
        "**confidencialidad** (cifrado). Ambos pueden usarse en **modo transporte** o **túnel**. "
        "Las asociaciones de seguridad y las claves las negocia **IKE** (IKEv2, RFC 7296).",
        [
            "Correcta: AH autentica el origen y protege la integridad, pero no cifra.",
            "Quien cifra es ESP, y los dos admiten modo transporte y túnel.",
            "La negociación de claves es tarea de IKE.",
            "IPsec opera en la capa de red (3).",
        ],
        refs=["RFC 4301 (arquitectura IPsec)", "RFC 4302 (AH)", "RFC 4303 (ESP)"],
        tags=["ipsec", "vpn"],
        freq="media",
    ),
    q(
        "IV.9",
        "La principal diferencia entre un IDS y un IPS es que:",
        [
            "El IDS cifra el tráfico y el IPS lo descifra.",
            "El IDS detecta la actividad sospechosa y alerta, normalmente analizando una copia del tráfico, mientras que el IPS se sitúa en línea y puede bloquearla.",
            "El IPS solo funciona en los equipos finales y el IDS solo en la red.",
            "Son sinónimos.",
        ],
        "B",
        "Un **IDS** (*Intrusion Detection System*) analiza el tráfico, normalmente una **copia** "
        "(puerto espejo o TAP), y **genera alertas**; es **pasivo**. Un **IPS** (*Intrusion "
        "Prevention System*) está **en línea** con el tráfico y puede **descartar paquetes o "
        "cortar conexiones**. Ambos pueden detectar por **firmas** o por **anomalías**, y los "
        "hay de red (**NIDS/NIPS**) y de equipo (**HIDS/HIPS**). Snort y Suricata son ejemplos.",
        [
            "Ni el IDS ni el IPS tienen como función cifrar o descifrar el tráfico.",
            "Correcta: el IDS detecta y alerta; el IPS, en línea, bloquea.",
            "Los dos existen en versión de red y de equipo.",
            "No son sinónimos: el IPS actúa y el IDS solo avisa.",
        ],
        refs=["NIST SP 800-94: Guide to Intrusion Detection and Prevention Systems"],
        tags=["ids", "ips", "seguridad-perimetral"],
        freq="alta",
    ),
    # --- IV.10 Redes locales --------------------------------------------------------------------
    q(
        "IV.10",
        "El método de acceso al medio CSMA/CD de Ethernet:",
        [
            "Pasa un testigo (token) de una estación a otra para dar el turno de transmisión.",
            "Evita las colisiones con confirmaciones (ACK) de cada trama, como en Wi-Fi.",
            "Escucha el medio antes de transmitir, detecta las colisiones mientras transmite y, si se produce una, espera un tiempo aleatorio antes de reintentar; en los enlaces conmutados full-duplex no se usa.",
            "Asigna a cada estación una ranura de tiempo fija.",
        ],
        "C",
        "**CSMA/CD** (IEEE 802.3): la estación **escucha** el medio (*carrier sense*), transmite "
        "si está libre, **detecta la colisión** (*collision detection*), envía una señal de "
        "atasco (*jam*) y espera un tiempo aleatorio con **retroceso exponencial binario**. Solo "
        "tiene sentido en medio compartido (**half-duplex**, concentradores); en las redes "
        "**conmutadas full-duplex** no hay colisiones. **Wi-Fi** usa **CSMA/CA**.",
        [
            "El paso de testigo es propio de Token Ring (IEEE 802.5) o Token Bus.",
            "Las confirmaciones para evitar colisiones son de CSMA/CA (Wi-Fi).",
            "Correcta: escucha, detección de colisiones y retroceso exponencial binario.",
            "Las ranuras de tiempo fijas son TDMA, no Ethernet.",
        ],
        refs=["IEEE 802.3: CSMA/CD"],
        tags=["ethernet", "csma-cd", "acceso-al-medio"],
        freq="alta",
    ),
    q(
        "IV.10",
        "En una red local con enlaces redundantes entre conmutadores, ¿qué protocolo evita los bucles de capa 2 bloqueando los puertos redundantes?",
        [
            "VRRP.",
            "OSPF.",
            "ARP.",
            "STP (Spanning Tree Protocol, IEEE 802.1D) o sus variantes RSTP y MSTP.",
        ],
        "D",
        "Sin control, un bucle de capa 2 provoca **tormentas de difusión** y tablas MAC inestables. "
        "**STP** elige un **puente raíz** y calcula un **árbol de expansión** sin bucles, "
        "**bloqueando** los puertos redundantes, que se activan si falla un enlace. **RSTP** "
        "(802.1w) converge mucho más rápido y **MSTP** (802.1s) permite un árbol por grupo de "
        "VLAN; hoy ambos se integran en IEEE 802.1Q.",
        [
            "VRRP da redundancia de la puerta de enlace (router virtual), en capa 3.",
            "OSPF es un protocolo de encaminamiento IP de estado de enlace, en capa 3.",
            "ARP resuelve direcciones IPv4 en direcciones MAC.",
            "Correcta: STP y sus variantes eliminan los bucles de capa 2.",
        ],
        refs=["IEEE 802.1D (STP)", "IEEE 802.1Q (RSTP y MSTP integrados)"],
        tags=["stp", "conmutacion", "redes-locales"],
        freq="alta",
    ),
]
