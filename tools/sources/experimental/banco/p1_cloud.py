# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""1.ª parte · Tema IV.3: cloud computing (IaaS, PaaS, SaaS; nubes privadas, públicas e híbridas), contenedores."""

from banco.comun import q

T = "IV.3"
NIST = "NIST SP 800-145, The NIST Definition of Cloud Computing"

QUESTIONS = [
    q(
        T,
        "Según la definición del NIST, en el modelo de servicio SaaS (Software as a Service):",
        [
            "El cliente gestiona el sistema operativo y el almacenamiento de las máquinas virtuales.",
            "El cliente despliega sus propias aplicaciones sobre lenguajes y herramientas que ofrece el proveedor.",
            "El cliente usa las aplicaciones del proveedor, que se ejecutan en una infraestructura en la nube, sin gestionar ni la infraestructura ni la aplicación, salvo opciones limitadas de configuración.",
            "El cliente alquila el hardware físico y lo instala en su propio CPD.",
        ],
        "C",
        "El NIST distingue tres modelos de servicio. En **SaaS** el cliente **usa una aplicación** "
        "del proveedor (correo, ofimática, CRM) y solo gestiona algunos **parámetros de "
        "configuración** de usuario. En **PaaS** despliega **sus propias aplicaciones** sobre la "
        "plataforma del proveedor, y en **IaaS** controla **sistemas operativos, almacenamiento y "
        "aplicaciones** sobre recursos virtualizados.",
        [
            "Gestionar el sistema operativo de las máquinas virtuales es propio de IaaS.",
            "Desplegar aplicaciones propias sobre la plataforma del proveedor es PaaS.",
            None,
            "Alquilar hardware para instalarlo en el propio CPD no es un servicio en la nube.",
        ],
        refs=[NIST],
        tags=["cloud", "saas"],
    ),
    q(
        T,
        "Un organismo publica su aplicación web en un servicio gestionado al que solo sube el código y la configuración, mientras el proveedor se ocupa de los servidores, el sistema operativo, el entorno de ejecución y el escalado. Ese servicio es un ejemplo de:",
        ["PaaS.", "IaaS.", "SaaS.", "Nube privada local (on-premise)."],
        "A",
        "En **PaaS** (Platform as a Service) el proveedor gestiona la infraestructura, el **sistema "
        "operativo** y el **entorno de ejecución**, y el cliente controla sus **aplicaciones** y su "
        "configuración. Son PaaS, por ejemplo, los servicios de aplicaciones web gestionados o las "
        "bases de datos gestionadas.",
        [
            None,
            "En IaaS el cliente administraría las máquinas virtuales y su sistema operativo.",
            "En SaaS el cliente usaría una aplicación del proveedor, no desplegaría la suya.",
            "Una nube privada local la gestiona la propia organización en su CPD.",
        ],
        refs=[NIST],
        tags=["cloud", "paas"],
    ),
    q(
        T,
        "En el modelo de responsabilidad compartida de un servicio IaaS, ¿quién es responsable, normalmente, de aplicar los parches de seguridad del sistema operativo de las máquinas virtuales?",
        [
            "El proveedor, porque es el propietario del hardware.",
            "El fabricante del hipervisor.",
            "Nadie, porque las máquinas virtuales en la nube no necesitan parches.",
            "El cliente, porque en IaaS gestiona el sistema operativo invitado y lo que se ejecuta sobre él.",
        ],
        "D",
        "En **IaaS** el proveedor responde de la **seguridad física**, la red y el **hipervisor**; el "
        "**cliente** responde del **sistema operativo invitado** (parches, configuración), las "
        "aplicaciones, los datos, las identidades y las reglas de red de sus máquinas. Cuanto más se "
        "sube hacia PaaS y SaaS, más responsabilidades asume el proveedor.",
        [
            "El proveedor gestiona el hardware y el hipervisor, pero no el sistema operativo invitado del cliente.",
            "El hipervisor lo mantiene el proveedor; el sistema operativo invitado, el cliente.",
            "Las máquinas virtuales necesitan parches como cualquier servidor.",
            None,
        ],
        tags=["cloud", "iaas", "responsabilidad-compartida"],
    ),
    q(
        T,
        "Según el NIST, una nube híbrida es:",
        [
            "Una nube pública con servidores de varios fabricantes.",
            "La composición de dos o más infraestructuras en la nube distintas (privada, comunitaria o pública) que siguen siendo entidades separadas, pero unidas por tecnología que permite la portabilidad de datos y aplicaciones.",
            "Una nube privada alojada en el CPD de la propia organización.",
            "Un servicio que combina IaaS y SaaS del mismo proveedor.",
        ],
        "B",
        "El NIST define cuatro modelos de despliegue: **privada** (para una sola organización), "
        "**comunitaria** (para una comunidad con intereses comunes), **pública** (abierta al "
        "público general) e **híbrida**: composición de dos o más de las anteriores que siguen "
        "siendo **entidades separadas** pero están unidas por tecnología que permite la "
        "**portabilidad** (p. ej., desbordar a la pública en picos de carga, *cloud bursting*).",
        [
            "La variedad de fabricantes del hardware no define el modelo de despliegue.",
            None,
            "Es una nube privada local, no híbrida.",
            "Combinar modelos de servicio (IaaS, SaaS) no es lo mismo que combinar modelos de despliegue.",
        ],
        refs=[NIST],
        tags=["cloud", "nube-hibrida"],
    ),
    q(
        T,
        "Una infraestructura en la nube compartida por varias Administraciones públicas con requisitos comunes de seguridad y cumplimiento normativo, para su uso exclusivo, corresponde en la terminología del NIST al modelo de despliegue de:",
        ["Nube comunitaria.", "Nube pública.", "Nube híbrida.", "Nube personal."],
        "A",
        "La **nube comunitaria** se dedica al **uso exclusivo de una comunidad** de organizaciones "
        "con **intereses comunes** (misión, requisitos de seguridad, políticas o cumplimiento). "
        "Puede gestionarla una de ellas o un tercero, dentro o fuera de sus instalaciones.",
        [
            None,
            "La nube pública está abierta al público general, no a una comunidad concreta.",
            "La híbrida combina dos o más infraestructuras distintas; aquí hay una sola compartida.",
            "«Nube personal» no es uno de los modelos de despliegue del NIST.",
        ],
        refs=[NIST],
        tags=["cloud", "nube-comunitaria"],
    ),
    q(
        T,
        "¿Cuál de las siguientes NO es una de las cinco características esenciales de la computación en la nube según el NIST?",
        [
            "Autoservicio bajo demanda.",
            "Acceso amplio a la red.",
            "Elasticidad rápida.",
            "Contrato de permanencia mínima con el proveedor.",
        ],
        "D",
        "Las cinco características esenciales del NIST son: **autoservicio bajo demanda**, **acceso "
        "amplio a la red**, **agrupación de recursos** (multiinquilino), **elasticidad rápida** y "
        "**servicio medido** (pago por uso). La permanencia mínima es una condición contractual, "
        "más bien contraria a la idea de pago por uso.",
        [
            "Es una característica esencial: el cliente obtiene recursos sin intervención humana del proveedor.",
            "Es una característica esencial: acceso por la red desde clientes heterogéneos.",
            "Es una característica esencial: los recursos se amplían y reducen rápidamente según la demanda.",
            None,
        ],
        refs=[NIST],
        tags=["cloud", "nist", "pregunta-negativa"],
    ),
    q(
        T,
        "Un ministerio contrata un servicio de correo y ofimática en modalidad SaaS. Según el modelo de responsabilidad compartida, ¿qué sigue siendo responsabilidad del ministerio?",
        [
            "Aplicar los parches del sistema operativo de los servidores de correo.",
            "Mantener el hipervisor y el hardware del proveedor.",
            "La gestión de sus usuarios, identidades y permisos y la protección de sus datos.",
            "La seguridad física de los centros de datos del proveedor.",
        ],
        "C",
        "Incluso en **SaaS** el cliente conserva la responsabilidad sobre **sus datos**, las "
        "**cuentas e identidades** (alta y baja de usuarios, autenticación multifactor), los "
        "**permisos** y la configuración que el servicio le permite. Todo lo que está por debajo "
        "de la aplicación lo gestiona el proveedor.",
        [
            "En SaaS los servidores y su sistema operativo los gestiona el proveedor.",
            "El hipervisor y el hardware son responsabilidad del proveedor en cualquier modelo.",
            None,
            "La seguridad física del centro de datos es siempre del proveedor.",
        ],
        tags=["cloud", "saas", "responsabilidad-compartida"],
    ),
    q(
        T,
        "En la adopción de servicios en la nube, el término «vendor lock-in» se refiere a:",
        [
            "El cifrado de los datos con claves custodiadas por el proveedor.",
            "La dependencia de un proveedor que dificulta o encarece cambiar a otro, por usar servicios, formatos o API propietarios.",
            "El bloqueo de la cuenta del cliente por impago.",
            "La restricción de acceso a la consola por direcciones IP.",
        ],
        "B",
        "El **vendor lock-in** (cautividad tecnológica) es la **dependencia** de un proveedor que "
        "hace costoso **migrar** a otro: servicios gestionados propietarios, formatos de datos "
        "cerrados, costes de salida de datos o API no estándar. Se mitiga con estándares abiertos, "
        "contenedores, infraestructura como código portable y cláusulas de reversibilidad en los "
        "contratos.",
        [
            "Las claves custodiadas por el proveedor son una cuestión de gestión de claves, no de lock-in.",
            None,
            "El bloqueo por impago es una incidencia contractual, no lo que designa el término.",
            "La restricción por IP es un control de acceso.",
        ],
        tags=["cloud", "lock-in"],
    ),
    q(
        T,
        "El modelo de computación en la nube en el que el desarrollador sube funciones que se ejecutan en respuesta a eventos, sin gestionar servidores y pagando solo por las ejecuciones, se denomina:",
        [
            "Infraestructura como código (IaC).",
            "Virtualización de escritorios (VDI).",
            "Funciones como servicio (FaaS), también llamado computación sin servidor (serverless).",
            "Red definida por software (SDN).",
        ],
        "C",
        "En **FaaS** o **serverless** el proveedor ejecuta **funciones** bajo demanda cuando ocurre un "
        "**evento** (una petición HTTP, un fichero nuevo, un mensaje en una cola) y **escala** "
        "automáticamente, incluso a cero. Se factura por **ejecución y tiempo de cómputo**. Se "
        "considera una evolución del modelo PaaS.",
        [
            "La IaC describe la infraestructura en ficheros versionables (p. ej., Terraform), no un modelo de ejecución.",
            "La VDI sirve escritorios virtuales a los usuarios.",
            None,
            "La SDN separa el plano de control del de datos en la red.",
        ],
        tags=["cloud", "serverless", "faas"],
    ),
    q(
        T,
        "¿En qué se diferencian principalmente los contenedores de las máquinas virtuales?",
        [
            "Los contenedores comparten el núcleo del sistema operativo anfitrión y aíslan procesos, por lo que son más ligeros y arrancan más rápido que una máquina virtual con su propio sistema operativo completo.",
            "Los contenedores necesitan un hipervisor de tipo 1 y las máquinas virtuales no.",
            "Las máquinas virtuales no pueden ejecutarse en la nube.",
            "Los contenedores incluyen siempre su propio núcleo del sistema operativo.",
        ],
        "A",
        "Un **contenedor** empaqueta la aplicación con sus dependencias y se ejecuta como procesos "
        "aislados (en Linux, con *namespaces* y *cgroups*) que **comparten el núcleo** del anfitrión. "
        "Una **máquina virtual** emula un equipo completo con su **propio sistema operativo** sobre "
        "un **hipervisor**. Por eso los contenedores ocupan menos y arrancan en segundos, a cambio "
        "de un aislamiento menor.",
        [
            None,
            "Es al revés: los hipervisores son propios de las máquinas virtuales.",
            "Las máquinas virtuales son la base de los servicios IaaS.",
            "Los contenedores comparten el núcleo del anfitrión; no incluyen uno propio.",
        ],
        tags=["contenedores", "virtualizacion"],
    ),
]

RESERVE = [
    q(
        T,
        "En Kubernetes, la unidad mínima de despliegue, que agrupa uno o varios contenedores que comparten red y almacenamiento, es:",
        ["El Deployment.", "El Service.", "El Node.", "El Pod."],
        "D",
        "El **Pod** es la unidad más pequeña que Kubernetes crea y planifica: uno o varios "
        "contenedores que comparten **dirección IP**, espacio de puertos y **volúmenes**. Un "
        "**Deployment** gestiona réplicas de Pods y sus actualizaciones; un **Service** da un punto "
        "de acceso estable a un conjunto de Pods; un **Node** es una máquina del clúster.",
        [
            "El Deployment declara y gestiona réplicas de Pods; no es la unidad mínima.",
            "El Service expone un conjunto de Pods con una dirección estable.",
            "El Node es la máquina (física o virtual) donde se ejecutan los Pods.",
            None,
        ],
        tags=["kubernetes", "contenedores"],
    ),
]
