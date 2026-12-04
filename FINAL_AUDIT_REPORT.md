# Thorat Homeopathy Clinic production audit

**4 December 2026 · develop · baseline e1f1ffb**

**Verdict — CONDITIONALLY READY.** The static release builds locally and serves the homepage, treatment directory, all 51 condition pages and a branded error page. Both appointment forms passed the WhatsApp draft tests. Launch still requires the clinic’s approved domain, a build using that domain, and verification of the actual hosting configuration. No patient request was sent during testing.

## Findings and corrections

| Severity | Finding | Correction and verification |
|---|---|---|
| High | The repository could export condition pages but had no production homepage. Publishing the repository root would also publish development files. | Added a static release builder shared with local preview. Built and served 54 HTML documents locally. The artifact contains public assets, includes its hosting configuration, and excludes project source and audit files. Builds refuse to overwrite a populated destination. |
| High | Resizing the homepage from desktop to phone left a 1280 px document at viewport widths of 320, 375 and 390 px during the baseline check. | Removed the old Elementor width calculations and scroll-based header reparenting. The rounded header now uses native sticky positioning. The final responsive matrix had zero document-width overflows. |
| High | The hero depended on a large externally hosted photograph. Mobile median LCP exceeded nine seconds. | Used the clinic’s existing source photo to generate two local, appropriately cropped WebP sizes. The image is prioritized, has intrinsic dimensions, and selects a source for the available width. Median LCP fell to 2.40 seconds. |
| Medium | Font requests were duplicated across snippets. Brand assets had no favicon and the logo was oversized for its display size. | Self-hosted the existing variable font families with their licenses and fallbacks. Added a smaller version of the supplied seal and a favicon. Compared the rendered mark, header, text wrapping and hero at phone, tablet and desktop sizes. |
| Medium | The homepage lacked a main landmark and skip link. Some accessible link names omitted visible text. | Added a main landmark and visible-on-focus skip link, retained native link names on treatment cards, and provided normal anchor destinations for booking controls. Verified keyboard navigation, dialog dismissal and focus restoration. |
| Medium | The homepage title described a preview. The site lacked a complete production metadata and indexing configuration. | Added unique titles, descriptions, local clinic structured data, sharing metadata, production canonicals, robots and sitemap generation. Review builds mark pages noindex. The 404 page stays outside the sitemap. |
| Medium | Five unconfigured reels produced an animated rail with unavailable controls. YouTube catalogue failure silently hid the library. | The reels section offers the real clinic profile until a reel has a usable URL. The existing carousel and controls activate when media is supplied. YouTube loads near the viewport, retains the channel link and displays a status message when the catalogue cannot load. Both states were exercised. |
| Medium | Production error handling, cache policy, compression and security headers had no release configuration. | Added Apache-compatible configuration. Checked a true 404, canonical directory redirect, gzip delivery, cache policy, content type protection, referrer policy, framing and content security headers on a local Apache server. |
| Low | Some layout and navigation code still supported boxed widget wrappers. Local preview and release could diverge. | Extracted reusable header, styles and scripts. Shared the page assembly and head metadata. Added regression tests for page structure, links, forms, media and release modes. |

## Measured homepage performance

Three mobile Lighthouse 13.6.0 runs per version in Chrome. Values below are medians. The baseline used the original Python preview, including its external assets. The final measurements used the static release on local Apache with the shipped compression and cache settings. These numbers include both delivery and frontend improvements.

| Measurement | Before | After |
|---|---:|---:|
| Performance | 74 | 98 |
| Accessibility | 99 | 100 |
| Best Practices | 96 | 100 |
| SEO | 82 | 100 |
| First contentful paint | 1.78 s | 1.05 s |
| Largest contentful paint | 9.03 s | 2.40 s |
| Cumulative layout shift | 0 | 0 |
| Total blocking time | 0 ms | 0 ms |
| Transferred resources | 1,559 KiB | 354 KiB |

**Lab performance — PASS. Field Core Web Vitals and INP — NOT VERIFIED.** The baseline performance scores ranged from 65 to 74. All three final runs scored 98. No production traffic dataset exists in this audit. Total blocking time is a separate lab measurement.

## Coverage and evidence

| Audit category | Status | Evidence or limit |
|---|---|---|
| UI, typography, icons and brand | PASS | Reviewed before/after browser screenshots and individual final sections. The clinic palette, fonts, doctor photograph, original logo artwork and two-column phone treatment grid are retained. Compared directory, detail and appointment layouts. |
| Section and interaction design | PASS | Inspected navigation, hero, clinic contact and directions, treatments, Instagram, doctor introduction, YouTube, inline booking, popup and footer. Verified the no-media Instagram state and YouTube load error. |
| Responsive layout | PASS | Chrome 158 and WebKit 27.2 rendered homepage, directory, representative detail pages and error page at 320, 375, 390, 430, 540, 667, 768, 844, 941, 1024, 1151, 1280, 1440, 1920 and 2560 px. Included short landscape windows. All 51 detail routes also passed width checks at 320, 768 and 1440 in Chrome. |
| Frontend and static build | PASS | Parsed all 54 exported HTML documents with html5lib with zero parse errors. Checked JavaScript syntax, unique page titles and IDs, main headings, image alternatives, source paths, link destinations, fragments and sitemap membership. Browser regression runs reported no uncaught page errors. |
| Booking and navigation | PASS | Exercised menu, sticky header, skip link, clinic and hero buttons, deep-linked popup, condition-page booking and return focus. Both forms rejected invalid phone/date/consent combinations. A valid leap-day request produced the correct contact number, name, visit type, DD/MM/YYYY date, session and consent in an intercepted WhatsApp draft. The no-JavaScript path provides the clinic phone number. |
| Media and external links | PARTIAL | YouTube category filters, scrolling, pagination, player open/close, focus restoration, 503 fallback and all 297 catalogue thumbnail URL checks passed. Checked the 55 unique source/contact/channel URLs collected from the condition data and sections. The Instagram profile returned HTTP 200. A response code verifies reachability only. Reel movement, hover pause, controls, reduced motion and playback error were tested using fixture URLs. Actual clinic reel files are pending. Live playback of every third-party video and external app delivery are unverified. |
| Backend, database, accounts, payments and APIs | NOT APPLICABLE | Static site with a same-origin catalogue file. No server-side booking endpoint, authentication, database, file upload, payment, session store or migration. |
| Application security | PASS | Reviewed form and media code, public data, URL handling, headers and release contents. Patient input is encoded into the deliberate WhatsApp handoff. The app writes no patient record to a server, cookie or browser storage. Gitleaks 8.30.1 found no credential matches in scanned Git history or the generated release. Static runtime uses browser APIs and the Python build uses the standard library. Hosting-account and provider controls remain outside this result. |
| Accessibility | PARTIAL | The recorded axe WCAG A/AA checks found zero violations on six representative views, the open appointment dialog and loaded video library. Tested keyboard, consent, labels, focus, and reduced motion. VoiceOver/TalkBack sessions, physical assistive devices and a full manual WCAG 2.2 conformance assessment were not performed. |
| SEO and local discovery | PARTIAL | Local release checks passed for 53 indexable URLs, a distinct noindex 404, social image and local clinic schema. A reserved test hostname exercised absolute URL generation. Live canonicals, indexing and search engine discovery require the actual clinic domain. |
| Cross-browser and devices | PARTIAL | Passed actual desktop Chrome and Playwright WebKit engine runs. iPhone 13 and Pixel 7 touch profiles opened the appointment popup and exercised the form. These were emulations. Safari WebDriver reported remote automation disabled. Firefox failed to initialize its profile and an alternate Firefox build timed out starting its content process. Edge was unavailable. Native Safari, Firefox, Edge and physical devices are **NOT VERIFIED**. |
| Automation and visual review | PASS | Release tests, browser interaction tests, route crawl, fault injection, screenshots and Lighthouse reruns were executed. Requests to WhatsApp and the test player were intercepted. Local browser evidence is linked below. |
| Deployment package | PASS | Built and served the static files through Apache, checked 200/301/404 responses, tested fresh production-origin and noindex builds, and verified the nonempty-output guard. No install, database, or server-side application is needed on the host. |
| Live hosting and Git delivery | NOT VERIFIED | Git origin points to the supplied private repository. Development work stayed on develop. No live domain, certificate, Hostinger settings, deployment pipeline or public production release was tested or modified. |
| Design system | PASS | Reused existing section styles and standardized shared brand colors, fonts, focus treatment and sticky positioning. Compared actual screens across breakpoints. |

**Screenshot evidence:** [phone, 390 px](audit/screenshots/390.webp) · [tablet, 768 px](audit/screenshots/768.webp) · [desktop, 1440 px](audit/screenshots/1440.webp). Full source captures, baseline comparisons and machine-readable Lighthouse reports are retained locally under `.tmp/audit/`.

## Files changed

| Area | Files |
|---|---|
| Homepage, navigation and sections | `Coastal Teal - Elementor.html`, `Coastal Teal - Instagram Reels Elementor.html`, `sections/header.html`, `sections/our-clinic.html`, `sections/doctor.html`, `sections/youtube.html`, `sections/appointment.html`, `sections/site-footer.html` |
| Styles and behavior | `assets/css/brand.css`, `assets/css/hero.css`, `assets/css/reels.css`, `assets/css/treatments.css`, `assets/js/navigation.js`, `assets/js/reels.js`, `assets/js/appointment.js`, `assets/js/youtube.js` |
| Visual assets | `assets/images/brand/clinic-seal-128.webp`, `assets/images/brand/favicon.png`, `assets/images/doctor/consultation-640.webp`, `assets/images/doctor/consultation-1200.webp` |
| Typography | `assets/fonts/bricolage-grotesque-latin.woff2`, `assets/fonts/dm-sans-latin.woff2`, `assets/fonts/Bricolage-LICENSE.txt`, `assets/fonts/DM-Sans-LICENSE.txt` |
| Preview and packaging | `scripts/build.py`, `scripts/site_head.py`, `scripts/site_pages.py`, `scripts/conditions.py`, `scripts/preview.py`, `hosting.htaccess` |
| Tests, documentation and screenshots | `tests/test_release.py`, `tests/browser.cjs`, `README.md`, `FINAL_AUDIT_REPORT.md`, and the three linked screenshots |

## Release requirements and remaining work

1. Confirm the public HTTPS hostname and target document root. Build the approved revision with that origin and a fresh output directory. The README contains the exact commands.
2. After deployment authorization, publish the generated files including `.htaccess`. Verify HTTPS and redirects, public canonical URLs, sitemap, security headers, and custom 404 on Hostinger. A source-only Git checkout does not produce the release.
3. Supply approved MP4s and Instagram permalinks to launch the moving reel rail. Until then the section links to the clinic profile. The appointment form lets the patient review the draft and tap Send in WhatsApp. The clinic confirms availability separately.
4. Complete the unverified browser/device and assistive-technology checks and measure field vitals once production traffic is available.
