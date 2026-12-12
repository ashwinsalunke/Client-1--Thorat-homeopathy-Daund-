# Technical and local SEO audit

**Thorat Modern Homeopathy · 12 December 2026**

The site uses HTML, CSS and JavaScript with a Python static build. I audited the `develop` baseline at `b449292`, the public Hostinger demo and the older PHP site on the expected production domain. The implementation is available for local review on `develop`. GitHub publishing, the Hostinger cutover and Google account changes are pending approval.

## Findings and changes

| Finding | Implementation |
| --- | --- |
| The baseline already generated canonical URLs and a sitemap for release builds. Sitemap discovery assumed each `index.html` was eligible. | Production discovers self-canonical HTML pages and excludes pages with indexing restrictions or refresh redirects. The build writes `sitemap.xml` and its absolute reference in `robots.txt` from one configured origin. |
| The demo had a page-level `noindex` directive. The release had no fallback for alternate hosts. | Review builds use both page-level `noindex, follow` and an HTTP header. Production rules add the header to responses on other hostnames. Both allow crawler access so crawlers can read the directive. |
| The homepage had basic clinic markup. Condition pages had visible breadcrumbs and unique descriptions. | Production now emits linked Schema.org entities, breadcrumb markup and full page-level social metadata. The share image uses the clinic’s interior photo. |
| Useful condition URLs already existed. Several priority topics had only a short summary and one preparation paragraph. | Nine priority topics now have specific visit-preparation guidance and contextual links. The directory and all 51 topic URLs continue to work. Diabetes and heart disease now use the same medical-care-first presentation as cancer, tuberculosis and kidney failure. |
| The legacy site has PHP paths and different contact information. Its `robots.txt`, `sitemap.xml` and `sitemap_index.xml` returned 404 during the audit. | The release includes 33 proposed legacy redirects. The local section uses Daund taluka and Pune district and can list additional towns once the owner confirms them. |
| There was no privacy page or configurable Search Console and event tracking setup. | A privacy page explains the WhatsApp handoff and optional usage counts. Verification and analytics have separate opt-in settings. |

The homepage and all public routes use `en-IN`. The release check covers descriptive titles, distinct descriptions, heading levels, canonical paths, descriptive alternative text on informative photos, and links to page sections and assets. Production social cards share a 1,200 × 630 JPEG of the consultation room. [Google sitemap guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) · [Google indexing controls](https://developers.google.com/search/docs/crawling-indexing/block-indexing)

## Search intent and target pages

| Search intent | Target |
| --- | --- |
| Homeopathy clinic or homeopathic clinic in Daund, Thorat Modern Homeopathy, Thorat Homeopathy Clinic Daund | `/` |
| Homeopathy doctor in Daund, BHMS doctor in Daund, Dr. Ranjit Thorat Daund | `/#doctor` on the canonical homepage |
| Homeopathy consultation in Daund | `/#book-appointment` on the canonical homepage |
| Homeopathy clinic in Daund taluka or Pune district | `/#our-clinic` and the visit information on the canonical homepage |
| “Best” or “near me” queries | Homepage and Google Business Profile. The address, hours, qualifications and directions answer this intent. |
| Skin concerns, acne, hair concerns, allergies | `/conditions/skin-conditions/`, `/conditions/acne/`, `/conditions/hair-concerns/`, `/conditions/allergies/` |
| Digestive concerns, migraine, sinus symptoms, joint pain, general health | `/conditions/digestive-conditions/`, `/conditions/headache-and-migraine/`, `/conditions/sinusitis/`, `/conditions/arthritis/`, `/conditions/general-health/` |
| Browse patient information by topic | `/conditions/` |

The visit section uses the confirmed Daund location. Add Patas, Kedgaon, Yavat, Kurkumbh, Varvand, Kasti, Gopalwadi, Girim, Rahu and Shrigonda to `confirmed_areas` in [the local configuration](content/local-seo.json) as the owner confirms them. Treat the list as where patients travel from. The site represents one clinic location. [Pune district records](https://pune.gov.in/en/vatan-orders/) · [Google Business Profile guidelines](https://support.google.com/business/answer/3038177)

## Business Profile and owner verification

| Field | Evidence and follow-up |
| --- | --- |
| Name | Use the real-world name, Thorat Modern Homeopathy, from the clinic’s signage and website. The supplied Maps pin resolves to a listing titled “Thorat modern Homeopathy, clinic.” Check how the owner wants the listing name to match the signs. |
| Address | The new site uses Janta Colony, opposite Deshmukh Garaj, Daund, Maharashtra 413801. The old site's Daund contact entry uses Sahyadri Heights, opposite the SRPF Group 5 gate, near Rajdhani Hotel. Confirm which address receives patients and whether the old entry needs correcting. |
| Phone and WhatsApp | The new site uses the owner-supplied +91 98606 57166 for both. The old homepage’s call and WhatsApp actions use +91 75880 72127 and its contact page lists multiple numbers. Verify which ones remain active and set the current primary number in the Business Profile. |
| Pin and hours | The existing Maps link resolves to **18.4579208, 74.5755585**. Verify the pin at the clinic entrance. The new site displays Mon–Sat 12:00–16:00 and 19:00–21:00, with Sunday by prior appointment. Compare those times and any special hours with the owner’s active Profile settings. |
| Doctor and registration | The National Commission for Homoeopathy's Maharashtra register lists Dr. Ranjit B. Thorat's BHMS (2005), State Registration 43143 and National Registration NRH/0011472. Confirm the current registration status, clinic roster and exact PG HOM institution and credential wording. |

The legacy contact conflict is directly visible on the old website. The map pin identifies the clinic listing, and the linked public directory includes the Deshmukh Garaj landmark. Managed Business Profile fields, ownership, hours and any duplicate listings still need review in the owner’s account. Update the Profile website to the approved canonical URL at cutover. [Legacy contact page](https://thoratmodernhomeopathy.com/contact-us.php) · [Clinic map pin](https://maps.app.goo.gl/BMD7MJegjeVFtAm37) · [Public clinic listing](https://www.bharatibiz.com/en/thorat-modern-homeopathy-clinic-098606-57166) · [Official registration record](https://nch.org.in/upload/Maharashtra.pdf#page=111)

## Structured data and healthcare review

The homepage graph includes `MedicalClinic`, `Person`, `WebSite` and `WebPage`. Canonical IDs end in `#clinic`, `#doctor`, `#website` and `#webpage`. The clinic and the doctor reference each other. The graph includes the contact number and postal address, the provided map pin, regular sessions, the interior photo and portrait, and the doctor’s published Instagram and YouTube profiles. The regular hours record excludes the by-appointment Sunday slot. `Person` includes BHMS and the public registration numbers. Directory, condition and privacy pages emit `WebPage` and `BreadcrumbList` with their visible navigation trail. Ratings, testimonials and unverified credentials are omitted from markup. [Schema.org MedicalClinic](https://schema.org/MedicalClinic) · [Google Local Business structured data](https://developers.google.com/search/docs/appearance/structured-data/local-business)

- Have the clinician review the nine expanded topics in [visit-questions.json](content/visit-questions.json) and the remaining condition copy in [conditions.json](content/conditions.json). Prioritize serious diseases, urgent symptoms, pregnancy and children’s health. Each topic links to a public medical reference and the site retains the evidence and prescribed-care guidance. Clinician attribution requires the clinician’s approval. [NIH NCCIH evidence overview](https://www.nccih.nih.gov/health/homeopathy)
- Confirm permission to publish clinic media and review any photos, recordings or on-screen material that could identify a patient. The social image uses the empty consultation room.
- Check the clinic’s real handling of WhatsApp messages, including retention, access and deletion, against the privacy copy before publishing.

## Sitemap inventory

The production sitemap contains **54 URLs**, including 51 topic pages. All paths below are relative to `https://thoratmodernhomeopathy.com` when built with `--production`. The XML skips aliases, redirects, errors and `noindex` pages. The project records no reliable per-page modification dates for `lastmod`.

| Page group | Canonical paths |
| --- | --- |
| Main pages | `/`, `/conditions/`, `/privacy/` |
| Skin and hair | `/conditions/skin-conditions/`, `/conditions/acne/`, `/conditions/psoriasis/`, `/conditions/warts/`, `/conditions/hair-concerns/` |
| Breathing and sinuses | `/conditions/colds/`, `/conditions/sinusitis/`, `/conditions/tonsil-problems/`, `/conditions/asthma/` |
| Digestive health | `/conditions/digestive-conditions/`, `/conditions/piles/`, `/conditions/anal-fissures/`, `/conditions/colitis/` |
| Liver and gallbladder | `/conditions/gallbladder-conditions/`, `/conditions/jaundice/`, `/conditions/pancreatitis/` |
| Heart and circulation | `/conditions/high-blood-pressure/`, `/conditions/heart-disease/`, `/conditions/high-cholesterol/` |
| Hormones and metabolism | `/conditions/diabetes/`, `/conditions/thyroid-conditions/`, `/conditions/gland-disorders/` |
| Joints and spine | `/conditions/arthritis/`, `/conditions/rheumatoid-arthritis/`, `/conditions/spine-conditions/` |
| Kidney and bladder | `/conditions/kidney-stones/`, `/conditions/bladder-conditions/`, `/conditions/kidney-failure/` |
| Reproductive health | `/conditions/menstrual-concerns/`, `/conditions/sperm-disorders/`, `/conditions/infertility/` |
| Children and pregnancy | `/conditions/child-health/`, `/conditions/pregnancy-questions/` |
| Fever and infections | `/conditions/fever/`, `/conditions/communicable-illnesses/`, `/conditions/viral-infections/`, `/conditions/typhoid/`, `/conditions/malaria/`, `/conditions/tick-borne-fever/`, `/conditions/dengue/`, `/conditions/tuberculosis/` |
| Cancer information | `/conditions/cancer/` |
| Additional health information | `/conditions/general-health/`, `/conditions/mental-wellness/`, `/conditions/ear-nose-and-throat/`, `/conditions/headache-and-migraine/`, `/conditions/allergies/`, `/conditions/weight-management/`, `/conditions/eye-concerns/`, `/conditions/mens-health/`, `/conditions/womens-health/` |

## Performance and validation

Median of three local Lighthouse 13.6 runs for each device profile and build. Chrome loaded the baseline and release over HTTPS from local Apache with the release compression settings.

| Profile | Performance, before → after | LCP, before → after | CLS, before → after | Total blocking time, after |
| --- | --- | --- | --- | --- |
| Mobile | 96 → 98 | 2.70 s → 2.48 s | 0 → 0 | 0 ms |
| Desktop | 100 → 100 | 0.60 s → 0.66 s | 0.001 → 0.001 | 0 ms |

Lighthouse accessibility and SEO both scored 100 on the homepage in both profiles. Lab interaction timing peaked at 48 ms across the sampled mobile navigation, booking, video and carousel actions at 4× CPU slowdown. Use real-user data after launch to evaluate the 75th percentile for LCP, INP and CLS. [Core Web Vitals](https://web.dev/articles/vitals) · [Interaction to Next Paint](https://web.dev/articles/inp)

The homepage bundle groups its styles into one request. A responsive preload starts the hero AVIF early, with WebP fallback. Local WOFF2 fonts retain `font-display: swap`. The browser loads reel covers near the section and streams reel video when selected. YouTube keeps its near-section catalogue load and click-to-play iframe. Server headers cache AVIF and MP4 alongside the other static assets.

| Check | Result |
| --- | --- |
| Build and regression suite | Nine Python tests passed. These cover missing or duplicate metadata, headings, links, assets, schema references, crawler directives, redirect targets and optional build settings. JavaScript and PHP syntax checks passed. |
| HTTP crawl | All 54 production URLs returned 200 with the expected canonical and no staging directive. All 54 review pages and production responses served on the temporary-host alias carried `noindex`. The review build had no sitemap. The custom missing-page response returned 404. |
| Structured data | All 54 production graphs passed checks against Schema.org types, property domains and linked entity ranges. |
| Redirects and assets | All 33 legacy rules and seven canonical redirect cases passed on local Apache. All 55 output asset URLs responded. All five MP4s supported range requests. Internal links, section anchors and responsive image paths resolved. |
| Medical references | All 53 distinct URLs for condition sources, general evidence and registration responded. Four WHO URLs required a browser user agent. |
| Browser and booking | Chrome and WebKit passed the existing keyboard, navigation, appointment, reels and YouTube tests. The booking tests intercepted the WhatsApp draft locally and checked its destination, date, session and contact details. Chrome checked all 54 pages at 320, 390, 768 and 1,440 px. |
| Analytics privacy | Browser QA confirmed opt-in, withdrawal and the four allowlisted event labels. Local requests tested the relay’s origin and input checks and its response when credentials are absent. Live Analytics delivery awaits account configuration. |

## Domain migration and cutover

1. Export the old indexed URL and click inventory from Search Console when the owner grants access. Compare it with [the 33 legacy redirects](content/legacy-redirects.json). The crawl reviewed 36 reachable HTML URLs on the legacy site, including its homepage. The proposed rules cover the linked PHP landing pages and 27 treatment IDs with relevant destinations. Some condition URLs map to a broader topic.
2. Review `/blogs.php` and `/treatment-view.php?treatmentid=15` before migration. The blog page had no article links. The varicose veins page has no direct equivalent. Keep URLs with meaningful traffic by preserving or writing a useful, clinically reviewed equivalent where appropriate. The current release returns 404 for these two paths and for unknown treatment IDs. [Google site migration guidance](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)
3. Back up the legacy files, database and current redirects. Get owner approval for the address, phone, opening hours, proposed mappings and patient-facing copy. Build from the approved source revision with `python3 scripts/build.py .tmp/production --production`. Use a fresh output path. The default production origin is configurable in [local-seo.json](content/local-seo.json) or can be overridden with `--origin`.
4. After authorization, link Hostinger to the approved, built production artifact on the GitHub delivery branch. Set the canonical site's document root to `public_html`. Include the generated `.htaccess`, `robots.txt` and `sitemap.xml`. Keep staging on its own review artifact. [Hostinger Git deployment](https://www.hostinger.com/support/1583302-how-to-deploy-a-git-repository-in-hostinger/)
5. On the production domain, test HTTPS, both hostname variants, directory slashes, old query-string URLs, booking and the output sitemap. Verify every redirect lands at its intended URL. Check the public headers and clear any old host cache as needed. Keep successful migration redirects in place for at least one year. [Google site migration guidance](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) · [Hostinger HTTPS settings](https://www.hostinger.com/support/1583201-how-to-enable-or-disable-https-for-your-website-at-hostinger/)

## Google configuration

**Search Console.** Add a Domain property and verify it with the DNS TXT record provided by Google. For an HTTPS URL-prefix property, the HTML tag method is also available. Put the value of the tag’s `content` attribute into `CLINIC_GSC_TOKEN` in the build environment and rebuild the production artifact. After deployment, open the property’s **Sitemaps** report and submit `https://thoratmodernhomeopathy.com/sitemap.xml`. Inspect the homepage, directory and a priority condition URL. Monitor sitemap processing, page indexing, redirects and Core Web Vitals. [Ownership verification](https://support.google.com/webmasters/answer/9008080) · [Sitemaps report](https://support.google.com/webmasters/answer/7451001)

**Google Business Profile.** Confirm the clinic’s public-facing business name, exact entrance address, map position, split hours and main phone with the owner. Update the Profile website to the canonical homepage after cutover. The site links directly to the clinic map. [Google Business Profile guidelines](https://support.google.com/business/answer/3038177)

**Optional GA4.** After the clinic approves tracking, build with `CLINIC_ANALYTICS=1`. Configure `CLINIC_GA4_ID` and `CLINIC_GA4_SECRET` in the production PHP runtime, outside public files and Git. The optional relay requires PHP cURL and HTTPS access to Google’s Measurement Protocol. Users opt in and can withdraw from the privacy page. Each POST contains a single event label. The relay sends Google a new random `client_id` for each event and the event name. Form values, condition routes, click destinations and persistent visitor identifiers are excluded. `appointment_request` counts a valid draft handoff, and `whatsapp_click` counts a WhatsApp action. The clinic records actual confirmed appointments separately. Verify event receipt using the owner’s GA4 test property before enabling production. [GA4 Measurement Protocol](https://developers.google.com/analytics/devguides/collection/protocol/ga4) · [Google’s personal information guidance](https://support.google.com/analytics/answer/6366371)

## Remaining before launch

- Obtain owner confirmation on the current location, hours, telephone and WhatsApp, the list of towns served and the Google Business Profile fields.
- Complete clinician and privacy review. Test a clearly labelled booking with the clinic on a physical phone once both sides agree.
- Review legacy traffic in Search Console, approve the redirect mapping and authorize production deployment. Verify the real public responses after cutover, then submit the sitemap and monitor indexing.
- Supply account credentials through the hosting environment if optional GA4 counting is approved. Search Console verification, Analytics receipt and Business Profile edits require the owner’s account access.
