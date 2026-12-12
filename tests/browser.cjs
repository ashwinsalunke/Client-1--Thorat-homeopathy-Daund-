// Run against the built site with Playwright supplied by the QA environment.
const assert = require("node:assert/strict");
const { chromium, firefox, webkit } = require("playwright");
const base = process.env.CLINIC_TEST_URL || "http://127.0.0.1:8000";
const engine = process.env.CLINIC_ENGINE || "chrome";
assert.ok(["localhost", "127.0.0.1"].includes(new URL(base).hostname));

async function checkBooking(page, container, variant) {
  const form = page.locator(container + " form");
  const field = name => form.locator('[name="' + name + '"]');
  assert.equal(await form.evaluate(f => f.checkValidity()), false);
  await field("fullName").fill("QA & Test");
  await field("phone").fill("111");
  assert.equal(await field("phone").evaluate(e => e.validity.valid), false);
  await field("phone").fill("9000000000");
  await field("session").last().check();
  if (variant === "Follow-up") await field("consultation").last().check();
  await field("day").fill("30");
  await field("month").fill("02");
  await field("year").fill("2096");
  await field("contactConsent").check();
  for (const [day, year] of [["30", "2096"], ["29", "2095"], ["01", "2000"]]) {
    await field("day").fill(day);
    await field("year").fill(year);
    await form.locator("[type=submit]").click();
    assert.equal(await field("day").evaluate(e => e.validity.customError), true);
  }
  await field("day").fill("29");
  await field("year").fill("2096");
  await field("contactConsent").uncheck();
  assert.equal(await form.evaluate(f => f.checkValidity()), false);
  await field("contactConsent").check();
  let destination;
  await page.route("https://wa.me/**", async route => {
    destination = new URL(route.request().url());
    await route.fulfill({ status: 200, contentType: "text/html", body: "<title>Local test</title>" });
  });
  await form.locator("[type=submit]").click();
  await page.waitForURL("https://wa.me/**");
  assert.equal(destination.pathname, "/919860657166");
  const draft = destination.searchParams.get("text");
  for (const value of ["QA & Test", "+91 9000000000", variant, "29/02/2096", "Evening", "Contact consent: Yes"]) {
    assert.ok(draft.includes(value), value);
  }
  await page.unroute("https://wa.me/**");
}

async function main() {
  const browser = await ({chrome: chromium, firefox, webkit})[engine].launch(engine === "chrome" ? {channel:"chrome"} : {});
  try {
    const page = await browser.newPage({viewport:{width:390,height:844},reducedMotion:"reduce"});
    page.setDefaultTimeout(10000);
    const errors = [];
    page.on("pageerror", err => errors.push(err.message));
    await page.goto(base);
    if (engine === "webkit") await page.locator(".site-skip").focus();
    else await page.keyboard.press("Tab");
    assert.equal(await page.locator(".site-skip").evaluate(e => e === document.activeElement), true);
    await page.keyboard.press("Enter");
    assert.equal(await page.evaluate(() => document.activeElement.id), "content");
    const faq = page.locator("#clinic-faq");
    assert.ok(await faq.evaluate(section => section === section.parentElement.lastElementChild
      && section.parentElement.nextElementSibling.matches(".site-footer")));
    const questions = faq.locator("details");
    assert.equal(await questions.count(), 9);
    assert.equal(await faq.locator("details[open]").count(), 0);
    assert.equal(await questions.last().getAttribute("lang"), "mr-IN");
    await questions.first().locator("summary").press("Enter");
    assert.equal(await questions.first().evaluate(el => el.open), true);
    await questions.nth(1).locator("summary").click();
    assert.equal(await questions.first().evaluate(el => el.open), false);
    assert.equal(await questions.nth(1).evaluate(el => el.open), true);
    await questions.nth(1).locator("summary").press("Space");
    assert.equal(await faq.locator("details[open]").count(), 0);

    const call = page.getByRole("link", {name:"Call the clinic at +91 98606 57166", exact:true});
    assert.equal(await call.getAttribute("href"), "tel:+919860657166");
    assert.equal(await call.evaluate(el => getComputedStyle(el).position), "fixed");
    assert.equal(await call.locator("svg").evaluate(el => getComputedStyle(el).animationName), "none");

    for (const [selector, image] of [
      [".clinic__photo img", "thorat-modern-homeopathy-exterior"],
      [".doctor-profile__portrait img", "dr-ranjit-thorat-clinic-portrait"]
    ]) {
      const photo = page.locator(selector);
      await photo.scrollIntoViewIfNeeded();
      assert.ok(await photo.evaluate(async img => {
        await img.decode();
        return img.naturalWidth > 0;
      }));
      assert.ok((await photo.getAttribute("src")).includes(image));
    }
    await page.locator(".tc-header").scrollIntoViewIfNeeded();
    const menu = page.locator(".tc-menu");
    await menu.locator("summary").click();
    await menu.getByText("Our clinic", {exact:true}).click();
    await page.waitForURL("**/#our-clinic");
    assert.equal(await menu.evaluate(e => e.open), false);
    await menu.locator("summary").click();
    await menu.locator("[data-appointment-open]").click();
    await page.keyboard.press("Escape");
    await page.waitForFunction(() => document.activeElement === document.querySelector(".tc-menu summary"));
    assert.ok((await page.locator(".tc-header").boundingBox()).y < 20);

    for (const selector of [".tc-button",".clinic__button--book"]) {
      await page.locator(selector).click();
      await page.locator("#appointment[open]").waitFor();
      await page.locator("[data-appointment-close]").click();
    }
    await checkBooking(page,"#book-appointment","First Visit");
    await page.goto(base + "/conditions/acne/");
    await page.locator("[data-appointment-open]").click();
    await checkBooking(page,"#appointment","Follow-up");
    await page.goto(base + "/conditions/cancer/");
    assert.equal(await page.locator("[data-appointment-open]").count(),0);
    await page.goto(base + "/#appointment");
    await page.locator("#appointment[open]").waitFor();
    await page.keyboard.press("Escape");
    await page.locator("#youtube").scrollIntoViewIfNeeded();
    for (const category of ["popular","shorts","live","videos"]) {
      const tab = page.locator('[data-video-category="'+category+'"]');
      await tab.click();
      assert.equal(await tab.getAttribute("aria-pressed"), "true");
      assert.ok(await page.locator("[data-video-id]").count() > 0);
    }
    await page.locator('[data-video-page="1"]').click();
    assert.match(await page.locator("[data-video-range]").innerText(), /^13/);
    await page.locator('[data-video-page="-1"]').click();
    await page.locator('[data-video-scroll="1"]').click();
    await page.waitForFunction(() => document.querySelector("#clinic-video-rail").scrollLeft > 0);
    await page.locator('[data-video-scroll="-1"]').click();
    await page.route("https://www.youtube-nocookie.com/**", r => r.fulfill({contentType:"text/html",body:"<title>Test player</title>"}));
    const card = page.locator("[data-video-id]").first();
    const id = await card.getAttribute("data-video-id");
    await card.click();
    const player = page.locator(".clinic-videos__dialog[open]");
    assert.ok((await player.locator("iframe").getAttribute("src")).includes("/embed/"+id));
    assert.equal(await player.locator("[data-video-watch]").getAttribute("href"),"https://www.youtube.com/watch?v="+id);
    await player.getByRole("button",{name:"Close video"}).click();
    await page.waitForFunction(()=>!document.querySelector("[data-video-player] iframe"));
    assert.equal(await card.evaluate(e=>e === document.activeElement),true);
    await page.route("**/youtube-catalogue.json",r=>r.fulfill({status:503,body:"Unavailable"}));
    await page.goto(base + "/?test=failure#youtube");
    await page.locator("[data-video-error]").waitFor();
    assert.ok(await page.locator(".clinic-videos__channel").isVisible());
    assert.ok(await page.locator(".tr-account").isVisible());
    const reels = page.locator(".tr-card:not([aria-hidden])");
    assert.equal(await reels.count(), 5);
    for (const reel of await reels.all()) {
      const permalink = await reel.locator(".tr-instagram").getAttribute("href");
      assert.match(permalink, /^https:\/\/www\.instagram\.com\/dr_ranjitthorat\/reel\/[\w-]+\/$/);
      await reel.locator(".tr-play").click();
      await page.waitForFunction(() => document.querySelector(".tr-dialog[open] video")?.currentTime > 0);
      await page.locator(".tr-close").click();
    }
    assert.deepEqual([...new Set(await page.locator('a[href^="tel:"]').evaluateAll(links=>links.map(a=>a.getAttribute("href"))))],["tel:+919860657166"]);
    assert.equal(await page.locator(".clinic__directions").getAttribute("href"),"https://maps.app.goo.gl/BMD7MJegjeVFtAm37");
    const missing = await page.goto(base+"/missing-clinic-page");
    assert.equal(missing.status(),404);
    assert.equal(await page.locator("h1").innerText(),"Page not found");
    assert.deepEqual(errors,[]);
    console.log(engine + " passed keyboard, navigation, booking, draft content, video library, error and external destination checks.");
  } finally { await browser.close(); }
}
main().catch(error=>{console.error(error);process.exitCode=1;});
