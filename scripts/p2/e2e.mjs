import { chromium } from "playwright";
import assert from "node:assert/strict";
import { pathToFileURL } from "node:url";
import { resolve } from "node:path";

const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
const errors = [];
page.on("pageerror", error => errors.push(error.message));
try {
  await page.goto(pathToFileURL(resolve("prototypes/p2/index.html")).href);
  await page.getByRole("heading", { name: "Penerimaan Barang" }).waitFor();
  const views = ["grn", "sales", "fefo", "ar", "tax", "equipment"];
  for (const view of views) {
    await page.locator(`.nav[data-view="${view}"]`).click();
    await page.locator(`#${view}:not(.hidden)`).waitFor();
  }
  await page.locator('.nav[data-view="fefo"]').click();
  const fefoRows = page.locator("#fefo tbody tr");
  assert.equal(await fefoRows.count(), 4);
  assert.match(await fefoRows.nth(0).innerText(), /BATCH-2401/);
  assert.match(await fefoRows.nth(1).innerText(), /BATCH-2408/);
  assert.match(await fefoRows.nth(2).innerText(), /BATCH-2390/);
  await page.locator('.nav[data-view="ar"]').click();
  await page.locator("#agingFilter").selectOption("late");
  assert.equal(await page.locator("#arTable tbody tr:not(.hidden)").count(), 1);
  assert.match(await page.locator("#arTable tbody tr:not(.hidden)").innerText(), /INV-2026-0742/);
  await page.locator("#agingFilter").selectOption("current");
  assert.equal(await page.locator("#arTable tbody tr:not(.hidden)").count(), 1);
  await page.locator('.nav[data-view="tax"]').click();
  await page.getByRole("button", { name: "Prepare Export" }).click();
  await page.getByText(/tidak mengunggah ke Coretax/).waitFor();
  await page.locator('.nav[data-view="equipment"]').click();
  await page.getByRole("button", { name: "Log Service Visit" }).click();
  await page.getByText(/aksi simulasi, belum tersimpan/).waitFor();
  await page.setViewportSize({ width: 390, height: 844 });
  await page.locator('.nav[data-view="sales"]').click();
  const width = await page.evaluate(() => document.documentElement.clientWidth);
  const scrollWidth = await page.evaluate(() => document.documentElement.scrollWidth);
  const overflowNodes = await page.evaluate(() => [...document.querySelectorAll("body *")].map(el => { const r = el.getBoundingClientRect(); return {tag: el.tagName, id: el.id, className: String(el.className || "").slice(0,100), text: (el.textContent || "").trim().slice(0,55), left: Math.round(r.left), right: Math.round(r.right), width: Math.round(r.width), scrollWidth: el.scrollWidth, overflowX: getComputedStyle(el).overflowX}; }).filter(x => x.right > innerWidth + 1 || x.left < -1).sort((a,b) => b.right-a.right).slice(0,20));
  console.log("MOBILE_OVERFLOW_NODES=" + JSON.stringify(overflowNodes));
  assert.ok(scrollWidth <= width + 1, `horizontal page overflow: ${scrollWidth} > ${width}`);
  assert.deepEqual(errors, [], `browser errors: ${errors.join("; ")}`);
  console.log("PASS: six-view navigation, FEFO ordering/blocked lot visibility, AR filters, tax safety message, action feedback, mobile viewport and zero browser errors");
} finally {
  await browser.close();
}
