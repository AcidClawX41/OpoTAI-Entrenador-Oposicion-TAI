// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
/**
 * Selector de la imagen de perfil.
 *
 * - En la app de escritorio se usa el diálogo **nativo** del sistema (comando
 *   `pick_avatar_image`): en Windows, el `<input type="file">` del WebView no abre el selector
 *   dentro de la app instalada.
 * - En el navegador (modo demo) se sigue usando el `<input type="file">`.
 */

/** Tipo MIME de una imagen raster según su firma (primeros bytes); `null` si no es una conocida. */
export function sniffImageType(bytes: Uint8Array): string | null {
  const starts = (sig: number[], offset = 0) => sig.every((b, i) => bytes[offset + i] === b);
  if (starts([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a])) return "image/png";
  if (starts([0xff, 0xd8, 0xff])) return "image/jpeg";
  if (starts([0x47, 0x49, 0x46, 0x38])) return "image/gif";
  if (starts([0x52, 0x49, 0x46, 0x46]) && starts([0x57, 0x45, 0x42, 0x50], 8)) return "image/webp";
  if (starts([0x42, 0x4d])) return "image/bmp";
  // AVIF: caja «ftyp» con la marca avif/avis.
  if (starts([0x66, 0x74, 0x79, 0x70], 4) && (starts([0x61, 0x76, 0x69, 0x66], 8) || starts([0x61, 0x76, 0x69, 0x73], 8))) return "image/avif";
  return null;
}

/** Convierte los bytes devueltos por el diálogo nativo en un `File` (o `null` si se canceló). */
export function bytesToImageFile(buffer: ArrayBuffer | Uint8Array | number[]): File | null {
  const bytes = buffer instanceof Uint8Array ? buffer : new Uint8Array(buffer as ArrayBuffer | number[]);
  if (bytes.length === 0) return null;
  const type = sniffImageType(bytes);
  if (!type) throw new Error("Ese fichero no es una imagen compatible. Elige una en PNG, JPEG, WebP, GIF, BMP o AVIF.");
  const ext = type.slice("image/".length).replace("jpeg", "jpg");
  return new File([new Uint8Array(bytes)], `avatar.${ext}`, { type });
}

/** Abre el diálogo nativo de la app de escritorio y devuelve la imagen elegida (o `null`). */
export async function pickAvatarFileNative(): Promise<File | null> {
  const { invoke } = await import("@tauri-apps/api/core");
  try {
    const result = await invoke<ArrayBuffer | number[]>("pick_avatar_image");
    return bytesToImageFile(result);
  } catch (e) {
    throw new Error(typeof e === "string" ? e : e instanceof Error ? e.message : "No se ha podido abrir la imagen.");
  }
}
