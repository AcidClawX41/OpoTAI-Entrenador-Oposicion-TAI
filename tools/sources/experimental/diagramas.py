# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Eric Valls Gramunt
"""Diagramas SVG de los supuestos del banco experimental 2027 (elaboración propia).

Uso (desde ``tools/``)::

    uv run python sources/experimental/diagramas.py                 # escribe los SVG
    uv run python sources/experimental/diagramas.py --check         # falla si cambiarían
    uv run python sources/experimental/diagramas.py --png DIR       # además, vistas previas PNG

Escribe ``data/banks/assets/opotai-experimental-2027/<nombre>.svg``. Cada SVG pasa
:func:`opotai.figures.check_svg` (autónomo, sin scripts ni referencias externas, ``viewBox`` igual a
``width``/``height`` y letra ≥ 13 px) y sigue la gama de colores de ``tools/README.md``. Las vistas
previas PNG se generan con el Chromium preinstalado (no se versionan).

Autor: Eric Valls Gramunt.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parents[1]
REPO = TOOLS.parent
OUT_DIR = REPO / "data" / "banks" / "assets" / "opotai-experimental-2027"
sys.path.insert(0, str(TOOLS))

from opotai.diagrams import find_chromium  # noqa: E402
from opotai.figures import check_svg  # noqa: E402

FONT = "Inter, system-ui, sans-serif"
INK = "#1f2937"
MUTED = "#475569"
LINE = "#64748b"
# Gama de tools/README.md (relleno, borde)
VIOLET = ("#ede9fe", "#7c3aed")
INDIGO = ("#e0e7ff", "#4f46e5")
BLUE = ("#dbeafe", "#2563eb")
CYAN = ("#cffafe", "#0891b2")
GREEN = ("#d1fae5", "#059669")
AMBER = ("#fef3c7", "#d97706")
ROSE = ("#ffe4e6", "#e11d48")
NEUTRAL = ("#f8fafc", "#cbd5e1")
NOTE = ("#fef9c3", "#ca8a04")


class Svg:
    def __init__(self, width: int, height: int, title: str, desc: str) -> None:
        self.w, self.h, self.title, self.desc = width, height, title, desc
        self.parts: list[str] = []

    def add(self, s: str) -> None:
        self.parts.append(s)

    def rect(self, x, y, w, h, colors=NEUTRAL, rx=8, sw=1.5, dash=None) -> None:
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{colors[0]}" '
            f'stroke="{colors[1]}" stroke-width="{sw}"{d}/>'
        )

    def text(self, x, y, s, size=14, weight=None, anchor="start", fill=INK, italic=False) -> None:
        w = f' font-weight="{weight}"' if weight else ""
        it = ' font-style="italic"' if italic else ""
        self.add(
            f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{w}{it}>'
            f"{escape(s)}</text>"
        )

    def box(self, x, y, w, h, lines, colors=NEUTRAL, size=14, rx=8, dash=None) -> None:
        """Caja con líneas centradas; la primera en negrita."""
        self.rect(x, y, w, h, colors, rx=rx, dash=dash)
        lh = size + 5
        top = y + h / 2 - (len(lines) - 1) * lh / 2 + size * 0.35
        for i, line in enumerate(lines):
            self.text(
                x + w / 2,
                round(top + i * lh, 1),
                line,
                size=size if i == 0 else size - 1 if size > 13 else size,
                weight="600" if i == 0 else None,
                anchor="middle",
                fill=INK if i == 0 else MUTED,
            )

    def table(self, x, y, w, name, rows, colors=BLUE, row_h=22) -> tuple[int, int, int, int]:
        """Tabla de un modelo de datos: cabecera con el nombre y filas «marca campo»."""
        h = 30 + row_h * len(rows) + 8
        self.rect(x, y, w, h, ("#ffffff", colors[1]), rx=6)
        self.add(
            f'<path d="M{x} {y + 30}V{y + 6}a6 6 0 0 1 6-6H{x + w - 6}a6 6 0 0 1 6 6V{y + 30}Z" '
            f'fill="{colors[0]}" stroke="{colors[1]}" stroke-width="1.5"/>'
        )
        self.text(x + w / 2, y + 20, name, size=14, weight="700", anchor="middle")
        for i, (mark, field) in enumerate(rows):
            yy = y + 30 + row_h * (i + 1) - 6
            if mark:
                self.text(x + 10, yy, mark, size=13, weight="700", fill=colors[1])
            self.text(x + 48, yy, field, size=14, fill=INK if mark else MUTED)
        return x, y, w, h

    def line(self, pts, arrow=True, color=LINE, dash=None, sw=1.6) -> None:
        d = "M" + "L".join(f"{px} {py}" for px, py in pts)
        m = ' marker-end="url(#flecha)"' if arrow else ""
        ds = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}"{ds}{m}/>')

    def label(self, x, y, s, size=13, anchor="middle", fill=MUTED, bg=True) -> None:
        if bg:
            w = len(s) * size * 0.56 + 8
            x0 = x - w / 2 if anchor == "middle" else x - 4 if anchor == "start" else x - w + 4
            self.add(f'<rect x="{x0:.1f}" y="{y - size + 1}" width="{w:.1f}" height="{size + 5}" fill="#ffffff"/>')
        self.text(x, y, s, size=size, anchor=anchor, fill=fill)

    def render(self) -> str:
        head = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
            f'height="{self.h}" role="img" aria-labelledby="titulo descripcion">\n'
            f'  <title id="titulo">{escape(self.title)}</title>\n'
            f'  <desc id="descripcion">{escape(self.desc)}</desc>\n'
            "  <defs>\n"
            '    <marker id="flecha" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" '
            'orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#64748b"/></marker>\n'
            "  </defs>\n"
            f'  <rect x="1" y="1" width="{self.w - 2}" height="{self.h - 2}" rx="14" fill="#ffffff" '
            'stroke="#d1d5db" stroke-width="1.5"/>\n'
            f'  <g font-family="{FONT}" font-size="14" fill="{INK}">\n'
        )
        body = "".join(f"    {p}\n" for p in self.parts)
        return head + body + "  </g>\n</svg>\n"


# --- Supuesto 1 (II + III): almacén de datos de becas y desarrollo ágil ---------------------------


def s1_estrella() -> Svg:
    s = Svg(
        880,
        600,
        "Esquema en estrella del almacén OBSERVA-BECAS",
        "Tabla de hechos HECHOS_SOLICITUD en el centro, con las claves sk_tiempo, sk_centro, "
        "sk_convocatoria y sk_solicitante, la dimensión degenerada num_expediente y las medidas "
        "importe_solicitado, importe_concedido y concedida (0 o 1). La rodean cuatro dimensiones "
        "unidas a ella por relaciones 1 a N: DIM_TIEMPO (sk_tiempo, fecha, mes, trimestre, anio), "
        "DIM_CONVOCATORIA (sk_convocatoria, curso, tipo_beca, nivel_estudios), DIM_CENTRO "
        "(sk_centro, cod_centro, nombre, municipio, provincia, ccaa, vigente_desde, vigente_hasta) "
        "y DIM_SOLICITANTE (sk_solicitante, tramo_renta, sexo, tramo_edad).",
    )
    s.text(440, 34, "Almacén OBSERVA-BECAS · esquema en estrella", size=17, weight="700", anchor="middle")
    t = s.table(
        30, 70, 220, "DIM_TIEMPO",
        [("PK", "sk_tiempo"), ("", "fecha"), ("", "mes"), ("", "trimestre"), ("", "anio")], AMBER,
    )  # fmt: skip
    c = s.table(
        30, 360, 220, "DIM_CONVOCATORIA",
        [("PK", "sk_convocatoria"), ("", "curso"), ("", "tipo_beca"), ("", "nivel_estudios")], GREEN,
    )  # fmt: skip
    ce = s.table(
        630, 60, 220, "DIM_CENTRO",
        [("PK", "sk_centro"), ("", "cod_centro"), ("", "nombre"), ("", "municipio"), ("", "provincia"),
         ("", "ccaa"), ("", "vigente_desde"), ("", "vigente_hasta")], CYAN,
    )  # fmt: skip
    so = s.table(
        630, 370, 220, "DIM_SOLICITANTE",
        [("PK", "sk_solicitante"), ("", "tramo_renta"), ("", "sexo"), ("", "tramo_edad")], VIOLET,
    )  # fmt: skip
    f = s.table(
        320, 150, 240, "HECHOS_SOLICITUD",
        [("FK", "sk_tiempo"), ("FK", "sk_centro"), ("FK", "sk_convocatoria"), ("FK", "sk_solicitante"),
         ("DD", "num_expediente"), ("M", "importe_solicitado"), ("M", "importe_concedido"), ("M", "concedida")],
        ROSE,
    )  # fmt: skip
    fx, fy, fw, fh = f
    # Relaciones 1:N (1 junto a la dimensión, N junto a los hechos)
    links = [
        ((t[0] + t[2], t[1] + 60), (fx, fy + 60)),
        ((c[0] + c[2], c[1] + 50), (fx, fy + 140)),
        ((ce[0], ce[1] + 60), (fx + fw, fy + 82)),
        ((so[0], so[1] + 50), (fx + fw, fy + 104)),
    ]
    for (x1, y1), (x2, y2) in links:
        s.line([(x1, y1), (x2, y2)], arrow=False, sw=1.8)
        length = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
        ux, uy = (x2 - x1) / length, (y2 - y1) / length
        for (px, py), sign, tag in (((x1, y1), 1, "1"), ((x2, y2), -1, "N")):
            # Normal hacia fuera de la tabla (mismo sentido horizontal que la línea al salir de
            # ella), para que la etiqueta no pise el borde de la caja.
            nx, ny = uy, -ux
            if nx * sign * ux < 0:
                nx, ny = -nx, -ny
            lx, ly = px + sign * ux * 28 + nx * 12, py + sign * uy * 28 + ny * 12 + 5
            s.text(round(lx, 1), round(ly, 1), tag, size=15, weight="700", anchor="middle")
    s.text(440, 556, "PK clave primaria · FK clave foránea · DD dimensión degenerada · M medida",
           size=13, anchor="middle", fill=MUTED)  # fmt: skip
    s.text(440, 578, "Claves sk_*: claves subrogadas (enteros generados en el almacén)",
           size=13, anchor="middle", fill=MUTED)  # fmt: skip
    return s


def s1_arquitectura() -> Svg:
    s = Svg(
        880,
        470,
        "Arquitectura de datos y canalización CI/CD de OBSERVA-BECAS",
        "Arriba, el flujo de datos: tres orígenes (sede electrónica con PostgreSQL, registro de "
        "centros con Oracle y ficheros CSV de tramos de renta) alimentan un proceso ETL nocturno "
        "con Apache Hop, que carga un área de preparación (staging) y después el almacén de datos "
        "en PostgreSQL 16 con esquema en estrella; sobre él, una capa OLAP y el cuadro de mando en "
        "Apache Superset. Abajo, la canalización de GitLab CI/CD de la aplicación: push a GitLab, "
        "compilación con Maven, pruebas con JUnit, análisis con SonarQube y umbral de calidad, "
        "imagen de contenedor en el registro Harbor, despliegue automático en preproducción y "
        "despliegue en producción con aprobación manual.",
    )
    s.text(30, 34, "1 · Flujo de datos (carga nocturna)", size=16, weight="700")
    srcs = [("Sede electrónica", "PostgreSQL (OLTP)"), ("Registro de centros", "Oracle 19c"), ("Tramos de renta", "ficheros CSV")]
    for i, lines in enumerate(srcs):
        s.box(30, 52 + i * 62, 170, 50, list(lines), BLUE, size=14)
        s.line([(200, 77 + i * 62), (222, 77 + i * 62)], arrow=False)
    s.line([(222, 77), (222, 201)], arrow=False)
    s.line([(222, 139), (240, 139)])
    s.box(244, 104, 130, 70, ["ETL nocturno", "Apache Hop", "02:00 h"], AMBER)
    s.line([(374, 139), (400, 139)])
    s.box(404, 104, 120, 70, ["Staging", "limpieza y", "validación"], NEUTRAL)
    s.line([(524, 139), (550, 139)])
    s.box(554, 104, 130, 70, ["Almacén de datos", "PostgreSQL 16", "estrella"], ROSE)
    s.line([(684, 139), (697, 139), (697, 94), (706, 94)])
    s.box(710, 64, 140, 60, ["Capa OLAP", "cubos y agregados"], VIOLET)
    s.box(710, 150, 140, 70, ["Cuadro de mando", "Apache Superset", "KPI y semáforos"], GREEN)
    s.line([(780, 124), (780, 146)])
    s.text(30, 262, "2 · Canalización de GitLab CI/CD de la aplicación web (Java 21 · Spring Boot)", size=16, weight="700")
    steps = [
        (["git push", "GitLab"], NEUTRAL),
        (["build", "Maven"], BLUE),
        (["test", "JUnit 5"], BLUE),
        (["análisis", "SonarQube"], AMBER),
        (["package", "imagen →", "Harbor"], CYAN),
        (["deploy PRE", "automático"], GREEN),
        (["deploy PRO", "aprobación", "manual"], ROSE),
    ]
    x = 30
    w = 106
    for i, (lines, col) in enumerate(steps):
        s.box(x, 282, w, 70, lines, col, size=13)
        if i < len(steps) - 1:
            s.line([(x + w, 317), (x + w + 14, 317)])
        x += w + 14
    s.box(266, 378, 260, 44, ["Umbral de calidad (quality gate)", "si falla, la canalización se detiene"], NOTE, size=13)
    s.line([(392, 352), (392, 374)], dash="4 3")
    s.text(440, 446, "Sprints de 2 semanas · revisión del sprint con la Subdirección de Becas", size=13, anchor="middle", fill=MUTED)
    return s


# --- Supuesto 2 (II + III): asistente con IA generativa y RAG --------------------------------------


def s2_rag() -> Svg:
    s = Svg(
        880,
        560,
        "Arquitectura del asistente ARIA con generación aumentada por recuperación",
        "Arriba, la ingesta diaria: los documentos (fichas de procedimientos, preguntas frecuentes "
        "y normativa del BOE) se extraen y se trocean en fragmentos de unos 500 tokens con 50 de "
        "solape; un modelo de embeddings los convierte en vectores de 1024 dimensiones que se "
        "guardan en PostgreSQL con pgvector e índice HNSW. Abajo, la consulta en línea: el "
        "ciudadano escribe en el widget de la sede; la API en Python (FastAPI) calcula el "
        "embedding de la pregunta (1), busca los 5 fragmentos más similares por coseno (2), "
        "compone el prompt con instrucciones, contexto y pregunta (3), llama al LLM de uso general "
        "contratado en la nube con temperatura 0,2 (4) y aplica filtros de salida (5) antes de "
        "devolver la respuesta con citas por streaming. Todo queda en el registro y monitorización.",
    )
    s.rect(20, 20, 840, 170, ("#f8fafc", "#cbd5e1"), rx=12, dash="6 4")
    s.text(36, 44, "Ingesta (proceso diario)", size=15, weight="700", fill=MUTED)
    s.box(40, 64, 170, 104, ["Documentos", "procedimientos", "preguntas frecuentes", "normativa (BOE)"], BLUE)
    s.line([(210, 116), (244, 116)])
    s.box(248, 74, 170, 84, ["Extracción y troceado", "fragmentos de 500 tokens", "solape de 50"], AMBER)
    s.line([(418, 116), (452, 116)])
    s.box(456, 74, 170, 84, ["Modelo de embeddings", "vectores de 1024", "dimensiones"], VIOLET)
    s.line([(626, 116), (660, 116)])
    s.box(664, 64, 180, 104, ["Base vectorial", "PostgreSQL + pgvector", "índice HNSW", "similitud coseno"], ROSE)

    s.rect(20, 206, 840, 290, ("#ffffff", "#cbd5e1"), rx=12, dash="6 4")
    s.text(36, 230, "Consulta (en línea)", size=15, weight="700", fill=MUTED)
    s.box(40, 300, 150, 90, ["Ciudadano", "widget de chat", "en la sede"], GREEN)
    s.line([(190, 330), (240, 330)])
    s.line([(240, 360), (190, 360)])
    s.label(215, 386, "SSE", size=13)
    s.box(244, 268, 200, 150, ["Orquestador", "API REST · FastAPI", "Python 3.12", "límite: 30 peticiones/min", "por usuario"], CYAN)
    # (1)(2) hacia la base vectorial
    s.line([(444, 290), (740, 290), (740, 172)])
    s.label(596, 282, "(1) embedding de la pregunta · (2) top-k = 5", bg=False)
    # (3)(4) LLM
    s.box(520, 320, 200, 76, ["LLM de uso general", "nube del proveedor", "temperatura 0,2"], INDIGO)
    s.line([(444, 350), (516, 350)])
    s.label(480, 342, "(3) prompt", size=13, bg=False)
    s.line([(620, 396), (620, 457), (520, 457)])
    s.label(630, 440, "(4) respuesta", size=13, anchor="start", bg=False)
    s.box(350, 432, 166, 50, ["Filtros de salida (5)", "guardarraíles"], NOTE, size=13)
    s.line([(350, 457), (300, 457), (300, 422)])
    s.box(740, 320, 106, 76, ["Registro y", "monitorización", "logs · métricas"], NEUTRAL, size=13)
    s.line([(720, 358), (736, 358)], dash="4 3")
    s.text(440, 526, "Prompt (3) = instrucciones del sistema + fragmentos recuperados con su fuente + pregunta", size=13, anchor="middle", fill=MUTED)
    s.text(440, 546, "Respuesta: texto con enlaces a las fichas citadas, enviada por streaming (SSE)", size=13, anchor="middle", fill=MUTED)
    return s


# --- Supuesto 3 (II + IV): migración a la nube con videoconferencia --------------------------------


def s3_nube() -> Svg:
    s = Svg(
        880,
        600,
        "Arquitectura híbrida del servicio AULA-RED tras la migración a la nube",
        "A la izquierda, el CPD del organismo (red 10.20.0.0/16) con las salas de "
        "videoconferencia (equipos SIP y H.323), la pasarela SIP-WebRTC y el directorio activo. "
        "En el centro, un túnel VPN IPsec de sitio a sitio y la conexión a Red SARA. A la derecha, "
        "la nube pública con la VPC 10.50.0.0/16 y cuatro subredes: pública 10.50.1.0/24 "
        "(balanceador de capa 7 con terminación TLS y servidores TURN), medios 10.50.10.0/23 (SFU "
        "en grupo de autoescalado de 2 a 12 instancias), aplicación 10.50.20.0/24 (servicio de "
        "aplicaciones PaaS) y datos 10.50.30.0/24 (PostgreSQL gestionado). Fuera de la VPC, el "
        "almacenamiento de objetos para las grabaciones. Arriba, los participantes acceden desde "
        "Internet con el navegador (WebRTC). Abajo, correo y ofimática en SaaS.",
    )
    s.text(440, 32, "AULA-RED · arquitectura híbrida", size=17, weight="700", anchor="middle")
    s.box(560, 50, 290, 58, ["Internet", "participantes con navegador (WebRTC)"], NEUTRAL, size=14)
    # CPD
    s.rect(20, 130, 250, 330, ("#f8fafc", "#475569"), rx=12)
    s.text(36, 156, "CPD del organismo", size=15, weight="700")
    s.text(36, 176, "red 10.20.0.0/16", size=13, fill=MUTED)
    s.box(40, 192, 210, 70, ["Salas de videoconferencia", "equipos SIP y H.323", "cámaras PTZ · PoE"], AMBER, size=13)
    s.box(40, 278, 210, 60, ["Pasarela SIP ↔ WebRTC", "10.20.5.10"], CYAN, size=13)
    s.box(40, 354, 210, 52, ["Directorio activo", "identidades (SSO)"], BLUE, size=13)
    s.box(40, 416, 210, 34, ["Router VPN"], NEUTRAL, size=13)
    # Enlaces
    s.text(300, 404, "VPN", size=13, weight="600", anchor="middle", fill="#d97706")
    s.text(300, 421, "IPsec", size=13, weight="600", anchor="middle", fill="#d97706")
    s.box(40, 476, 210, 38, ["Red SARA"], NOTE, size=13)
    s.line([(145, 450), (145, 472)], arrow=False)
    # Nube
    s.rect(330, 130, 530, 400, ("#ffffff", "#2563eb"), rx=12)
    s.text(346, 156, "Nube pública · VPC 10.50.0.0/16", size=15, weight="700", fill="#2563eb")
    s.rect(346, 170, 498, 78, GREEN, rx=8)
    s.text(356, 190, "Subred pública 10.50.1.0/24", size=13, weight="600")
    s.box(360, 198, 220, 42, ["Balanceador L7 · TLS 443"], ("#ffffff", "#059669"), size=13)
    s.box(600, 198, 230, 42, ["Servidores TURN · 3478 / 443"], ("#ffffff", "#059669"), size=13)
    s.rect(346, 258, 240, 104, VIOLET, rx=8)
    s.text(356, 278, "Subred de medios 10.50.10.0/23", size=13, weight="600")
    s.box(360, 288, 212, 64, ["SFU (servidor de medios)", "autoescalado 2–12 inst."], ("#ffffff", "#7c3aed"), size=13)
    s.rect(604, 258, 240, 104, CYAN, rx=8)
    s.text(614, 278, "Subred de aplicación 10.50.20.0/24", size=13, weight="600")
    s.box(618, 288, 212, 64, ["Aplicación web (PaaS)", "Java · contenedores"], ("#ffffff", "#0891b2"), size=13)
    s.rect(346, 372, 498, 70, ROSE, rx=8)
    s.text(356, 392, "Subred de datos 10.50.30.0/24 (sin acceso desde Internet)", size=13, weight="600")
    s.box(480, 398, 230, 38, ["PostgreSQL gestionado (PaaS)"], ("#ffffff", "#e11d48"), size=13)
    s.box(604, 456, 240, 60, ["Almacenamiento de objetos", "grabaciones (HTTPS)"], INDIGO, size=13)
    s.box(346, 456, 240, 60, ["Pasarela VPN de la VPC", "IKEv2 · UDP 500 / 4500"], NEUTRAL, size=13)
    s.line([(715, 108), (715, 194)])
    s.line([(250, 433), (300, 433), (300, 486), (346, 486)], arrow=False, sw=2.4, color="#d97706")
    s.box(330, 544, 300, 42, ["Correo y ofimática en SaaS"], NEUTRAL, size=13)
    return s


# --- Supuesto 4 (II + IV): infraestructura para entrenar y servir un modelo de IA ------------------


def s4_infra() -> Svg:
    s = Svg(
        880,
        620,
        "Infraestructura de entrenamiento e inferencia del proyecto CLASIFICA",
        "Clúster de entrenamiento de 4 nodos con 8 GPU cada uno (80 GB de memoria HBM por GPU) "
        "unidos por una red InfiniBand NDR de 400 Gb/s con RDMA. Almacenamiento: sistema de "
        "ficheros paralelo Lustre de 500 TB en flash y almacenamiento de objetos compatible S3 "
        "(MinIO) de 2 PB para conjuntos de datos y versiones del modelo, en una red de datos "
        "Ethernet de 100 GbE. Clúster de inferencia Kubernetes de 3 nodos con 2 GPU cada uno detrás "
        "de un balanceador, al que llaman el registro electrónico y la sede desde la DMZ. Red de "
        "gestión fuera de banda de 1 GbE (BMC con IPMI y Redfish). Monitorización con Prometheus, "
        "Alertmanager y Grafana. Copias de seguridad 3-2-1: copia diaria en disco en el CPD, "
        "copia semanal en cinta LTO-9 custodiada fuera y réplica en el CPD de respaldo.",
    )
    s.text(440, 32, "CLASIFICA · infraestructura de IA", size=17, weight="700", anchor="middle")
    # Entrenamiento
    s.rect(20, 50, 420, 210, ("#f8fafc", "#7c3aed"), rx=12)
    s.text(36, 74, "Clúster de entrenamiento", size=15, weight="700", fill="#7c3aed")
    for i in range(4):
        s.box(36 + i * 100, 88, 90, 74, [f"nodo {i + 1}", "8 × GPU", "80 GB HBM"], VIOLET, size=13)
    s.box(36, 186, 390, 56, ["Conmutador InfiniBand NDR · 400 Gb/s", "RDMA entre GPU (entrenamiento distribuido)"], INDIGO, size=13)
    for i in range(4):
        s.line([(81 + i * 100, 162), (81 + i * 100, 186)], arrow=False)
    # Almacenamiento
    s.rect(460, 50, 400, 210, ("#f8fafc", "#e11d48"), rx=12)
    s.text(476, 74, "Almacenamiento", size=15, weight="700", fill="#e11d48")
    s.box(476, 88, 180, 80, ["Lustre (paralelo)", "500 TB flash", "datos de trabajo"], ROSE, size=13)
    s.box(666, 88, 180, 80, ["Objetos S3 (MinIO)", "2 PB", "datasets y modelos"], ROSE, size=13)
    s.box(476, 186, 370, 56, ["Red de datos Ethernet 100 GbE", "MTU 9000 (tramas jumbo)"], BLUE, size=13)
    s.line([(440, 214), (472, 214)], arrow=False, sw=2)
    # Inferencia
    s.rect(20, 280, 420, 180, ("#f8fafc", "#059669"), rx=12)
    s.text(36, 304, "Clúster de inferencia · Kubernetes", size=15, weight="700", fill="#059669")
    for i in range(3):
        s.box(36 + i * 132, 318, 120, 62, [f"nodo k8s {i + 1}", "2 × GPU"], GREEN, size=13)
    s.box(36, 396, 252, 48, ["Balanceador · HTTPS 443", "API /clasificar"], CYAN, size=13)
    s.box(300, 396, 124, 48, ["DMZ", "registro · sede"], NEUTRAL, size=13)
    s.line([(296, 420), (290, 420)], arrow=False)
    s.line([(230, 260), (230, 280)], sw=2)
    s.text(242, 275, "modelo aprobado", size=13, fill=MUTED)
    # Monitorización
    s.rect(460, 280, 400, 180, ("#f8fafc", "#d97706"), rx=12)
    s.text(476, 304, "Monitorización y explotación", size=15, weight="700", fill="#d97706")
    s.box(476, 318, 110, 62, ["Prometheus", "métricas"], AMBER, size=13)
    s.box(606, 318, 110, 62, ["Alertmanager", "avisos"], AMBER, size=13)
    s.box(736, 318, 110, 62, ["Grafana", "paneles"], AMBER, size=13)
    s.line([(586, 349), (602, 349)])
    s.line([(716, 349), (732, 349)])
    s.box(476, 396, 370, 48, ["Exportadores: nodos, GPU (DCGM), Kubernetes, API", "consulta cada 15 s (modelo pull)"], NEUTRAL, size=13)
    # Gestión y copias
    s.box(20, 478, 420, 70, ["Red de gestión fuera de banda · 1 GbE", "BMC de cada servidor (IPMI · Redfish)"], NEUTRAL, size=13)
    s.box(460, 478, 400, 70, ["Copias 3-2-1", "disco diario en el CPD · cinta LTO-9 semanal", "custodiada fuera · réplica en el CPD de respaldo"], NOTE, size=13)
    s.text(440, 576, "Los datos de entrenamiento son documentos del registro con datos personales (seudonimizados)", size=13, anchor="middle", fill=MUTED)
    s.text(440, 600, "Sistema de categoría MEDIA en el ENS", size=13, anchor="middle", fill=MUTED)
    return s


def s4_cuadro() -> Svg:
    s = Svg(
        880,
        456,
        "Cuadro de mando de explotación de CLASIFICA (semana 14)",
        "Ocho indicadores en tarjetas. Uso medio de GPU en entrenamiento: 87 %. Peticiones por "
        "segundo a la API de inferencia: 42 (pico 65). Latencia p95: 1,8 s, con objetivo de 2 s o "
        "menos, en verde. Tasa de errores 5xx: 0,4 %, objetivo menor del 1 %, en verde. "
        "Disponibilidad del mes: 99,82 %, con SLA del 99,5 %, en verde. Exactitud en el conjunto de "
        "validación semanal: 91,2 %, la semana 10 era 95,0 %, en ámbar. Deriva de datos (índice "
        "PSI): 0,31, umbral de alerta 0,25, en rojo. Espacio libre en Lustre: 12 %, umbral 15 %, en "
        "rojo.",
    )
    s.text(30, 36, "CLASIFICA · cuadro de mando de explotación (semana 14)", size=17, weight="700")
    s.text(850, 36, "Grafana", size=13, anchor="end", fill=MUTED)
    tiles = [
        ("Uso medio de GPU", "87 %", "entrenamiento", NEUTRAL, None),
        ("Peticiones / s", "42", "pico: 65", NEUTRAL, None),
        ("Latencia p95", "1,8 s", "objetivo ≤ 2 s", GREEN, "OK"),
        ("Errores 5xx", "0,4 %", "objetivo < 1 %", GREEN, "OK"),
        ("Disponibilidad (mes)", "99,82 %", "SLA: 99,5 %", GREEN, "OK"),
        ("Exactitud (validación)", "91,2 %", "semana 10: 95,0 %", AMBER, "VIGILAR"),
        ("Deriva de datos (PSI)", "0,31", "umbral de alerta: 0,25", ROSE, "ALERTA"),
        ("Espacio libre Lustre", "12 %", "umbral: 15 %", ROSE, "ALERTA"),
    ]
    for i, (name, value, sub, col, state) in enumerate(tiles):
        x = 30 + (i % 4) * 208
        y = 60 + (i // 4) * 180
        s.rect(x, y, 196, 160, col, rx=10)
        s.text(x + 14, y + 28, name, size=14, weight="600")
        s.text(x + 14, y + 86, value, size=34, weight="700")
        s.text(x + 14, y + 116, sub, size=13, fill=MUTED)
        if state:
            s.rect(x + 14, y + 128, 9 * len(state) + 16, 22, ("#ffffff", col[1]), rx=11)
            s.text(x + 22, y + 144, state, size=13, weight="700", fill=col[1])
    s.text(440, 436, "Verde: dentro del objetivo · Ámbar: vigilar · Rojo: alerta activa en Alertmanager", size=13, anchor="middle", fill=MUTED)
    return s


DIAGRAMS = {
    "s1-estrella": s1_estrella,
    "s1-arquitectura": s1_arquitectura,
    "s2-rag": s2_rag,
    "s3-nube": s3_nube,
    "s4-infraestructura": s4_infra,
    "s4-cuadro-mando": s4_cuadro,
}


def render_png(svg_path: Path, png_path: Path, width: int, height: int) -> None:
    chromium = find_chromium()
    if chromium is None:
        raise SystemExit("no se encuentra Chromium para generar las vistas previas PNG")
    with tempfile.TemporaryDirectory() as tmp:
        html = Path(tmp) / "v.html"
        html.write_text(
            f'<html><body style="margin:0;background:#fff"><img src="{svg_path.as_uri()}" '
            f'width="{width * 2}" height="{height * 2}"></body></html>',
            encoding="utf-8",
        )
        subprocess.run(
            [chromium, "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
             f"--screenshot={png_path}", f"--window-size={width * 2},{height * 2}",
             "--allow-file-access-from-files", html.as_uri()],
            check=True, capture_output=True, timeout=120,
        )  # fmt: skip


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="no escribe; falla si algún SVG cambiaría")
    ap.add_argument("--png", type=Path, help="directorio para vistas previas PNG (no versionadas)")
    args = ap.parse_args()
    stale = []
    for name, fn in DIAGRAMS.items():
        svg = fn()
        data = svg.render().encode("utf-8")
        check_svg(data, name)
        out = OUT_DIR / f"{name}.svg"
        if args.check:
            if not out.exists() or out.read_bytes() != data:
                stale.append(name)
            continue
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(data)
        print(f"{out.relative_to(REPO)} ({len(data) // 1024} KB)")
        if args.png:
            args.png.mkdir(parents=True, exist_ok=True)
            render_png(out, args.png / f"{name}.png", svg.w, svg.h)
    if stale:
        print("SVG desactualizados: " + ", ".join(stale), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
