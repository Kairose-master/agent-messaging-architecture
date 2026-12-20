const { chromium } = require("playwright");
const fs = require("fs");
const path = require("path");

const BASE = "http://127.0.0.1:8765/agent-messaging-architecture";
const OUT = "/workspace/agent-messaging-book/qa-shots";
fs.mkdirSync(OUT, { recursive: true });

(async () => {
  const browser = await chromium.launch({
    headless: true,
    executablePath: "/opt/google/chrome/chrome",
    args: ["--no-sandbox", "--disable-gpu"],
  });

  const metrics = [];

  async function inspectPage(page, name, url, opts = {}) {
    if (url) {
      await page.goto(url, { waitUntil: "networkidle" });
    }
    await page.waitForTimeout(300);
    const info = await page.evaluate(() => {
      const overflow = document.documentElement.scrollWidth - document.documentElement.clientWidth;
      const bodyText = document.body.innerText || "";
      const svgs = document.querySelectorAll("svg.arch-svg").length;
      const title = document.title;
      const h1 = document.querySelector("h1")?.textContent?.trim() || "";
      const lang = document.documentElement.lang;
      return {
        url: location.pathname,
        title,
        h1,
        lang,
        overflow,
        svgs,
        rawDollar: /\$[^$\n]{1,40}\$/.test(bodyText),
        rawWiki: /\[\[[^\]\n]+\]\]/.test(bodyText),
      };
    });
    const outPath = path.join(OUT, name + ".png");
    await page.screenshot({ path: outPath, fullPage: !!opts.fullPage });
    metrics.push({ name, outPath, ...info });
    return info;
  }

  // 1. Desktop 1440x900
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const page = await ctx.newPage();

  // Check 1: EN home
  await inspectPage(page, "01-en-home-1440", BASE + "/en/");

  // Check 2: EN ch05 (has D3 SVG, tables, footnotes)
  await inspectPage(page, "02-en-ch05-1440", BASE + "/en/chapters/ch05-ifc-for-llm-agents/");
  // Scroll down to diagram D3 and capture it cleanly too
  const d3 = page.locator("figure.diagram-fig").first();
  if (await d3.count()) {
    await d3.scrollIntoViewIfNeeded();
    await page.waitForTimeout(200);
    await d3.screenshot({ path: path.join(OUT, "02b-en-ch05-d3.png") });
  }

  // Check 3: Click topbar language switcher -> KO ch05
  await page.evaluate(() => window.scrollTo(0, 0));
  await page.waitForTimeout(150);
  await page.click('a.lang-btn:has-text("한국어")');
  await page.waitForLoadState("networkidle");
  await inspectPage(page, "03-ko-ch05-1440", null);
  const d3ko = page.locator("figure.diagram-fig").first();
  if (await d3ko.count()) {
    await d3ko.scrollIntoViewIfNeeded();
    await page.waitForTimeout(200);
    await d3ko.screenshot({ path: path.join(OUT, "03b-ko-ch05-d3.png") });
  }

  // Check 4: EN Wiki page (bell-lapadula)
  await inspectPage(page, "04-en-wiki-blp-1440", BASE + "/en/wiki/bell-lapadula/");

  // Check 4b: Dark mode toggle on EN ch05
  await page.goto(BASE + "/en/chapters/ch05-ifc-for-llm-agents/", { waitUntil: "networkidle" });
  await page.click("#themeBtn");
  await page.waitForTimeout(200);
  const d3dark = page.locator("figure.diagram-fig").first();
  if (await d3dark.count()) {
    await d3dark.scrollIntoViewIfNeeded();
    await page.waitForTimeout(200);
    await d3dark.screenshot({ path: path.join(OUT, "04b-dark-d3.png") });
  }
  await ctx.close();

  // Check 5: Mobile 390x844
  const mctx = await browser.newContext({ viewport: { width: 390, height: 844 } });
  const mpage = await mctx.newPage();
  await inspectPage(mpage, "05-en-home-mobile-390", BASE + "/en/");
  await inspectPage(mpage, "05b-en-ch05-mobile-390", BASE + "/en/chapters/ch05-ifc-for-llm-agents/");
  await mctx.close();

  await browser.close();
  console.log(JSON.stringify(metrics, null, 2));
})();
