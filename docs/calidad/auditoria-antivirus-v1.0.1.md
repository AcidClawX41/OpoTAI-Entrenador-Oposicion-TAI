# Auditoría antivirus de OpoTAI v1.0.1 (Windows)

Fecha: 21/12/2026 · Alcance: los tres binarios de Windows de la release `v1.0.1`.

## Conclusión

**No hay amenaza real: son falsos positivos.** Los binarios son los que generó GitHub Actions a partir del código público. En el arranque solo hacen lo propio de una aplicación Tauri con WebView2. Las detecciones se deben a dos cosas:

1. El texto de estudio que va **incrustado en el ejecutable**, que coincide por casualidad con firmas de *ransomware* y de *stealers*.
2. La **falta de firma digital y de reputación** de un ejecutable nuevo, unida a un instalador NSIS que ejecuta en silencio el instalador de WebView2.

## Binarios analizados

| Archivo | SHA-256 | VirusTotal |
|---|---|---|
| `OpoTAI_1.0.1_x64-setup.exe` (NSIS) | `28b64f03bb34c1feaf3f8b4c5377eef3acbdddb1ba1438046ddc0df6808e9c81` | 17/73 motores (análisis del 05/12/2026) |
| `opotai_windows_x64.exe` (portable) | `7790814efa1e2deb13128a2664fe558496e7bb3f6ce07a248b059105381d635f` | 13/73 (análisis del 13/12/2026) |
| `OpoTAI_1.0.1_x64_en-US.msi` | `0ffcb9a1f1acbf1687729e800871743497ebcf5c9b1c4ae9c3903a2a7e9e2217` | sin enviar (ClamAV local: detectado) |

### Procedencia de los binarios

- Los **subió `github-actions[bot]`** el 18/10/2026, entre las 20:27 y las 20:29 UTC, en el *workflow* de release.
- El **SHA-256 publicado por GitHub** de cada recurso coincide con el de los archivos descargados.
- **Ninguno tiene firma Authenticode** (tamaño de la entrada de seguridad del PE: 0).

## Detecciones y su causa

### 1. ClamAV `Win.Ransomware.Solaso-9822491-0`: causa exacta confirmada

La firma está en `daily.cvd`:

```text
Win.Ransomware.Solaso-9822491-0;Engine:81-255,Target:1;(0|1)&2&3&4;
  "solaso" | "ENCRIPTAR" ; "/Documents/" ; "/Desktop/" ; "/Downloads/"
  (sin distinguir mayúsculas, palabra completa, ASCII y UTF-16)
```

El ejecutable contiene todas esas cadenas, y todas salen de los datos de estudio que se incrustan con `include_dir!`:

- **`Encriptar`** aparece una vez, en una opción de respuesta del examen oficial `tai-pi-2025`: «Encriptar el contenido de los correos electrónicos…».
- **`/Documents/`, `/desktop/` y `/downloads/`** aparecen dentro de URL de las fuentes de la teoría. Por ejemplo:
  - `lamoncloa.gob.es/.../Documents/...`
  - `learn.microsoft.com/.../manufacture/desktop/...`
  - `python.org/downloads/`
  - `assets.nagios.com/downloads/...`

**Prueba controlada:** sobre una copia del ejecutable se cambió un solo byte de «Encriptar» y se volvió a analizar solo con esta firma.

- El original da `FOUND`.
- La copia modificada da `OK`.

La firma depende únicamente de ese texto de estudio. No existe código malicioso.

### 2. Motor Bitdefender y sus OEM (7 detecciones con un solo motor)

ALYac, Arcabit, BitDefender, Emsisoft, GData, MicroWorld-eScan y VIPRE dan `QD:Trojan.GenericKDQ.BC97B29C8B`.

- Es la **misma firma genérica en el instalador y en el portable**: Bitdefender desempaqueta el NSIS y detecta el `opotai.exe` de dentro.
- Es una detección genérica sin regla pública. Lo más probable es el mismo patrón: un ejecutable sin firma, sin reputación y con 12,5 MB de `.rdata`, que es texto, entre él mucho vocabulario de seguridad (*ransomware*, *keylogger*, cifrado, contraseñas…).

### 3. Detecciones heurísticas, por aprendizaje automático o por reputación

| Motor | Resultado | Lectura |
|---|---|---|
| Microsoft | `Trojan:Win32/Yomal!rfn` (solo el instalador) | `!rfn` es heurística o reputación. El portable no lo detecta |
| Trend Micro | `TROJAN.WIN32.YOMAL.USBLKS26` (solo el instalador) | La misma familia heurística |
| Sophos | `Mal/Generic-S` | Genérica |
| Trellix | `Artemis!…` | Reputación en la nube |
| DeepInstinct, APEX, Trapmine, Elastic | *ML*, «malicious» | Aprendizaje automático |
| Rising, Huorong | `Spyware.Stealer`, `TrojanSpy/Stealer` | Heurística de *stealer* |
| CTX | `exe.trojan.generic` | Genérica |

### 4. Comportamiento en el entorno aislado (*sandbox*) de VirusTotal

- **Zenbox:** **CLEAN** (99 %) en los dos binarios. **Yomi Hunter:** «malicious» solo en el instalador.
- **Instalador:**
  - extrae los *plugins* de NSIS (`System.dll`, `nsDialogs.dll`, `nsis_tauri_utils.dll`);
  - instala `opotai.exe` y `uninstall.exe` en `%LOCALAPPDATA%\OpoTAI`, crea el acceso directo y la clave de desinstalación en HKCU;
  - **ejecuta en silencio `MicrosoftEdgeWebview2Setup.exe /silent /install`** (`webviewInstallMode: embedBootstrapper, silent: true`). Lanzar en silencio un ejecutable incrustado es un patrón típico de *dropper*.
- **Aplicación:**
  - arranca `msedgewebview2.exe` con su carpeta de datos `%LOCALAPPDATA%\com.ericvallsgramunt.opotai\EBWebView` y escribe su registro `logs\opotai.log`;
  - solo resuelve dominios de Microsoft, Akamai y DigiCert, que son de WebView2 y de Windows;
  - **no envía datos ni contacta con servidores desconocidos.**
- **Etiquetas como `detect-debug-environment`, `checks-network-adapters` o `T1083`:** corresponden a llamadas normales de Rust, WebView2 o Windows: `OutputDebugString`, `SetUnhandledExceptionFilter`, consultas de memoria o configuración regional y `GetAsyncKeyState`, que usa el gestor de ventanas de tao/wry.
  - **No hay** `CreateRemoteThread`, `WriteProcessMemory`, `CryptUnprotectData`, *hooks* de teclado ni descargas.
  - El aviso `static_pe_pdbpath` indica que el PE guarda la ruta del PDB del ejecutor de CI.

## Dependencias

### Rust (`cargo audit`)

Ninguna dependencia es maliciosa ni explica las detecciones. Sí hay avisos de mantenimiento, que se corrigen en la 2.0:

- **Corregidos en la 2.0 con `cargo update`, compatible a nivel semver:**
  - `serde_json` 1.0.152 → 1.0.157: RUSTSEC-2026-0649, -0650 y -0659.
  - `cookie` 0.18.2 → 0.18.4: RUSTSEC-2026-0594.
  - `url` 2.5.8 → 2.5.9: RUSTSEC-2026-0592.
  - Versiones retiradas (*yanked*): `serde` 1.0.229 → 1.0.230, `pin-project-lite` → 0.2.19 y `async-executor` → 1.14.1.
- **Pendientes, porque dependen de que se actualicen las librerías de las que vienen:**
  - `libsqlite3-sys` 0.38 (RUSTSEC-2026-0459). Requiere pasar a `rusqlite` con `libsqlite3-sys` ≥ 0.39.
  - `quick-xml` 0.38 (RUSTSEC-2026-0194 y -0195). Es una dependencia de las herramientas de empaquetado y del *plist*.
  - `time` 0.3.45 (RUSTSEC-2026-0009). La versión corregida exige una versión de Rust superior a la MSRV 1.85 del proyecto.

La aplicación no procesa XML ni JSON de terceros en tiempo de ejecución: todos sus datos van incrustados y validados. Por eso el riesgo práctico de estos avisos es bajo.

### Frontend (`pnpm audit --prod`)

- **`react-router` < 7.18.5:** GHSA-qhgm-jj2j-75wj y GHSA-2rq8-3rm6-2w8f.
- **Afectan al renderizado en servidor (SSR) y al deserializador `turbo-stream` del *framework mode*.** OpoTAI es una SPA del lado del cliente con `RouterProvider`, así que no es explotable aquí. Aun así, se actualiza a ≥ 7.18.5 en la 2.0.

## Qué se corrige (causas legítimas, sin evasión)

| # | Medida | Efecto esperado | Estado |
|---|---|---|---|
| 1 | **Firmar con Authenticode** los `.exe` y el `.msi`: SignPath Foundation, gratuito para código abierto, o un certificado propio | Es la medida más eficaz contra las detecciones por reputación o ML (Microsoft `!rfn`, Trellix Artemis, APEX, DeepInstinct, Trapmine) y contra SmartScreen | Lo decide y lo solicita el autor |
| 2 | **Avisar del falso positivo** a cada fabricante (lista abajo) | Elimina las firmas concretas (ClamAV, Bitdefender y sus OEM, Trend Micro, Microsoft…) | Textos preparados. Lo envía el autor |
| 3 | **Actualizar las dependencias** con avisos | Higiene de seguridad | Hecho en la 2.0 (parcialmente, ver arriba) |
| 4 | **Sacar los datos de estudio del ejecutable:** distribuirlos como archivos de recursos del instalador (`bundle.resources`) en lugar de `include_dir!` | El `.exe` deja de contener 12,5 MB de texto sobre seguridad informática. Los datos siguen siendo legibles y analizables (no se ocultan ni se cifran) | Descartado por ahora: obligaría a cambiar el portable a `.zip` |
| 5 | **No ejecutar en silencio el instalador de WebView2:** `silent: false`, o `downloadBootstrapper`/`skip` con aviso | Quita el patrón de *dropper* del instalador NSIS | **Hecho en la 2.0** (`silent: false`) |
| 6 | **Eliminar la ruta del PDB** del PE (`/PDBALTPATH:%_PDB%`) | Quita la ruta del ejecutor de CI. Efecto menor | Propuesta: hay que probarlo en una compilación de Windows |

**Se descarta** comprimir, cifrar u ofuscar los datos o el ejecutable para que los antivirus no los lean. Eso sería evasión. Además, empaquetadores como UPX empeoran la detección.

## Avisos de falso positivo a los fabricantes

La lista oficial de contactos de cada motor está en <https://docs.virustotal.com/docs/false-positive-contacts>.

| Fabricante (motores) | Dónde enviarlo |
|---|---|
| Cisco Talos (ClamAV) | <https://www.clamav.net/reports/fp> |
| Bitdefender (y sus OEM: ALYac, Arcabit, Emsisoft, GData, eScan, VIPRE) | <https://www.bitdefender.com/submit/> → «False Positive» |
| Microsoft | <https://www.microsoft.com/en-us/wdsi/filesubmission> → «Software developer» |
| Trend Micro | Formulario de reevaluación de detecciones de Trend Micro, según la lista de VirusTotal |
| Sophos | <https://support.sophos.com/support/s/filesubmission> |
| Trellix, Rising, Huorong, Elastic, DeepInstinct, Trapmine, CTX, APEX | Según la lista de VirusTotal |

**Texto tipo, en inglés:**

> False positive report — OpoTAI 1.0.1 (open-source study app for the Spanish civil-service exam TAI, GPL-3.0).
> Source code: https://github.com/AcidClawX41/OpoTAI-Entrenador-Oposicion-TAI · Built by GitHub Actions; release asset digests published by GitHub.
> SHA-256: <hash>. Detection: <name>.
> The binary is a Tauri (Rust + WebView2) desktop app that embeds study material (exam questions and theory text in Spanish, including URLs and IT-security vocabulary). Your signature matches that embedded text (e.g. the word “Encriptar” and URLs containing /Documents/, /desktop/, /downloads/), not executable behaviour. Sandbox analysis shows no network activity beyond Microsoft WebView2 endpoints. Please review and remove the detection.

## Notas de seguridad del propio proceso

- La clave de la API de VirusTotal **no está** en el repositorio, en el código ni en los registros. El *proxy* del entorno de trabajo la inyecta en las peticiones.
- **Solo se han consultado hashes** (como máximo 4 peticiones por minuto). No se ha subido ningún ejecutable a VirusTotal sin el permiso del autor.
