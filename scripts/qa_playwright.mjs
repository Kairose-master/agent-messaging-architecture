import { chromium } from "playwright";

const BASE = "http://127.0.0.1:8765/agent-messaging-architecture";
const OUT = "/workspace/agent-messaging-book/qa-shots";

const browser = await chromium.launch();
const errors = [];

async function checkPage(context, path, shotName, opts = {}) {
  const page = await context.newPage();
  page.on("pageerror", (e) => errors.push(shotName + " pageerror: " + e.message));
  page.on("console", (msg) => {
    if (msg.type() === "error") errors.push(shotName + " console.error: " + msg.text());
  });
  const res = await page.goto(BASE + path, { waitUntil: "networkidle" });
  const status = res ? res.status() : 0;
  if (opts.scrollTo) {
    await page.locator(opts.scrollTo).scrollIntoViewIfNeeded();
    await page.waitForTimeout(200);
  }
  const metrics = await page.evaluate(() => ({
    scrollW: document.documentElement.scrollWidth,
    clientW: document.documentElement.clientWidth,
    title: document.title,
    url: window.location.pathname,
    h1: document.querySelector("h1")?.textContent?.trim() || "",
  }));
  await page.screenshot({ path: OUT + "/" + shotName + ".png", fullPage: !!opts.fullPage });
  return { page, status, metrics };
}

const dCtx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
const r1 = await checkPage(dCtx, "/en/", "01-en-home-1440");
console.log("01-en-home:", r1.status, JSON.stringify(r1.metrics));
await r1.page.close();

const r2 = await checkPage(dCtx, "/en/chapters/ch05-ifc-for-llm-agents/", "02-en-ch05-1440", { scrollTo: "#diagram-d3" });
console.log("02-en-ch05:", r2.status, JSON.stringify(r2.metrics));

await Promise.all([
  r2.page.waitForURL("**/ko/chapters/ch05-ifc-for-llm-agents/**"),
  r2.page.locator('.lang-switch a[lang="ko"]').click(),
]);
await r2.page.waitForLoadState("networkidle");
await r2.page.locator("#diagram-d3").scrollIntoViewIfNeeded();
await r2.page.waitForTimeout(200);
const koMetrics = await r2.page.evaluate(() => ({
  scrollW: document.documentElement.scrollWidth,
  clientW: document.documentElement.clientWidth,
  title: document.title,
  url: window.location.pathname,
  h1: document.querySelector("h1")?.textContent?.trim() || "",
}));
await r2.page.screenshot({ path: OUT + "/03-ko-ch05-1440.png" });
console.log("03-ko-ch05 (via switcher click):", JSON.stringify(koMetrics));
await r2.page.close();

const r4 = await checkPage(dCtx, "/en/wiki/bell-lapadula/", "04-en-wiki-blp-1440");
console.log("04-en-wiki-blp:", r4.status, JSON.stringify(r4.metrics));
await r4.page.close();
await dCtx.close();

const mCtx = await browser.newContext({ viewport: { width: 390, height: 844 } });
const r5 = await checkPage(mCtx, "/en/", "05-en-home-mobile-390");
console.log("05-en-home-mobile:", r5.status, JSON.stringify(r5.metrics));
await r5.page.close();
await mCtx.close();

await browser.close();
console.log("Console/Page errors:", errors.length, errors);
if (errors.length > 0) process.exit(1);
