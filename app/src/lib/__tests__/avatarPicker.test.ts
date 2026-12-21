// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
import { describe, expect, it } from "vitest";
import { bytesToImageFile, sniffImageType } from "@/lib/avatarPicker";

const bytes = (...b: number[]) => new Uint8Array([...b, ...new Array(16).fill(0)]);
const ascii = (s: string) => [...s].map((c) => c.charCodeAt(0));

describe("selector nativo de la imagen de perfil", () => {
  it("reconoce los formatos raster por su firma", () => {
    expect(sniffImageType(bytes(0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a))).toBe("image/png");
    expect(sniffImageType(bytes(0xff, 0xd8, 0xff, 0xe0))).toBe("image/jpeg");
    expect(sniffImageType(bytes(...ascii("GIF89a")))).toBe("image/gif");
    expect(sniffImageType(bytes(...ascii("RIFF"), 0, 0, 0, 0, ...ascii("WEBP")))).toBe("image/webp");
    expect(sniffImageType(bytes(...ascii("BM")))).toBe("image/bmp");
    expect(sniffImageType(bytes(0, 0, 0, 0x20, ...ascii("ftypavif")))).toBe("image/avif");
  });

  it("rechaza lo que no es una imagen compatible (SVG, texto…)", () => {
    expect(sniffImageType(new Uint8Array(ascii("<svg xmlns")))).toBeNull();
    expect(() => bytesToImageFile(new Uint8Array(ascii("hola, esto no es una imagen")))).toThrow(/no es una imagen/);
  });

  it("cancelar el diálogo (bytes vacíos) no elige nada", () => {
    expect(bytesToImageFile(new ArrayBuffer(0))).toBeNull();
    expect(bytesToImageFile([])).toBeNull();
  });

  it("devuelve un File con el tipo detectado, desde ArrayBuffer o lista de bytes", () => {
    const png = bytes(0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a);
    const file = bytesToImageFile(png.buffer)!;
    expect(file.type).toBe("image/png");
    expect(file.name).toBe("avatar.png");
    expect(file.size).toBe(png.length);
    expect(bytesToImageFile([...bytes(0xff, 0xd8, 0xff)])!.name).toBe("avatar.jpg");
  });
});
