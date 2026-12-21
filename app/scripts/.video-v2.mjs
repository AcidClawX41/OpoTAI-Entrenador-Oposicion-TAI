#!/usr/bin/env node
// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
/**
 * OpoTAI 2.0 · GIF y MP4 de demostración de las funciones nuevas (README y release).
 *
 * Graba con `recordVideo` de Playwright (1440×900) en modo demo (navegador + backend
 * simulado), con un cursor dibujado en la página, movimientos suaves y pausas, y
 * convierte con ffmpeg a GIF (960 px, paleta por escena) y MP4 (H.264, 1440×900).
 *
 * Uso (con `pnpm exec vite --port 5320 --strictPort` arrancado en app/):
 *   node scripts/.video-v2.mjs [--out ../docs/video] [--base http://localhost:5320]
 *                              [--only simulacro,plaza,teoria,supuestos,tema,ingles] [--fps 14] [--width 960]
 *                              [--debug DIR]   (capturas PNG en cada pausa, para revisar)
 *
 * Perfil de demostración: los «datos de ejemplo» del modo demo (perfil «Alex»).
 */
import { chromium } from "playwright-core";
import { execFileSync } from "node:child_process";
import { mkdirSync, mkdtempSync, rmSync, statSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const args = Object.fromEntries(
  process.argv.slice(2).reduce((acc, cur, i, all) => {
    if (cur.startsWith("--")) acc.push([cur.slice(2), all[i + 1] && !all[i + 1].startsWith("--") ? all[i + 1] : "1"]);
    return acc;
  }, []),
);
const BASE = args.base ?? "http://localhost:5320";
const OUT = resolve(args.out ?? resolve(here, "../../docs/video"));
const ONLY = args.only ? new Set(args.only.split(",")) : null;
const FPS = 13;
const GIF_W = Number(args.width ?? 960);
const DEBUG = args.debug ? resolve(args.debug) : null;
const EXE = process.env.CHROME_PATH ?? "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome";
const FFMPEG = process.env.FFMPEG ?? "/usr/bin/ffmpeg";
const W = 1440;
const H = 900;
const WORK = mkdtempSync(join(tmpdir(), "opotai-video-"));
mkdirSync(OUT, { recursive: true });
if (DEBUG) mkdirSync(DEBUG, { recursive: true });

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const browser = await chromium.launch({ executablePath: EXE, args: ["--disable-gpu", "--font-render-hinting=none"] });

// ───────────────────────────── Cursor dibujado ─────────────────────────────
// Las capturas de vídeo de Chromium no incluyen el puntero: se dibuja uno en la página
// (flecha blanca con sombra) que sigue a los eventos del ratón y marca los clics.
const CURSOR_SCRIPT = () => {
  const install = () => {
    if (document.getElementById("__demo-cursor")) return;
    const style = document.createElement("style");
    style.textContent = `
      #__demo-cursor{position:fixed;left:0;top:0;z-index:2147483647;pointer-events:none;will-change:transform;filter:drop-shadow(0 2px 3px rgba(0,0,0,.55))}
      #__demo-cursor svg{display:block;transition:transform .12s ease}
      #__demo-cursor.down svg{transform:scale(.86)}
      .__demo-ripple{position:fixed;z-index:2147483646;pointer-events:none;width:34px;height:34px;margin:-17px 0 0 -17px;border-radius:50%;
        border:2px solid rgba(167,139,250,.95);background:rgba(139,92,246,.25);animation:__demo-r .55s ease-out forwards}
      @keyframes __demo-r{from{transform:scale(.3);opacity:1}to{transform:scale(1.5);opacity:0}}`;
    document.documentElement.appendChild(style);
    const c = document.createElement("div");
    c.id = "__demo-cursor";
    c.innerHTML =
      '<svg width="24" height="24" viewBox="0 0 24 24"><path d="M5 2.5v17.2l4.4-4.2 2.9 6.6 2.9-1.3-2.9-6.5h6.1z" fill="#fff" stroke="#111" stroke-width="1.5" stroke-linejoin="round"/></svg>';
    document.documentElement.appendChild(c);
    let pos = [W0, H0];
    try {
      pos = JSON.parse(sessionStorage.getItem("__demo-cursor") || "null") ?? pos;
    } catch {}
    const place = (x, y) => {
      c.style.transform = `translate(${x - 5}px, ${y - 2}px)`;
    };
    place(pos[0], pos[1]);
    addEventListener(
      "mousemove",
      (e) => {
        place(e.clientX, e.clientY);
        try {
          sessionStorage.setItem("__demo-cursor", JSON.stringify([e.clientX, e.clientY]));
        } catch {}
      },
      true,
    );
    addEventListener(
      "mousedown",
      (e) => {
        c.classList.add("down");
        const r = document.createElement("div");
        r.className = "__demo-ripple";
        r.style.left = `${e.clientX}px`;
        r.style.top = `${e.clientY}px`;
        document.documentElement.appendChild(r);
        setTimeout(() => r.remove(), 600);
      },
      true,
    );
    addEventListener("mouseup", () => c.classList.remove("down"), true);
  };
  const W0 = Math.round(innerWidth * 0.62);
  const H0 = Math.round(innerHeight * 0.55);
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", install);
  else install();
};

// ───────────────────────────── Utilidades ─────────────────────────────

/** Entra con el perfil «Alex» (el perfil activo vive en la sesión del navegador). */
async function enter(page, hash = "/inicio") {
  await go(page, "/perfiles", 800);
  await page.getByRole("button", { name: /^Alex/ }).first().click();
  await page.waitForURL(/#\/(sorteo|inicio)/, { timeout: 20000 });
  await sleep(600);
  const later = page.getByRole("button", { name: /ahora no/i });
  if (await later.count()) await later.click();
  if (hash !== "/inicio") await go(page, hash, 900);
  await page.mouse.move(W * 0.62, H * 0.55);
  page.__cur = { x: W * 0.62, y: H * 0.55 };
  await sleep(900);
}

async function go(page, hash, wait = 900) {
  await page.goto(`${BASE}/#${hash}`);
  await page.waitForLoadState("networkidle").catch(() => undefined);
  await sleep(wait);
}

let dbgN = 0;
async function snap(page, label) {
  if (!DEBUG) return;
  dbgN += 1;
  const shot = () => page.screenshot({ path: join(DEBUG, `${String(dbgN).padStart(3, "0")}-${label}.png`) });
  if (page.__cut) await page.__cut(shot);
  else await shot();
}

/** Pausa «de lectura» (y captura de depuración). */
async function hold(page, ms, label = "pausa") {
  if (process.env.VIDEO_TRACE && page.__clock) console.log(`    ${page.__clock().toFixed(2)} s · ${label}`);
  await snap(page, label);
  await sleep(ms);
}

const ease = (t) => (t < 0.5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2);

async function moveTo(page, x, y, ms) {
  const cur = page.__cur ?? { x: W * 0.62, y: H * 0.55 };
  const dx = x - cur.x;
  const dy = y - cur.y;
  const dist = Math.hypot(dx, dy);
  const dur = ms ?? Math.min(650, Math.max(240, dist * 0.55));
  const steps = Math.max(6, Math.round(dur / 18));
  for (let i = 1; i <= steps; i++) {
    const e = ease(i / steps);
    await page.mouse.move(cur.x + dx * e, cur.y + dy * e);
    await sleep(dur / steps);
  }
  page.__cur = { x, y };
}

async function center(loc) {
  const b = await loc.boundingBox();
  if (!b) throw new Error("Elemento sin caja visible");
  return { x: b.x + b.width / 2, y: b.y + b.height / 2, b };
}

async function hover(page, loc, { dx = 0, dy = 0, ms } = {}) {
  const { x, y } = await center(loc);
  await moveTo(page, x + dx, y + dy, ms);
}

async function click(page, loc, { pause = 160, after = 300, dx = 0, dy = 0 } = {}) {
  await hover(page, loc, { dx, dy });
  await sleep(pause);
  await page.mouse.down();
  await sleep(90);
  await page.mouse.up();
  await sleep(after);
}

/** Desplaza con suavidad el contenedor con scroll de `loc` hasta dejarlo arriba (o centrado). */
async function scrollTo(page, loc, { offset = 80, block = "start", ms = 1100 } = {}) {
  const handle = await loc.elementHandle();
  await page.evaluate(
    async ([el, off, dur, blk]) => {
      let sc = el.parentElement;
      while (sc && !(sc.scrollHeight > sc.clientHeight + 2 && /(auto|scroll)/.test(getComputedStyle(sc).overflowY))) sc = sc.parentElement;
      const scroller = sc ?? document.scrollingElement;
      const box = sc ? sc.getBoundingClientRect() : { top: 0, height: innerHeight };
      const r = el.getBoundingClientRect();
      const delta = blk === "center" ? r.top - box.top - (box.height - r.height) / 2 : r.top - box.top - off;
      const start = scroller.scrollTop;
      const target = Math.max(0, Math.min(scroller.scrollHeight - scroller.clientHeight, start + delta));
      const e = (t) => (t < 0.5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2);
      await new Promise((res) => {
        const t0 = performance.now();
        const step = (now) => {
          const t = Math.min(1, (now - t0) / dur);
          scroller.scrollTop = start + (target - start) * e(t);
          if (t < 1) requestAnimationFrame(step);
          else res();
        };
        requestAnimationFrame(step);
      });
    },
    [handle, offset, ms, block],
  );
  await sleep(150);
}

/** Desplaza `px` píxeles el contenedor con scroll que hay bajo el punto (x, y). */
async function scrollBy(page, px, { x = W * 0.6, y = H * 0.5, ms = 1000 } = {}) {
  await page.evaluate(
    async ([px, x, y, dur]) => {
      let sc = document.elementFromPoint(x, y);
      while (sc && !(sc.scrollHeight > sc.clientHeight + 2 && /(auto|scroll)/.test(getComputedStyle(sc).overflowY))) sc = sc.parentElement;
      const scroller = sc ?? document.scrollingElement;
      const start = scroller.scrollTop;
      const target = Math.max(0, Math.min(scroller.scrollHeight - scroller.clientHeight, start + px));
      const e = (t) => (t < 0.5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2);
      await new Promise((res) => {
        const t0 = performance.now();
        const step = (now) => {
          const t = Math.min(1, (now - t0) / dur);
          scroller.scrollTop = start + (target - start) * e(t);
          if (t < 1) requestAnimationFrame(step);
          else res();
        };
        requestAnimationFrame(step);
      });
    },
    [px, x, y, ms],
  );
  await sleep(150);
}

/** Escribe en un campo numérico como lo haría una persona (selecciona y teclea). */
async function typeInto(page, loc, value) {
  await click(page, loc, { pause: 180, after: 120 });
  await page.keyboard.press("Control+A");
  await sleep(120);
  await page.keyboard.type(String(value), { delay: 140 });
  await sleep(250);
}

/** Motor del backend simulado (el mismo módulo que usa la app en el navegador). */
const ENGINE = "const m = await import('/src/api/mock/index.ts'); const e = await m.getMockEngine();";

// ───────────────────────────── Datos de demostración ─────────────────────────────

/**
 * Siembra los «datos de ejemplo» (perfil Alex), tema oscuro y un Simulacro 2027 ya
 * entregado (para que Estadísticas muestre el acierto experimental aparte).
 * Devuelve el storageState para las grabaciones.
 */
async function prepareState() {
  const context = await browser.newContext({ viewport: { width: W, height: H }, colorScheme: "dark", locale: "es-ES", timezoneId: "Europe/Madrid" });
  const page = await context.newPage();
  page.on("pageerror", (e) => console.error("  [pageerror]", e.message));
  await go(page, "/perfiles", 800);
  await page.getByRole("button", { name: /datos de ejemplo/i }).click();
  await page.waitForURL(/#\/(sorteo|inicio)/, { timeout: 20000 });
  await sleep(800);
  const later = page.getByRole("button", { name: /ahora no/i });
  if (await later.count()) await later.click();
  await sleep(500);
  await go(page, "/ajustes", 900);
  await page.getByRole("radio", { name: /^oscuro/i }).first().click();
  await sleep(400);
  const info = await page.evaluate(`(async () => { ${ENGINE}
    const p = e.listProfiles().find((x) => x.name === "Alex") ?? e.listProfiles()[0];
    let s = 2027;
    const rnd = () => ((s = (s * 1103515245 + 12345) % 2147483648) / 2147483648);
    const paper = e.startExam(p.id, { type: "simulacro_2027", feedback: "end", timed: true, seed: 11 });
    const caseSec = paper.sections.find((x) => x.kind === "case");
    const answers = [];
    for (const sec of paper.sections) {
      if (sec.kind === "case" && sec.id !== caseSec.id) continue;
      for (const q of sec.questions) {
        const ok = e.registry.get(q.id).question.answer;
        const r = rnd();
        const choice = r < 0.62 ? ok : r < 0.86 ? ["A", "B", "C", "D"].find((l) => l !== ok) : null;
        answers.push({ question_id: q.id, choice, flagged: false });
      }
    }
    e.submitExam({ attempt_id: paper.attempt_id, answers, chosen_case: caseSec.id, elapsed_seconds: 6420 });
    return { profile: p.name, answers: answers.length };
  })()`);
  console.log("  datos de ejemplo:", JSON.stringify(info));
  const state = await context.storageState();
  await context.close();
  return state;
}

// ───────────────────────────── Grabación ─────────────────────────────

/**
 * Graba una escena. Además de `recordVideo` (copia de referencia en WebM), se guardan los
 * fotogramas sin pérdida del screencast de Chromium con su marca de tiempo: el WebM de
 * Playwright va a 1 Mbit/s en VP8 y su ruido entre fotogramas hace que los GIF pesen 7-8 veces más.
 * `page.__cut(fn)` ejecuta `fn` fuera de cámara (ese tramo se recorta del vídeo final).
 */
async function record(name, state, scene, speed = 1) {
  const dir = join(WORK, name);
  mkdirSync(dir, { recursive: true });
  const context = await browser.newContext({
    viewport: { width: W, height: H },
    deviceScaleFactor: 1,
    colorScheme: "dark",
    locale: "es-ES",
    timezoneId: "Europe/Madrid",
    storageState: state,
  });
  await context.addInitScript(CURSOR_SCRIPT);
  const page = await context.newPage();
  page.on("pageerror", (e) => console.error(`  [${name} pageerror]`, e.message));
  page.on("console", (m) => {
    if (m.type() === "error") console.error(`  [${name} console]`, m.text().slice(0, 200));
  });
  const frames = [];
  const cdp = await context.newCDPSession(page);
  cdp.on("Page.screencastFrame", (f) => {
    frames.push({ ts: f.metadata.timestamp, data: f.data });
    cdp.send("Page.screencastFrameAck", { sessionId: f.sessionId }).catch(() => undefined);
  });
  await cdp.send("Page.startScreencast", { format: "png", maxWidth: W, maxHeight: H, everyNthFrame: 1 });
  const now = () => Date.now() / 1000;
  const marks = {};
  const cuts = [];
  const mark = (k) => {
    marks[k] = now();
  };
  page.__clock = () => {
    const t = now();
    if (!marks.start) return 0;
    return t - marks.start - cuts.reduce((acc, [a, b]) => acc + Math.max(0, b - Math.max(a, marks.start)), 0);
  };
  page.__cut = async (fn) => {
    const from = now();
    try {
      return await fn();
    } finally {
      cuts.push([from, now()]);
    }
  };
  try {
    await scene(page, mark);
  } catch (error) {
    await snap(page, "error");
    await context.close();
    throw error;
  }
  mark("end");
  await sleep(250);
  await cdp.send("Page.stopScreencast").catch(() => undefined);
  await context.close();
  // Tiempo de salida: el de reloj menos los tramos recortados y lo anterior a «start».
  const start = marks.start ?? frames[0].ts;
  const out = (t) => {
    let x = Math.min(Math.max(t, start), marks.end) - start;
    for (const [a, b] of cuts) {
      const lo = Math.max(a, start);
      const hi = Math.min(b, t, marks.end);
      if (hi > lo) x -= hi - lo;
    }
    return x;
  };
  frames.sort((p, q) => p.ts - q.ts);
  const lines = ["ffconcat version 1.0"];
  let last = null;
  let total = 0;
  for (let i = 0; i < frames.length; i++) {
    const t1 = out(frames[i].ts);
    const t2 = i + 1 < frames.length ? out(frames[i + 1].ts) : out(marks.end);
    const d = (t2 - t1) / speed;
    if (d <= 0.0005) continue;
    const file = join(dir, `f${String(i).padStart(5, "0")}.png`);
    writeFileSync(file, Buffer.from(frames[i].data, "base64"));
    lines.push(`file '${file}'`, `duration ${d.toFixed(4)}`);
    last = file;
    total += d;
  }
  if (last) lines.push(`file '${last}'`);
  const list = join(dir, "frames.ffconcat");
  writeFileSync(list, lines.join("\n") + "\n");
  console.log(`  ${name}: ${frames.length} fotogramas · duración ${total.toFixed(2)} s (×${speed}) · recortes ${cuts.length}`);
  return { list, dur: total };
}

function convert(name, { list, dur }, fps = FPS) {
  const gif = join(OUT, `${name}.gif`);
  const mp4 = join(OUT, `${name}.mp4`);
  const t = dur.toFixed(2);
  const input = ["-f", "concat", "-safe", "0", "-i", list, "-t", t];
  execFileSync(FFMPEG, [
    "-v", "error", "-y", ...input,
    "-vf", `fps=${fps},scale=${GIF_W}:-1:flags=lanczos,split[a][b];[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle`,
    "-loop", "0", gif,
  ]);
  execFileSync(FFMPEG, [
    "-v", "error", "-y", ...input,
    "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", mp4,
  ]);
  const mb = (p) => (statSync(p).size / 1048576).toFixed(2);
  console.log(`✓ ${name}.gif ${mb(gif)} MB · ${name}.mp4 ${mb(mp4)} MB · ${t} s`);
}

// ───────────────────────────── Escenas ─────────────────────────────

const nav = (page, name) => page.locator("aside, nav").getByRole("link", { name }).first();

/** 1 · Simulacro 2027 (aprendizaje): fallo, acierto con «Opción por opción» y 2.ª parte con el supuesto ARIA. */
async function sceneSimulacro(page, mark) {
  await enter(page);
  // El sorteo de supuestos es aleatorio: para la demo se repite hasta ofrecer el de ARIA (II + III)
  // y que las dos primeras preguntas sean experimentales.
  await page.evaluate(`(async () => { ${ENGINE}
    const orig = e.startExam.bind(e);
    e.startExam = (pid, spec) => {
      let paper = null;
      for (let k = 0; k < 400; k++) {
        paper = orig(pid, spec);
        if (spec.type !== "simulacro_2027") return paper;
        const theory = paper.sections.filter((s) => s.kind === "theory").flatMap((s) => s.questions);
        const exp = (q) => e.registry.get(q.id) && /experimental-2027/.test(e.registry.get(q.id).bank?.id ?? e.registry.get(q.id).bank_id ?? "");
        const aria = paper.sections.some((s) => s.kind === "case" && /ARIA/.test(s.title));
        if (aria && theory.length > 1 && exp(theory[0]) && exp(theory[1])) break;
        if (k > 300 && aria) break;
      }
      const theory = paper.sections.filter((s) => s.kind === "theory").flatMap((s) => s.questions);
      window.__demoAnswers = theory.slice(0, 2).map((q) => e.registry.get(q.id).question.answer);
      return paper;
    };
  })()`);
  await go(page, "/simulacro", 900);
  await moveTo(page, W * 0.45, H * 0.12, 200);
  mark("start");
  await hold(page, 900, "simulacro");
  await click(page, page.getByRole("radio", { name: /aprendizaje/i }).first(), { after: 250 });
  const card = page.getByText("Simulacro 2027 · experimental (no oficial)").first();
  await hover(page, card);
  await hold(page, 700, "card-2027");
  const start = page.getByRole("button", { name: /empezar el simulacro 2027/i });
  await scrollTo(page, start, { block: "center", ms: 800 });
  await hold(page, 500, "card-2027-boton");
  await click(page, start, { after: 0 });
  await page.__cut(async () => {
    await sleep(500);
    const discard = page.getByRole("button", { name: /empezar el nuevo/i });
    if (await discard.count()) await discard.click();
    await page.waitForURL(/#\/examen\//, { timeout: 20000 });
    await sleep(700);
  });
  const [a1, a2] = await page.evaluate(() => window.__demoAnswers ?? ["A", "B"]);
  const wrong = ["B", "C", "A", "D"].find((l) => l !== a1);
  await hold(page, 900, "examen-q1");
  const option = (l) => page.locator('[role="radiogroup"] [role="radio"]').nth("ABCD".indexOf(l));
  await click(page, option(wrong), { after: 350 });
  await scrollTo(page, page.getByText(/^Por qué$/i).first(), { offset: 300, ms: 800 });
  await hold(page, 1700, "q1-porque");
  await click(page, page.getByRole("button", { name: /^Siguiente/ }).first(), { after: 450 });
  await click(page, option(a2), { after: 350 });
  await scrollTo(page, page.getByText(/^Opción por opción$/).first(), { offset: 330, ms: 800 });
  await hold(page, 1800, "q2-opciones");
  // 2.ª parte: elegir el supuesto «Bloques II + III» (ARIA).
  await click(page, page.getByRole("tab", { name: /^Parte 2/ }).first(), { after: 300 });
  await hold(page, 500, "parte2");
  const choose = page.getByRole("button", { name: /elegir este supuesto/i });
  const idx = await choose.evaluateAll((bs) =>
    bs.findIndex((b) => {
      let n = b.parentElement;
      while (n && n.querySelectorAll("button").length < 2) n = n.parentElement;
      return /ARIA/.test(n?.textContent ?? "");
    }),
  );
  await hold(page, 300, "aria-tarjeta");
  await click(page, choose.nth(Math.max(0, idx)), { after: 500 });
  const fig = page.locator("img[src*='s2-rag']").first();
  await moveTo(page, W * 0.3, H * 0.62);
  await scrollTo(page, fig, { offset: 14, ms: 900 });
  await hold(page, 700, "aria-diagrama");
  await click(page, page.getByRole("button", { name: /ampliar imagen/i }).first(), { after: 400 });
  await moveTo(page, W * 0.86, H * 0.8);
  await hold(page, 1300, "aria-zoom");
  await page.keyboard.press("Escape");
  await sleep(400);
  await hold(page, 500, "aria-cerrado");
}

/** 2 · Calculadora con la convocatoria 2026: «Con tu nota», puesto frente a 920 plazas y simulador de destinos. */
async function scenePlaza(page, mark) {
  await enter(page, "/calculadora");
  await moveTo(page, W * 0.45, H * 0.45, 200);
  mark("start");
  await hold(page, 900, "calculadora");
  const fields = page.getByRole("spinbutton");
  await typeInto(page, fields.nth(0), 54);
  await typeInto(page, fields.nth(1), 12);
  await sleep(400);
  const outlook = page.getByText(/^Con tu nota/).first();
  await moveTo(page, W * 0.72, H * 0.42);
  await scrollTo(page, outlook, { offset: 24, ms: 900 });
  await hold(page, 1900, "con-tu-nota");
  await hover(page, page.getByText(/920 plazas/).last());
  await hold(page, 1300, "puesto");
  const sim = page.getByRole("button", { name: /simular destinos con esta nota/i });
  await scrollTo(page, sim, { block: "center", ms: 800 });
  await click(page, sim, { after: 300 });
  await page.__cut(() => sleep(1200));
  const head = page.getByText(/^Simulador de destinos$/).first();
  await scrollTo(page, head, { offset: 24, ms: 900 });
  await hold(page, 1700, "simulador");
  await scrollBy(page, 430, { ms: 1000 });
  await moveTo(page, W * 0.55, H * 0.72);
  await hold(page, 1800, "simulador-mapa");
}

/** 3 · Teoría por prioridad; II.6 con un diagrama; I.7 con el calendario y la pirámide del Reglamento de IA. */
async function sceneTeoria(page, mark) {
  await enter(page, "/teoria");
  await moveTo(page, W * 0.6, H * 0.12, 200);
  mark("start");
  await hold(page, 700, "teoria");
  await click(page, page.getByRole("radio", { name: /por prioridad/i }), { after: 500 });
  await hover(page, page.getByText(/Prioridad 5\/5/).first());
  await hold(page, 1200, "prioridad");
  const ii6 = page.getByRole("link", { name: /Tema II\.6/ }).first();
  await hover(page, ii6.getByText(/Cae ~/).first(), { dx: -120 });
  await hold(page, 1000, "cae");
  await click(page, ii6, { after: 300 });
  await page.__cut(() => sleep(700));
  await hold(page, 900, "ii6");
  await moveTo(page, W * 0.55, H * 0.6);
  const rag = page.locator("img[src*='transformer-rag']").first();
  await scrollTo(page, rag, { offset: 70, ms: 1100 });
  await hold(page, 1800, "ii6-diagrama");
  await page.__cut(() => go(page, "/teoria/I.7", 900));
  await hold(page, 700, "i7");
  const cal = page.locator("img[src*='calendario-ria']").first();
  await scrollTo(page, cal, { offset: 70, ms: 1100 });
  await hold(page, 1900, "i7-calendario");
  const pir = page.locator("img[src*='piramide-riesgos']").first();
  await scrollTo(page, pir, { offset: 70, ms: 900 });
  await hold(page, 1900, "i7-piramide");
}

/** 4 · Supuestos prácticos: los experimentales «Bloques II + IV» y sus enunciados con diagramas. */
async function sceneSupuestos(page, mark) {
  await enter(page, "/supuestos");
  await moveTo(page, W * 0.5, H * 0.3, 200);
  mark("start");
  await hold(page, 800, "supuestos");
  // Filtro «Bloque IV»: deja los oficiales del bloque IV y los experimentales que lo combinan (II + IV).
  await click(page, page.getByRole("radio", { name: /^Bloque IV$/ }).first(), { after: 400 });
  await hold(page, 500, "filtro");
  const aula = page.getByRole("heading", { name: /AULA-RED/ }).first();
  await moveTo(page, W * 0.62, H * 0.55);
  await scrollTo(page, aula, { offset: 150, ms: 1100 });
  await hover(page, page.getByText(/^Bloques II \+ IV$/).first());
  await hold(page, 1600, "experimentales");
  const cardOf = (re) => page.locator("div").filter({ has: page.getByRole("heading", { name: re }) }).filter({ has: page.getByRole("button", { name: /leer enunciado/i }) }).last();
  for (const [re, img, tag] of [
    [/AULA-RED/, "s3-nube", "aula"],
    [/CLASIFICA/, "s4-infraestructura", "clasifica"],
  ]) {
    await click(page, cardOf(re).getByRole("button", { name: /leer enunciado/i }), { after: 300 });
    await page.__cut(() => sleep(500));
    await hold(page, 700, `${tag}-dialogo`);
    const fig = page.locator(`[role=dialog] img[src*='${img}']`).first();
    await moveTo(page, W * 0.5, H * 0.52);
    await scrollTo(page, fig, { offset: 10, ms: 1000 });
    await moveTo(page, W * 0.82, H * 0.72);
    await hold(page, 1700, `${tag}-diagrama`);
    await page.keyboard.press("Escape");
    await sleep(500);
  }
  await hold(page, 400, "fin");
}

/** 5 · Tema oscuro ↔ claro y un repaso rápido (Inicio, examen corregido, Estadísticas). */
async function sceneTema(page, mark) {
  await enter(page, "/ajustes");
  await moveTo(page, W * 0.5, H * 0.2, 200);
  mark("start");
  await hold(page, 700, "ajustes");
  await click(page, page.getByRole("radio", { name: /^claro/i }).first(), { after: 300 });
  await hold(page, 1000, "claro");
  await click(page, nav(page, /^Inicio$/), { after: 700 });
  await hold(page, 1300, "inicio-claro");
  // Un test por temas en modo aprendizaje: respuesta corregida al momento.
  await page.__cut(async () => {
    await go(page, "/temas?temas=II.6", 900);
    await page.evaluate(() => {
      const b = [...document.querySelectorAll("button")].find((x) => /empezar test/i.test(x.textContent));
      b?.scrollIntoView({ block: "center" });
    });
    await sleep(500);
  });
  await click(page, page.getByRole("button", { name: /empezar test/i }), { after: 200 });
  await page.__cut(async () => {
    await page.waitForURL(/#\/examen\//, { timeout: 15000 });
    await sleep(800);
  });
  await hold(page, 600, "examen");
  await click(page, page.locator('[role="radiogroup"] [role="radio"]').nth(1), { after: 300 });
  await scrollTo(page, page.getByText(/^Por qué$/i).first(), { offset: 330, ms: 700 });
  await hold(page, 1500, "corregida");
  await page.__cut(() => go(page, "/estadisticas", 2200));
  await hold(page, 900, "estadisticas");
  const exp = page.getByText(/aparte, no cuenta arriba/).first();
  await moveTo(page, W * 0.7, H * 0.5);
  await scrollTo(page, exp, { block: "center", ms: 900 });
  await hover(page, exp, { dx: 210, dy: 22 });
  await hold(page, 1500, "experimental");
  await click(page, nav(page, /^Ajustes$/), { after: 300 });
  await hold(page, 500, "ajustes-2");
  await click(page, page.getByRole("radio", { name: /^oscuro/i }).first(), { after: 300 });
  await hold(page, 1300, "oscuro");
}

/** 6 · Inglés técnico: página del módulo, un capítulo, práctica (fallo y acierto) y «Textos de comprensión». */
async function sceneIngles(page, mark) {
  await enter(page);
  // Para la demo: las dos primeras preguntas con notas por opción y el texto del ticket de aeropuerto en la 2.ª parte.
  await page.evaluate(`(async () => { ${ENGINE}
    const orig = e.startExam.bind(e);
    e.startExam = (pid, spec) => {
      let paper = null;
      for (let k = 0; k < 300; k++) {
        paper = orig(pid, spec);
        const theory = paper.sections.filter((s) => s.kind === "theory").flatMap((s) => s.questions);
        const notes = (q) => (e.registry.get(q.id)?.question.option_notes ?? []).some(Boolean);
        const ticket = paper.sections.some((s) => s.kind === "case" && /Ticket/.test(s.title));
        if (theory.length > 1 && notes(theory[0]) && notes(theory[1]) && ticket) break;
      }
      const theory = paper.sections.filter((s) => s.kind === "theory").flatMap((s) => s.questions);
      window.__demoAnswers = theory.slice(0, 2).map((q) => e.registry.get(q.id).question.answer);
      return paper;
    };
  })()`);
  mark("start");
  await hold(page, 500, "inicio");
  await click(page, page.locator("aside a[href*='ingles']").first(), { after: 300 });
  await page.waitForURL(/#\/ingles/);
  await hover(page, page.getByRole("heading", { name: /Para quién es/ }).first(), { dx: 40 });
  await hold(page, 1500, "ingles");
  const ff = page.getByRole("link", { name: /false friends/i }).first();
  await hover(page, ff);
  await hold(page, 800, "capitulos");
  await click(page, ff, { after: 300 });
  await page.__cut(() => sleep(600));
  await hold(page, 900, "capitulo");
  await moveTo(page, W * 0.55, H * 0.6);
  await scrollBy(page, 520, { ms: 1000 });
  await hold(page, 1300, "capitulo-scroll");
  const practice = page.getByRole("button", { name: /^Practicar$/ }).first();
  await scrollTo(page, practice, { block: "center", ms: 700 });
  await click(page, practice, { after: 0 });
  await page.__cut(async () => {
    await sleep(500);
    const discard = page.getByRole("button", { name: /empezar el nuevo/i });
    if (await discard.count()) await discard.click();
    await page.waitForURL(/#\/examen\//, { timeout: 20000 });
    await sleep(700);
  });
  const [a1, a2] = await page.evaluate(() => window.__demoAnswers ?? ["A", "B"]);
  const wrong = ["B", "C", "A", "D"].find((l) => l !== a1);
  const option = (l) => page.locator('[role="radiogroup"] [role="radio"]').nth("ABCD".indexOf(l));
  await hold(page, 700, "q1");
  await click(page, option(wrong), { after: 300 });
  await scrollTo(page, page.getByText(/^Por qué$/i).first(), { offset: 300, ms: 700 });
  await hold(page, 1300, "q1-porque");
  await click(page, page.getByRole("button", { name: /^Siguiente/ }).first(), { after: 400 });
  await click(page, option(a2), { after: 300 });
  await scrollTo(page, page.getByText(/^Opción por opción$/).first(), { offset: 330, ms: 700 });
  await hold(page, 1500, "q2-opciones");
  await click(page, page.getByRole("tab", { name: /^Parte 2/ }).first(), { after: 600 });
  // Salto al tercer texto desde el navegador de preguntas (el ticket del aeropuerto si ha salido en el sorteo).
  const t3b = await page.evaluateHandle(() => {
    const label = [...document.querySelectorAll("*")].find((n) => n.childElementCount === 0 && n.textContent.trim() === "Texto 3");
    let box = label?.parentElement;
    while (box && !box.querySelector("button")) box = box.parentElement;
    return box?.querySelector("button") ?? null;
  });
  const el = t3b.asElement();
  if (el) {
    const b = await el.boundingBox();
    await moveTo(page, b.x + b.width / 2, b.y + b.height / 2);
    await sleep(160);
    await page.mouse.down();
    await sleep(90);
    await page.mouse.up();
    await sleep(500);
  }
  await moveTo(page, W * 0.25, H * 0.6);
  await hold(page, 1800, "texto");
}

// [clave, fichero, escena, velocidad de reproducción (las pausas se graban en tiempo real), fps del GIF]
const SCENES = [
  ["simulacro", "v2-simulacro-2027", sceneSimulacro, 1.45, 13],
  ["plaza", "v2-plaza", scenePlaza, 1.25, 13],
  ["teoria", "v2-teoria-prioridad", sceneTeoria, 1.25, 12],
  ["supuestos", "v2-supuestos-mixtos", sceneSupuestos, 1.3, 12],
  ["tema", "v2-tema-oscuro-claro", sceneTema, 1.2, 14],
  ["ingles", "v2-ingles-tecnico", sceneIngles, 1.4, 13],
];

const state = await prepareState();
writeFileSync(join(WORK, "state.json"), JSON.stringify(state));
for (const [key, file, scene, speed, fps] of SCENES) {
  if (ONLY && !ONLY.has(key)) continue;
  try {
    const rec = await record(file, state, scene, Number(args.speed ?? speed));
    convert(file, rec, Number(args.fps ?? fps ?? FPS));
  } catch (error) {
    console.error(`✗ ${file}:`, error.message.split("\n")[0]);
  }
}
await browser.close();
rmSync(WORK, { recursive: true, force: true });
