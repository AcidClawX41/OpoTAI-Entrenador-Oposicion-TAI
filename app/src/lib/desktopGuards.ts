// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
/**
 * Comportamientos de navegador que no tienen sentido dentro de la app de escritorio.
 *
 * El WebView (WebView2 en Windows, WebKitGTK en Linux, WKWebView en macOS) conserva atajos y
 * menús de un navegador: F5 o Ctrl+R recargan la interfaz (en mitad de un examen),
 * Ctrl+P abre la impresión de la página y el clic derecho muestra «Atrás», «Actualizar» o
 * «Guardar como». En la app se desactivan; en el navegador (modo demo) no se toca nada.
 *
 * Se mantienen el menú contextual de los campos de texto y del texto seleccionado (copiar y
 * pegar) y el resto de atajos.
 */

/** ¿Es un atajo del navegador que se bloquea en la app (recargar, imprimir, atrás/adelante)? */
export function isBrowserShortcut(e: Pick<KeyboardEvent, "key" | "ctrlKey" | "metaKey" | "altKey" | "shiftKey">): boolean {
  const mod = e.ctrlKey || e.metaKey;
  const key = e.key.length === 1 ? e.key.toLowerCase() : e.key;
  if (key === "F5" || key === "BrowserRefresh" || key === "BrowserBack" || key === "BrowserForward") return true;
  if (mod && !e.altKey && (key === "r" || key === "p")) return true;
  if (e.altKey && !mod && (key === "ArrowLeft" || key === "ArrowRight")) return true;
  return false;
}

/** ¿Se deja el menú contextual del sistema? Solo en campos de texto o con texto seleccionado. */
export function allowsContextMenu(target: EventTarget | null, selection: string): boolean {
  if (selection.trim().length > 0) return true;
  const el = target instanceof Element ? target : null;
  if (!el) return false;
  return el.closest('input, textarea, [contenteditable=""], [contenteditable="true"]') !== null;
}

/** Instala los bloqueos (solo en la app de escritorio). Devuelve la función que los quita. */
export function installDesktopGuards(doc: Document = document): () => void {
  const onKey = (e: KeyboardEvent) => {
    if (isBrowserShortcut(e)) e.preventDefault();
  };
  const onContextMenu = (e: MouseEvent) => {
    const selection = doc.getSelection()?.toString() ?? "";
    if (!allowsContextMenu(e.target, selection)) e.preventDefault();
  };
  doc.addEventListener("keydown", onKey, true);
  doc.addEventListener("contextmenu", onContextMenu);
  return () => {
    doc.removeEventListener("keydown", onKey, true);
    doc.removeEventListener("contextmenu", onContextMenu);
  };
}
