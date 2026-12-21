# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""1.ª parte · Tema II.2: elementos de videoconferencia (novedad del programa de 2026)."""

from banco.comun import q

T = "II.2"

QUESTIONS = [
    q(
        T,
        "¿Qué códec de audio, abierto y libre de regalías, es de uso obligatorio en WebRTC y se emplea en la mayoría de las plataformas de videoconferencia por su baja latencia y su buena calidad con anchos de banda variables?",
        ["Opus.", "MP3.", "FLAC.", "AAC-LD."],
        "A",
        "**Opus** (RFC 6716, IETF) es un códec de audio abierto que combina tecnologías para voz y "
        "música, con **latencia algorítmica muy baja** y tasas de bits adaptables. Es de "
        "**implementación obligatoria en WebRTC**, junto con G.711. Para vídeo, WebRTC exige VP8 y "
        "H.264.",
        [
            None,
            "MP3 tiene demasiada latencia para comunicación interactiva y no es un códec de WebRTC.",
            "FLAC es un códec sin pérdidas para almacenamiento, no para tiempo real.",
            "AAC-LD es de baja latencia y lo usan algunos equipos de sala, pero no es abierto ni de uso obligatorio en WebRTC.",
        ],
        refs=["RFC 6716 (Opus)", "RFC 7874 (WebRTC Audio Codec Requirements)"],
        tags=["videoconferencia", "codecs", "webrtc"],
    ),
    q(
        T,
        "En el equipamiento de una sala de videoconferencia, una cámara PTZ es aquella que:",
        [
            "Transmite el vídeo por fibra óptica (Point-To-Zone).",
            "Solo funciona con protocolos propietarios del fabricante.",
            "Incorpora un sensor de profundidad para detectar a los participantes.",
            "Puede moverse en horizontal y en vertical y hacer zoom, normalmente por control remoto.",
        ],
        "D",
        "**PTZ** son las siglas de **pan-tilt-zoom**: giro horizontal (*pan*), inclinación vertical "
        "(*tilt*) y **zoom**. Se controlan a distancia (mando, software o protocolos como VISCA) y "
        "suelen admitir **posiciones predefinidas** (presets) o seguimiento automático de quien "
        "habla.",
        [
            "Es un desarrollo inventado de las siglas; PTZ no se refiere al medio de transmisión.",
            "Hay cámaras PTZ con protocolos de control abiertos o estándar y con salidas USB, HDMI o IP.",
            "La detección de participantes es una función adicional de algunas cámaras, no lo que significa PTZ.",
            None,
        ],
        tags=["videoconferencia", "camaras"],
    ),
    q(
        T,
        "En un sistema de videoconferencia, la cancelación de eco acústico (AEC) sirve para:",
        [
            "Reducir el ancho de banda comprimiendo el audio.",
            "Evitar que el sonido que sale por los altavoces de una sala vuelva a captarse por sus micrófonos y lo oigan los participantes remotos como eco.",
            "Sincronizar el audio con el vídeo (sincronización labial).",
            "Cifrar el audio extremo a extremo.",
        ],
        "B",
        "La **cancelación de eco acústico** estima la señal que reproducen los altavoces y la "
        "**resta** de lo que captan los micrófonos, para que los participantes remotos no oigan su "
        "propia voz con retardo. Suele combinarse con la **supresión de ruido** y el **control "
        "automático de ganancia** (AGC).",
        [
            "Comprimir el audio es tarea del códec, no del cancelador de eco.",
            None,
            "La sincronización labial (lip sync) es otro problema, de alineación temporal entre flujos.",
            "El cifrado del audio lo aporta SRTP, no la cancelación de eco.",
        ],
        tags=["videoconferencia", "audio"],
    ),
    q(
        T,
        "Una cámara web USB que funciona en Windows, Linux o macOS sin instalar controladores del fabricante cumple, normalmente, la especificación:",
        [
            "UVC (USB Video Class).",
            "HID (Human Interface Device).",
            "MTP (Media Transfer Protocol).",
            "UASP (USB Attached SCSI Protocol).",
        ],
        "A",
        "La **USB Video Class (UVC)** es la clase estándar de dispositivos de vídeo USB: los sistemas "
        "operativos incluyen un controlador genérico, de modo que las cámaras UVC funcionan sin "
        "drivers adicionales (*plug and play*). Para el audio existe la clase **UAC** (USB Audio "
        "Class).",
        [
            None,
            "HID es la clase de teclados, ratones y otros dispositivos de interacción.",
            "MTP sirve para transferir archivos multimedia (p. ej., desde un móvil), no para vídeo en tiempo real.",
            "UASP es un protocolo de almacenamiento masivo por USB.",
        ],
        tags=["videoconferencia", "usb", "perifericos"],
    ),
    q(
        T,
        "Una pantalla o cámara de videoconferencia con resolución «Full HD» (1080p) muestra o capta imágenes de:",
        [
            "1280 × 720 píxeles.",
            "2560 × 1440 píxeles.",
            "3840 × 2160 píxeles.",
            "1920 × 1080 píxeles.",
        ],
        "D",
        "**Full HD** o **1080p** son **1920 × 1080** píxeles (relación 16:9; la «p» indica barrido "
        "progresivo). **HD** o 720p son 1280 × 720, **QHD** o 1440p son 2560 × 1440 y **4K UHD** son "
        "3840 × 2160.",
        [
            "Es HD (720p).",
            "Es QHD (1440p).",
            "Es 4K UHD (2160p).",
            None,
        ],
        tags=["videoconferencia", "visualizacion"],
    ),
    q(
        T,
        "Para alimentar eléctricamente una cámara de videoconferencia IP y transmitir sus datos por el mismo cable de red Ethernet se utiliza la tecnología:",
        [
            "USB-C con Power Delivery.",
            "Power over Ethernet (PoE), normalizada en la familia IEEE 802.3af/at/bt.",
            "Wake-on-LAN.",
            "PLC (Power Line Communications).",
        ],
        "B",
        "**PoE** suministra energía por el **cable de par trenzado** junto con los datos, desde un "
        "conmutador o un inyector PoE. Lo normalizan **IEEE 802.3af** (PoE, hasta 15,4 W en el "
        "puerto), **802.3at** (PoE+, 30 W) y **802.3bt** (PoE++, hasta 60 y 90 W). Simplifica la "
        "instalación de cámaras, teléfonos IP y puntos de acceso.",
        [
            "USB-C Power Delivery alimenta por USB, no por el cable Ethernet.",
            None,
            "Wake-on-LAN enciende un equipo con un paquete mágico; no le suministra energía.",
            "PLC transmite datos por la red eléctrica, justo al revés.",
        ],
        refs=["IEEE 802.3af, 802.3at y 802.3bt"],
        tags=["videoconferencia", "poe"],
    ),
]

RESERVE = [
    q(
        T,
        "¿Cuál es el protocolo de señalización definido por el IETF que se usa para establecer, modificar y terminar sesiones de voz y videoconferencia sobre IP?",
        ["H.323.", "SIP (Session Initiation Protocol).", "RTP (Real-time Transport Protocol).", "RTSP (Real Time Streaming Protocol)."],
        "B",
        "**SIP** (RFC 3261, IETF) es un protocolo de **señalización** de texto, parecido a HTTP, que "
        "establece, modifica y termina sesiones; la descripción de los medios va en **SDP**. "
        "**H.323** es la familia equivalente de la **UIT-T**, muy presente en equipos de sala "
        "veteranos. Los medios viajan por **RTP** (cifrado: **SRTP**).",
        [
            "H.323 es un conjunto de recomendaciones de la UIT-T, no del IETF.",
            None,
            "RTP transporta el audio y el vídeo, pero no establece ni termina las sesiones.",
            "RTSP controla la reproducción de flujos (streaming), no la señalización de llamadas.",
        ],
        refs=["RFC 3261 (SIP)", "Recomendación UIT-T H.323"],
        tags=["videoconferencia", "sip", "senalizacion"],
    ),
]
