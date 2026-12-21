#!/usr/bin/env node
// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (C) 2026 Eric Valls Gramunt
/**
 * OpoTAI 2.0 · revisión visual de las pantallas nuevas en tema oscuro y claro.
 * Capturas a 1440×900, auditoría de contraste (WCAG AA) del texto visible y de las
 * figuras (ancho mostrado, «hoja» clara, desbordamiento, alt).
 *
 * Uso (con `pnpm exec vite --port 5310` arrancado):
 *   node scripts/.capturas-tema20.mjs --out DIR [--base http://localhost:5310] [--themes dark,light] [--tag antes] [--only simulacro,supuestos,…]
 */
import { chromium } from "playwright-core";
import { mkdirSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";

const args = Object.fromEntries(
  process.argv.slice(2).reduce((acc, cur, i, all) => {
    if (cur.startsWith("--")) acc.push([cur.slice(2), all[i + 1] && !all[i + 1].startsWith("--") ? all[i + 1] : "1"]);
    return acc;
  }, []),
);
const BASE = args.base ?? "http://localhost:5310";
const OUT = resolve(args.out ?? "/tmp/tema20");
const TAG = args.tag ?? "antes";
const THEMES = (args.themes ?? "dark,light").split(",");
const ONLY = args.only ? new Set(args.only.split(",")) : null;
const want = (s) => !ONLY || ONLY.has(s);
const EXE = process.env.CHROME_PATH ?? "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome";
const W = 1440;
const H = 900;
mkdirSync(OUT, { recursive: true });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const browser = await chromium.launch({ executablePath: EXE, args: ["--disable-gpu", "--font-render-hinting=none"] });
const report = [];

async function go(page, hash, wait = 900) {
  await page.goto(`${BASE}/#${hash}`);
  await page.waitForLoadState("networkidle").catch(() => undefined);
  await sleep(wait);
}

async function shot(page, theme, name) {
  await page.mouse.move(Math.round(W * 0.6), 1);
  await sleep(150);
  await page.screenshot({ path: resolve(OUT, `${TAG}-${theme}-${name}.png`) });
  const { text, images } = await audit(page);
  report.push({ theme, name, text, images });
  const badImg = images.filter((i) => i.problems.length);
  console.log(`✓ ${theme} ${name} · contraste: ${text.length} · figuras: ${images.length} (${badImg.length} con avisos)`);
}

/** Texto visible con contraste < 4,5:1 (o < 3:1 si es grande) frente a su fondo efectivo y figuras visibles. */
async function audit(page) {
  return page.evaluate(() => {
    const cv = document.createElement("canvas");
    cv.width = cv.height = 1;
    const ctx = cv.getContext("2d", { willReadFrequently: true });
    const rgba = (str) => {
      ctx.clearRect(0, 0, 1, 1);
      ctx.fillStyle = "#000";
      ctx.fillStyle = str;
      ctx.fillRect(0, 0, 1, 1);
      const [r, g, b, a] = ctx.getImageData(0, 0, 1, 1).data;
      return [r, g, b, a / 255];
    };
    const over = (top, bottom) => [0, 1, 2].map((i) => top[i] * top[3] + bottom[i] * (1 - top[3])).concat(1);
    const lum = ([r, g, b]) => {
      const f = (c) => ((c /= 255) <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4);
      return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b);
    };
    const ratio = (a, b) => {
      const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p);
      return (x + 0.05) / (y + 0.05);
    };
    const bgOf = (el) => {
      const stack = [];
      for (let n = el; n && n.nodeType === 1; n = n.parentElement) {
        const cs = getComputedStyle(n);
        if (cs.backgroundImage && cs.backgroundImage !== "none" && !cs.backgroundImage.startsWith("url")) return null;
        const c = rgba(cs.backgroundColor);
        if (c[3] > 0) stack.push(c);
        if (c[3] >= 0.999) break;
      }
      let base = rgba(getComputedStyle(document.documentElement).backgroundColor);
      for (let i = stack.length - 1; i >= 0; i--) base = over(stack[i], base);
      return base;
    };
    const inView = (r) => r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < innerHeight && r.right > 0 && r.left < innerWidth;
    const text = [];
    const seen = new Set();
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let t = walker.nextNode(); t; t = walker.nextNode()) {
      const str = t.textContent.trim();
      if (!str) continue;
      const el = t.parentElement;
      if (!el || el.closest("[aria-hidden='true'],svg,.sr-only")) continue;
      if (!inView(el.getBoundingClientRect())) continue;
      const cs = getComputedStyle(el);
      if (cs.visibility === "hidden") continue;
      let op = 1;
      for (let n = el; n; n = n.parentElement) op *= Number(getComputedStyle(n).opacity);
      if (op < 0.3) continue;
      const bg = bgOf(el);
      if (!bg) continue;
      let fg = rgba(cs.color);
      fg = over([fg[0], fg[1], fg[2], fg[3] * op], bg);
      const size = parseFloat(cs.fontSize);
      const large = size >= 24 || (size >= 18.66 && Number(cs.fontWeight) >= 700);
      const cr = ratio(fg, bg);
      if (cr < (large ? 3 : 4.5)) {
        const key = `${str.slice(0, 40)}|${el.className}`;
        if (seen.has(key)) continue;
        seen.add(key);
        text.push({ text: str.slice(0, 60), ratio: Math.round(cr * 100) / 100, size, cls: String(el.className).slice(0, 140), fg: fg.slice(0, 3).map(Math.round), bg: bg.slice(0, 3).map(Math.round) });
      }
    }
    const images = [];
    for (const img of document.querySelectorAll("img")) {
      const r = img.getBoundingClientRect();
      if (!inView(r) || r.width < 150) continue;
      const problems = [];
      const frameBg = bgOf(img);
      if (frameBg && lum(frameBg) < 0.8) problems.push(`fondo oscuro bajo la figura rgb(${frameBg.slice(0, 3).map(Math.round)})`);
      if (!img.alt) problems.push("sin alt");
      if (!img.complete || img.naturalWidth === 0) problems.push("no carga");
      let box = img.parentElement;
      while (box && getComputedStyle(box).overflowX === "visible" && box !== document.body) box = box.parentElement;
      const br = box?.getBoundingClientRect();
      if (br && r.right > br.right + 1) problems.push(`desborda ${Math.round(r.right - br.right)} px`);
      if (img.naturalWidth >= 600 && r.width < 600) problems.push(`se muestra a ${Math.round(r.width)} px de ${img.naturalWidth}`);
      images.push({ src: img.src.split("/").slice(-2).join("/"), shown: Math.round(r.width), natural: img.naturalWidth, problems });
    }
    return { text, images };
  });
}

async function scrollToText(page, re, offset = 80) {
  const found = await page.evaluate(
    ([src, off]) => {
      const rx = new RegExp(src, "i");
      const own = (e) => [...e.childNodes].filter((c) => c.nodeType === 3).map((c) => c.textContent).join("");
      const all = [...document.querySelectorAll("*")];
      const el = all.find((e) => (e.tagName === "IMG" ? rx.test(e.alt) || rx.test(e.src) : rx.test(own(e))) && e.getBoundingClientRect().height > 0);
      if (!el) return false;
      el.scrollIntoView({ block: "start" });
      let node = el.parentElement;
      while (node && node.scrollHeight <= node.clientHeight) node = node.parentElement;
      if (node) node.scrollTop -= off;
      return true;
    },
    [re.source, offset],
  );
  await sleep(700);
  return found;
}

async function startCase(page, bankId, index = 0) {
  await go(page, `/supuestos?banco=${bankId}`, 1000);
  const learn = page.getByRole("radio", { name: /aprendizaje/i }).first();
  if (await learn.count()) await learn.click().catch(() => undefined);
  await page.getByRole("button", { name: /practicar el supuesto/i }).nth(index).click();
  await sleep(700);
  const discard = page.getByRole("button", { name: /empezar el nuevo/i });
  if (await discard.count()) await discard.click();
  await page.waitForURL(/#\/examen\//, { timeout: 20000 });
  await sleep(1300);
}

async function exitExam(page) {
  await page.keyboard.press("Control+Enter");
  await sleep(700);
  const confirm = page.getByRole("button", { name: /^entregar/i }).last();
  if (await confirm.count()) await confirm.click().catch(() => undefined);
  await page.waitForURL(/#\/resultados\//, { timeout: 20000 }).catch(() => undefined);
  await sleep(1800);
}

/** Revisión: notas «opción por opción» y enunciado desplegado con su figura. */
async function reviewCase(page, theme, name) {
  if (await scrollToText(page, /^(Opción por opción|Las demás opciones)$/, 160)) await shot(page, theme, `${name}-opciones`);
  const toggle = page.getByRole("button", { name: /^Enunciado · / }).first();
  if (await toggle.count()) {
    await toggle.scrollIntoViewIfNeeded();
    await toggle.click();
    await sleep(800);
    if (await scrollToText(page, /\.(svg|png)$/, 40)) await shot(page, theme, `${name}-diagrama`);
  }
}

async function run(theme) {
  const context = await browser.newContext({ viewport: { width: W, height: H }, colorScheme: theme, reducedMotion: "reduce", locale: "es-ES", timezoneId: "Europe/Madrid" });
  const page = await context.newPage();
  page.on("pageerror", (e) => console.error("  [pageerror]", e.message));
  await go(page, "/perfiles", 700);
  const demo = page.getByRole("button", { name: /datos de ejemplo/i });
  if (await demo.count()) {
    await demo.click();
    await page.waitForURL(/#\/(sorteo|inicio)/, { timeout: 20000 });
    await sleep(700);
  }
  const later = page.getByRole("button", { name: /ahora no/i });
  if (await later.count()) await later.click();
  // Tema explícito desde Ajustes (además de colorScheme).
  await go(page, "/ajustes", 900);
  for (const role of ["radio", "button", "tab"]) {
    const b = page.getByRole(role, { name: theme === "dark" ? /^oscuro/i : /^claro/i }).first();
    if (await b.count()) {
      await b.click().catch(() => undefined);
      break;
    }
  }
  await sleep(500);
  console.log("  data-theme =", await page.evaluate(() => document.documentElement.dataset.theme));

  if (want("simulacro")) {
    await go(page, "/simulacro", 1000);
    await shot(page, theme, "simulacro");
    await scrollToText(page, /Simulacro 2027 · experimental/, 20);
    await shot(page, theme, "simulacro-2027");
    const learn = page.getByRole("radio", { name: /aprendizaje/i }).first();
    if (await learn.count()) await learn.click().catch(() => undefined);
    await sleep(400);
    await page.getByRole("button", { name: /empezar el simulacro 2027/i }).click();
    await sleep(700);
    const discard = page.getByRole("button", { name: /empezar el nuevo/i });
    if (await discard.count()) await discard.click();
    await page.waitForURL(/#\/examen\//, { timeout: 20000 });
    await sleep(1200);
    await shot(page, theme, "examen");
    const got = {};
    for (let i = 0; i < 60 && !(got.ok && got.ko && got.exp); i++) {
      await page.keyboard.press(String((i % 4) + 1));
      await sleep(450);
      const body = await page.evaluate(() => document.querySelector("main")?.innerText ?? document.body.innerText);
      const ok = /¡Correcto!/.test(body);
      const ko = /Incorrect/.test(body);
      const exp = /Experimental · no oficial/.test(body);
      if (ok && !got.ok) {
        await shot(page, theme, "examen-acertada");
        got.ok = true;
      } else if (ko && !got.ko) {
        await shot(page, theme, "examen-fallada");
        got.ko = true;
      }
      if (exp && !got.exp && (ok || ko)) {
        await shot(page, theme, "examen-experimental");
        if (await scrollToText(page, /^(Opción por opción|Las demás opciones)$/, 200)) await shot(page, theme, "examen-opciones");
        got.exp = true;
      }
      await page.keyboard.press("ArrowRight");
      await sleep(250);
    }
    const tab2 = page.getByRole("tab", { name: /^Parte 2/ });
    if (await tab2.count()) {
      await tab2.click();
      await sleep(900);
      await shot(page, theme, "examen-supuestos");
      const choose = page.getByRole("button", { name: /elegir|resolver|este supuesto/i }).first();
      if (await choose.count()) {
        await choose.click().catch(() => undefined);
        await sleep(1000);
      }
      await shot(page, theme, "examen-supuesto");
      await scrollToText(page, /assets\/opotai-experimental-2027|s\d-[a-z-]+\.svg/, 20);
      await shot(page, theme, "examen-supuesto-diagrama");
      await page.keyboard.press("2");
      await sleep(500);
      await shot(page, theme, "examen-supuesto-corregido");
    }
    await exitExam(page);
    await shot(page, theme, "resultados");
    if (await scrollToText(page, /Con tu nota/, 40)) await shot(page, theme, "resultados-nota");
    await page.evaluate(() => document.getElementById("revision")?.scrollIntoView({ block: "start" }));
    await sleep(600);
    await shot(page, theme, "resultados-revision");
    await reviewCase(page, theme, "resultados-revision");
  }

  if (want("calculadora")) {
    await go(page, "/calculadora", 1500);
    await shot(page, theme, "calculadora");
    await scrollToText(page, /Con tu nota/, 40);
    await shot(page, theme, "calculadora-nota");
    await scrollToText(page, /Simulador de destinos/, 40);
    await sleep(1500);
    await shot(page, theme, "calculadora-mapa");
    await page.mouse.wheel(0, 500);
    await sleep(800);
    await shot(page, theme, "calculadora-mapa-2");
  }

  if (want("teoria")) {
    await go(page, "/teoria", 1000);
    await shot(page, theme, "teoria");
    const prio = page.getByRole("radio", { name: /por prioridad/i });
    if (await prio.count()) {
      await prio.click();
      await sleep(600);
      await shot(page, theme, "teoria-prioridad");
    }
    await go(page, "/teoria/II.6", 1200);
    await shot(page, theme, "teoria-II6");
    await scrollToText(page, /transformer-rag/, 40);
    await shot(page, theme, "teoria-II6-diagrama");
    await scrollToText(page, /cubo-olap/, 40);
    await shot(page, theme, "teoria-II6-cubo");
    await go(page, "/teoria/I.7", 1200);
    await scrollToText(page, /calendario-ria/, 40);
    await shot(page, theme, "teoria-I7-calendario");
    await scrollToText(page, /piramide-riesgos/, 40);
    await shot(page, theme, "teoria-I7-piramide");
  }

  if (want("supuestos")) {
    await go(page, "/supuestos", 1200);
    await shot(page, theme, "supuestos");
    await scrollToText(page, /Experimental · no oficial/, 120);
    await shot(page, theme, "supuestos-experimental");
    // Enunciado de cada supuesto experimental (diálogo «Leer enunciado»).
    await go(page, "/supuestos?banco=opotai-experimental-2027", 1200);
    const reads = page.getByRole("button", { name: /leer enunciado/i });
    const n = await reads.count();
    for (let i = 0; i < n; i++) {
      await reads.nth(i).click();
      await sleep(900);
      const imgs = await page.locator("[role=dialog] img").count();
      for (let k = 0; k < imgs; k++) {
        await page.locator("[role=dialog] img").nth(k).scrollIntoViewIfNeeded();
        await sleep(400);
        await shot(page, theme, `supuestos-enunciado-s${i + 1}-${k + 1}`);
      }
      await page.keyboard.press("Escape");
      await sleep(500);
    }
    // Practicar un supuesto experimental: enunciado a la izquierda, preguntas a la derecha.
    await startCase(page, "opotai-experimental-2027", 3);
    await shot(page, theme, "practica-exp-s4");
    await scrollToText(page, /s4-infraestructura/, 20);
    await shot(page, theme, "practica-exp-s4-diagrama");
    await scrollToText(page, /s4-cuadro-mando/, 20);
    await shot(page, theme, "practica-exp-s4-cuadro");
    // Zoom (visor) de un diagrama.
    const zoom = page.getByRole("button", { name: /ampliar imagen/i }).first();
    if (await zoom.count()) {
      await zoom.click();
      await sleep(800);
      await shot(page, theme, "practica-exp-s4-zoom");
      await page.keyboard.press("Escape");
      await sleep(400);
    }
    await page.keyboard.press("1");
    await sleep(400);
    await exitExam(page);
    await reviewCase(page, theme, "practica-exp-s4-revision");
    // Supuesto oficial con redibujo SVG (2023, supuesto II) y con PNG (2025).
    await startCase(page, "tai-li-2023", 1);
    await scrollToText(page, /redibujo|statement-1/, 20);
    await shot(page, theme, "practica-li2023-s2-diagrama");
    await exitExam(page);
    await startCase(page, "tai-li-2025", 0);
    await scrollToText(page, /statement-1/, 20);
    await shot(page, theme, "practica-li2025-s1-diagrama");
    await exitExam(page);
  }

  if (want("numerado")) {
    await go(page, "/simulacro", 1000);
    const learn = page.getByRole("radio", { name: /aprendizaje/i }).first();
    if (await learn.count()) await learn.click().catch(() => undefined);
    const pick = page.getByRole("button", { name: new RegExp(`^Simulacro n\\.º ${args.numero ?? 3}\\b`) }).first();
    if (await pick.count()) await pick.click().catch(() => undefined);
    await sleep(300);
    const num = page.getByRole("button", { name: /^Empezar el n\.º/ }).first();
    if (await num.count()) {
      await num.click().catch(() => undefined);
      await sleep(700);
      const discard = page.getByRole("button", { name: /empezar el nuevo/i });
      if (await discard.count()) await discard.click();
      await page.waitForURL(/#\/examen\//, { timeout: 20000 }).catch(() => undefined);
      await sleep(1200);
      const tab2 = page.getByRole("tab", { name: /^Parte 2/ });
      if (await tab2.count()) {
        await tab2.click();
        await sleep(900);
        await shot(page, theme, "numerado-supuestos");
        const choose = page.getByRole("button", { name: /elegir|resolver|este supuesto/i }).first();
        if (await choose.count()) await choose.click().catch(() => undefined);
        await sleep(900);
        await scrollToText(page, /\.(svg|png)/, 20);
        await shot(page, theme, "numerado-supuesto-diagrama");
      }
      await exitExam(page);
    }
  }

  if (want("estadisticas")) {
    await go(page, "/estadisticas", 3500);
    await shot(page, theme, "estadisticas");
    await scrollToText(page, /aparte, no cuenta arriba/, 300);
    await shot(page, theme, "estadisticas-experimental");
  }

  if (want("ingles")) {
    // Módulo «Inglés técnico (no oficial)»: índice, capítulo, práctica solo con su banco y estadística.
    await go(page, "/ingles", 1200);
    await shot(page, theme, "ingles");
    await scrollToText(page, /^Capítulos$/, 40);
    await shot(page, theme, "ingles-capitulos");
    await go(page, "/ingles/vocabulario", 1200);
    await shot(page, theme, "ingles-capitulo");
    await scrollToText(page, /^Redes y comunicaciones$/, 40);
    await shot(page, theme, "ingles-capitulo-tabla");
    await go(page, "/ingles/false-friends-phrasal-verbs", 1200);
    await shot(page, theme, "ingles-capitulo-2");
    await go(page, "/ingles", 1000);
    await page.getByRole("button", { name: /^practicar$/i }).first().click();
    await sleep(700);
    const discard = page.getByRole("button", { name: /empezar el nuevo/i });
    if (await discard.count()) await discard.click();
    await page.waitForURL(/#\/examen\//, { timeout: 20000 });
    await sleep(1200);
    await shot(page, theme, "ingles-practica");
    await page.keyboard.press("2");
    await sleep(600);
    await shot(page, theme, "ingles-practica-corregida");
    // 2.ª parte de la práctica de inglés: «Textos de comprensión», no «Supuesto práctico».
    const textsTab = page.getByRole("tab", { name: /Textos de comprensión/ });
    if (await textsTab.count()) {
      await textsTab.first().click();
      await sleep(700);
      await shot(page, theme, "ingles-practica-textos");
    }
    for (let i = 0; i < 6; i++) {
      await page.keyboard.press("ArrowRight");
      await sleep(200);
      await page.keyboard.press(String((i % 4) + 1));
      await sleep(250);
    }
    await exitExam(page);
    await shot(page, theme, "ingles-resultados");
    await scrollToText(page, /^Puntuación de cada parte$/, 40);
    await shot(page, theme, "ingles-resultados-partes");
    await go(page, "/estadisticas", 3000);
    await scrollToText(page, /fuera del temario, no cuenta arriba/, 300);
    await shot(page, theme, "estadisticas-ingles");
  }
  await context.close();
}

for (const t of THEMES) {
  try {
    await run(t);
  } catch (e) {
    console.error(`✗ ${t}:`, e.message);
  }
}
writeFileSync(resolve(OUT, `${TAG}-informe.json`), JSON.stringify(report, null, 2));
await browser.close();
