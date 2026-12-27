// With Hugo running on port 1313 in draft mode, run this file with Node,
// playwright-core and Chrome. It checks this draft's examples and chart values.
// No playback or external game pages are needed.
const { chromium } = require("playwright-core");
const url = "http://localhost:1313/blog/the-overnight-dream-game-mirage/";

async function run() {
  const browser = await chromium.launch({
    channel: "chrome",
    headless: true,
    args: ["--mute-audio"],
  });
  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 925 } });
    await page.route("**/*", (r) =>
      /\.(?:webm|mp3|ogg|wav)(\?|$)/.test(r.request().url()) ||
      r.request().url().includes("unpkg.com")
        ? r.abort()
        : r.continue(),
    );
    await page.goto(url, { waitUntil: "domcontentloaded" });
    await page.evaluate(() => document.fonts.ready);
    await check(page);
  } finally {
    await browser.close();
  }
}

const fs = require("fs"),
  path = require("path"),
  assert = require("assert").strict;

const markdown = fs.readFileSync(
  path.join(__dirname, "../../hugo/content/posts/the-overnight-dream-game-mirage.md"),
  "utf8",
);
const original = [...markdown.matchAll(/\]\((https?:\/\/[^)]+)\)/g)]
  .map((x) => new URL(x[1]).href)
  .sort();
const expected = [
  49.9, 38.3, 38.3, 31.4, 17.4, 11.1, 6.3, 4.4, 22.7, 20.4, 9.8, 9.3, 8.3, 7.8, 7.8, 18.4, 6.3,
  16.3, 7.8, 14.3, 5.3, 11.2, 11.2, 9.2, 7.8, 8.2, 17.5, 18395, 21134, 35554, 15, 14, 10,
];
async function check(page) {
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  assert.equal(await page.locator("h1").innerText(), "The Overnight Dream Game Mirage");
  const sources = await page
    .locator(".story a[href^=http]")
    .evaluateAll((links) => links.map((a) => a.href));
  for (const href of original) assert.ok(sources.includes(href), href + " missing");
  assert.equal(await page.locator(".story img").count(), 40);
  assert.equal(await page.locator("figure.chart").count(), 5);
  assert.equal(await page.locator("table").count(), 2);
  assert.equal(await page.locator("figure.comparison").count(), 10);
  assert.equal(await page.locator("figure.comparison").first().getAttribute("id"), "compare-racers");
  assert.equal(await page.locator("figure.comparison blockquote[cite]").count(), 14);
  assert.equal(await page.locator("figure.comparison mark").count(), 44);
  assert.equal(await page.locator("#surfing-posts mark").count(), 4);
  const match = await page.locator("#compare-racers blockquote mark").allTextContents();
  assert.equal(match.length, 2);
  assert.equal(match[0], match[1]);
  assert.equal(match[0].split(/\s+/).length, 23);
  assert.equal(
    await page.locator("#compare-racers .post-credit").filter({ hasText: "Prompt on X" }).count(),
    2,
  );
  assert.equal(await page.locator(".title-frames").count(), 7);
  for (const summary of await page.locator(".title-frames summary").all()) {
    await summary.focus();
    await page.keyboard.press("Enter");
    assert.equal(await page.locator(".title-frames .frame:visible").count(), 2);
    await summary.click();
    assert.equal(await page.locator(".title-frames .frame:visible").count(), 0);
  }
  const cityPhrases = await page
    .locator("#compare-cities blockquote mark")
    .evaluateAll((els) => els.map((e) => e.innerText.toLowerCase()));
  const expectedPhrases = [
    "i asked claude opus 5.6",
    "hours later you can",
    "around the whole",
    "in your browser",
  ];
  assert.deepEqual(cityPhrases, [...expectedPhrases, ...expectedPhrases]);
  assert.equal(
    await page.locator('figure.comparison a.post-credit[href^="https://x.com/"]').count(),
    12,
  );
  assert.equal(await page.locator("figure.comparison a.pair-link").count(), 10);
  await page.evaluate(async () => {
    await Promise.all(
      [...document.querySelectorAll(".story img")].map((i) => {
        i.loading = "eager";
        return i.decode();
      }),
    );
  });
  assert.ok(
    await page
      .locator(".story img")
      .evaluateAll((imgs) => imgs.every((i) => i.naturalWidth >= 800 && i.alt.length > 20)),
  );
  for (const frame of await page.locator(".frame").all()) {
    const src = new URL(await frame.getAttribute("href"), page.url()).href;
    const result = await page.request.get(src);
    assert.equal(result.status(), 200);
    assert.ok(result.headers()["content-type"].startsWith("image/"));
  }
  await page
    .locator("details.examples")
    .evaluateAll((list) => list.forEach((e) => (e.open = true)));
  const links = await page.locator(".story a.pair-link").all();
  for (const l of links) {
    await l.click();
    assert.ok(page.url().endsWith(await l.getAttribute("href")));
    assert.ok(
      await page.evaluate(
        () => Math.abs(document.querySelector(location.hash).getBoundingClientRect().top - 32) < 2,
      ),
    );
  }
  console.log(
    sources.length,
    "external links.",
    "10 anchors, 14 excerpts, 37 originals and thumbnails verified.",
  );
  await page
    .locator("details.examples")
    .evaluateAll((list) => list.forEach((e) => (e.open = false)));
  const slider = page.locator("#sun-elevation input");
  const cut = () =>
    page.locator(".sky-split img:nth-child(2)").evaluate((e) => getComputedStyle(e).clipPath);
  const base = await cut();
  assert.ok(base.includes("53%"), base);
  await slider.focus();
  await page.keyboard.press("Home");
  assert.ok((await cut()).includes("100%"));
  assert.equal(await page.locator(".high-sun").isVisible(), false);
  await page.keyboard.press("End");
  assert.ok(!(await cut()).includes("100%"));
  assert.equal(await page.locator(".low-sun").isVisible(), false);
  const rect = await slider.boundingBox();
  await page.mouse.move(rect.x + rect.width - 11, rect.y + rect.height / 2);
  await page.mouse.down();
  await page.mouse.move(rect.x + rect.width * 0.33, rect.y + rect.height / 2, { steps: 4 });
  await page.mouse.up();
  assert.ok(Math.abs((await slider.inputValue()) - 33) < 4);
  console.log("Draggable ocean split, keyboard edges, image masking and labels verified");
  for (const w of [1440, 390]) {
    await page.setViewportSize({ width: w, height: 910 });
    await page.locator("#compare-surf").evaluate((e) => window.scrollTo(0, e.offsetTop - 100));
    const row = page.locator(".story table tbody tr").first();
    await row.hover();
    const metrics = await row.evaluate((e) => ({
      bg: getComputedStyle(e).backgroundColor,
      pad:
        parseFloat(getComputedStyle(e.querySelector("th")).paddingLeft) +
        parseFloat(getComputedStyle(e).paddingLeft),
    }));
    assert.ok(metrics.pad >= 12 && metrics.bg !== "rgba(0, 0, 0, 0)");
  }
  await page.setViewportSize({ width: 1440, height: 925 });
  const labels = await page.locator("figure .bar b, .multiples b").allTextContents();
  assert.deepEqual(
    labels.map((s) => parseFloat(s.replaceAll(",", ""))),
    expected,
  );
  assert.equal(await page.locator(".story h2").count(), 6);
  assert.equal(await page.locator(".story h3").count(), 6);
  console.log("Chart data verified. Opening the examples.");
  for (const summary of await page.locator("details.examples summary").all()) {
    await summary.focus();
    await page.keyboard.press("Enter");
  }
  assert.equal(await page.locator(".examples[open]").count(), 5);
  assert.equal(await page.locator(".examples a:visible").count(), 69);
  const scenarios = page.locator(".scenarios input");
  const values = async () => page.locator(".estimate:visible dd").allInnerTexts();
  assert.deepEqual(await values(), ["2,285 posts", "19,963 posts"]);
  await scenarios.nth(1).focus();
  await page.keyboard.press("ArrowLeft");
  assert.deepEqual(await values(), ["225 posts", "2,730 posts"]);
  await page.getByText("High", { exact: true }).first().click();
  assert.deepEqual(await values(), ["11,558 posts", "87,032 posts"]);
  console.log("Estimate selector click and keyboard passed");
  await page.locator('.contents nav a[href="#the-steam-disconnect"]').click();
  await page.waitForSelector('.contents [href="#the-steam-disconnect"][aria-current]');
  assert.ok(
    await page
      .locator("#the-steam-disconnect")
      .evaluate((e) => Math.abs(e.getBoundingClientRect().top) < 30),
  );
  await page.locator(".return").click();
  assert.ok(await page.evaluate(() => scrollY < 70));
  for (const s of await page.locator(".title-frames summary").all()) await s.click();
  for (const w of [
    320, 337, 673, 680, 360, 375, 390, 414, 480, 600, 740, 768, 769, 820, 880, 992, 993, 1024, 1280,
    1440, 1920,
  ]) {
    await page.setViewportSize({ width: w, height: 860 });
    await page.evaluate(() => document.fonts.ready);
    const layout = await page.evaluate(() => {
      const bad = [
        ...document.querySelectorAll(
          ".story table,.story td,.story th,.chart,.chart b,.chart .axis span,.story a,.masthead,.story p,.contents a,.examples,.comparison,.comparison-item,.comparison img,.comparison blockquote,.story mark,.post-credit,.frame-credit,.harbor-evidence,.sky-split,.post-lines p,.post-lines q,.post-lines a",
        ),
      ]
        .filter((e) => {
          if (e.closest("thead") && getComputedStyle(e.closest("thead")).clipPath !== "none")
            return false;
          const r = e.getBoundingClientRect();
          return (
            r.left < -1 ||
            r.right > innerWidth + 1 ||
            (e.matches(".story table,.story td,.story th,.chart") &&
              e.scrollWidth > e.clientWidth + 1)
          );
        })
        .map((e) => [e.tagName, e.className, e.innerText.slice(0, 45)]);
      for (const comp of document.querySelectorAll(".comparison")) {
        const pics = [...comp.querySelectorAll(".frame")].map((i) => i.getBoundingClientRect());
        if (innerWidth > 672 && Math.abs(pics[0].top - pics[1].top) > 1)
          bad.push(["imgs", comp.id, pics[0].top, pics[1].top]);
        for (const item of comp.querySelectorAll(".comparison-item")) {
          const q = item.querySelector("blockquote");
          if (!q) continue;
          const gap =
            item.querySelector(".frame").getBoundingClientRect().top -
            q.getBoundingClientRect().bottom;
          if (gap < 8 || q.scrollWidth - q.clientWidth > 1)
            bad.push([comp.id, gap, q.scrollWidth, q.clientWidth]);
        }
      }
      const keys = [...document.querySelectorAll("#compare-sun .game-keys")];
      for (const k of keys) {
        const c = [...k.children].map((e) => e.getBoundingClientRect());
        if (c[0].top !== c[2].top) bad.push(["keywrap", innerWidth, c[0].top, c[2].top]);
      }
      const pos = keys.map((k) =>
        [...k.children].map((e) => e.getBoundingClientRect().left - k.getBoundingClientRect().left),
      );
      if (pos[0].some((x, i) => Math.abs(x - pos[1][i]) > 1)) bad.push(["key alignment", pos]);
      return {
        bad,
        scroll: document.body.scrollWidth,
        titleHeight: Math.round(
          document.querySelector("h1").clientHeight /
            parseFloat(getComputedStyle(document.querySelector("h1")).lineHeight),
        ),
      };
    });
    if (layout.bad.length || layout.scroll !== w || layout.titleHeight !== 2)
      console.log(w, layout);
    assert.deepEqual(layout.bad, []);
    assert.equal(layout.scroll, w);
  }
  await page.setViewportSize({ width: 390, height: 844 });
  await page.locator(".contents summary").click();
  await page.locator('.contents nav a[href="#visual-fingerprints"]').click();
  assert.ok(
    await page.locator("#visual-fingerprints").evaluate((e) => e.getBoundingClientRect().top < 35),
  );
  await page
    .locator(".examples")
    .first()
    .evaluate((e) => window.scrollTo(0, e.offsetTop - 30));
  await page.locator(".scenarios label").first().click();
  assert.deepEqual(await values(), ["225 posts", "2,730 posts"]);
  console.log("21 widths and mobile navigation passed. Browser errors", errors);
  assert.deepEqual(errors, []);
}

run().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
