// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
import { afterEach, describe, expect, it } from "vitest";
import { allowsContextMenu, installDesktopGuards, isBrowserShortcut } from "@/lib/desktopGuards";

const k = (key: string, mods: Partial<Record<"ctrlKey" | "metaKey" | "altKey" | "shiftKey", boolean>> = {}) => ({
  key,
  ctrlKey: false,
  metaKey: false,
  altKey: false,
  shiftKey: false,
  ...mods,
});

let uninstall: (() => void) | null = null;
afterEach(() => {
  uninstall?.();
  uninstall = null;
  document.body.innerHTML = "";
});

describe("atajos y menú de navegador en la app de escritorio", () => {
  it("bloquea recargar, imprimir y atrás/adelante", () => {
    for (const e of [k("F5"), k("r", { ctrlKey: true }), k("R", { ctrlKey: true, shiftKey: true }), k("p", { ctrlKey: true }), k("r", { metaKey: true }), k("ArrowLeft", { altKey: true }), k("BrowserBack")])
      expect(isBrowserShortcut(e)).toBe(true);
  });

  it("deja pasar los atajos de la app y de edición", () => {
    for (const e of [k("Enter", { ctrlKey: true }), k("c", { ctrlKey: true }), k("v", { ctrlKey: true }), k("ArrowLeft"), k("1"), k("f"), k("r")])
      expect(isBrowserShortcut(e)).toBe(false);
  });

  it("menú contextual: solo en campos de texto o con texto seleccionado", () => {
    document.body.innerHTML = '<input id="i"><textarea id="t"></textarea><div id="d"><span id="s">hola</span></div>';
    expect(allowsContextMenu(document.getElementById("i"), "")).toBe(true);
    expect(allowsContextMenu(document.getElementById("t"), "")).toBe(true);
    expect(allowsContextMenu(document.getElementById("s"), "")).toBe(false);
    expect(allowsContextMenu(document.getElementById("s"), "hola")).toBe(true);
  });

  it("instalado: cancela F5 y el clic derecho fuera de los campos; se puede quitar", () => {
    document.body.innerHTML = '<div id="d">texto</div><input id="i">';
    uninstall = installDesktopGuards(document);
    const f5 = new KeyboardEvent("keydown", { key: "F5", cancelable: true, bubbles: true });
    document.body.dispatchEvent(f5);
    expect(f5.defaultPrevented).toBe(true);
    const enter = new KeyboardEvent("keydown", { key: "Enter", ctrlKey: true, cancelable: true, bubbles: true });
    document.body.dispatchEvent(enter);
    expect(enter.defaultPrevented).toBe(false);
    const menuDiv = new MouseEvent("contextmenu", { cancelable: true, bubbles: true });
    document.getElementById("d")!.dispatchEvent(menuDiv);
    expect(menuDiv.defaultPrevented).toBe(true);
    const menuInput = new MouseEvent("contextmenu", { cancelable: true, bubbles: true });
    document.getElementById("i")!.dispatchEvent(menuInput);
    expect(menuInput.defaultPrevented).toBe(false);
    uninstall();
    uninstall = null;
    const again = new KeyboardEvent("keydown", { key: "F5", cancelable: true, bubbles: true });
    document.body.dispatchEvent(again);
    expect(again.defaultPrevented).toBe(false);
  });
});
