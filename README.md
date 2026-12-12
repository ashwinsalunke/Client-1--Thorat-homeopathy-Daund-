# Thorat Homeopathy Clinic

Website project for Thorat Homeopathy Clinic in Daund, Maharashtra. The site uses plain HTML, CSS and JavaScript. Preview changes locally on `develop` before release.

## Repository contents

| Path | Purpose |
| --- | --- |
| `Coastal Teal - Elementor.html` | Homepage hero markup. The sticky navigation lives in `sections/header.html`. |
| `Coastal Teal - Instagram Reels Elementor.html` | Reels section and player. Configure media URLs in `assets/js/reels.js`. |
| `sections/our-clinic.html` | Clinic introduction, interior photo, address, timings and contact actions. |
| `sections/doctor.html` | Doctor profile, qualifications and registration details. |
| `sections/appointment.html` | Shared booking panel for the popup and the section below YouTube. |
| `scripts/appointments.py` | Renders both booking layouts with unique field and icon IDs. |
| `assets/css/appointment.css` | Responsive popup and form styles. |
| `assets/js/appointment.js` | Opens the popup, validates the request and prepares the WhatsApp draft. |
| `assets/css/doctor.css` | Responsive doctor profile styles. |
| `assets/images/doctor/` | Portrait from the clinic's published profile. |
| `sections/site-footer.html` | Shared footer branding for the homepage and condition pages. |
| `assets/css/brand.css` | Logo mask and footer styling. |
| `assets/images/brand/` | Clinic logo supplied for use in the site header and footer. |
| `content/conditions.json` | Clinic sign topics, category groups, summaries and patient information sources. |
| `content/local-seo.json` | Shared production origin, contact details, hours, confirmed areas, and Maps and social links. |
| `content/condition-guides.json` | Structured educational copy and question for each existing guide. |
| `content/condition-illustrations.json` | Alternative text for the guide illustrations. |
| `content/legacy-redirects.json` | Proposed destinations for legacy clinic URLs. |
| `FINAL-SEO-AUDIT.md` | Phase 2 deliverables and measured launch checks. |
| `GEO-LOCAL-SEO-AUDIT.md` | Hostinger crawler checks and Google and Bing registration steps. |
| `content/treatment-cards.json` | Homepage card labels, descriptions, navigation targets and artwork names. |
| `scripts/conditions.py` | Renders the treatment section and exports static condition pages. |
| `assets/css/treatments.css` | Treatment cards, directory and condition page styles. |
| `assets/images/treatments/` | Treatment banner artwork and local SVGs adapted from [Health Icons](https://healthicons.org/licenses) (CC0). |
| `assets/css/our-clinic.css` | Responsive clinic section and contact card styles. |
| `assets/js/our-clinic.js` | Script for the earlier photo carousel, retained for reference. |
| `assets/images/clinic/` | Clinic photos, including the interior crop used in the current design. |
| `scripts/preview.py` | Local preview that assembles the sections on each refresh and serves public assets. |
| `.gitignore` | Excludes credentials, local files, and the existing design exports and source photos. |

Python 3.9+ assembles the static release. Fonts and clinic photos are served locally. The YouTube catalogue loads near the video section. Its thumbnails and player use YouTube services. The optional analytics relay requires PHP and cURL on the host.

## Local development and preview

```sh
git switch develop
python3 scripts/preview.py
```

Open [the local preview](http://127.0.0.1:8000/). Refresh after editing templates. Restart the preview after editing clinic or condition JSON configuration. If the port is busy, run `python3 scripts/preview.py --port 8001`. The server binds to localhost for review.

The preview contains the hero, Our Clinic, treatments, reels, doctor profile, YouTube library and appointment booking. Visit `/#book-appointment` for the form below YouTube. Open the popup with a booking button or visit `/#appointment`. The Instagram profile link is available immediately. For each reel, set `video` to a hosted MP4 or a path under `/assets/media/`, `poster` to the cover image and `instagram` to the post permalink in `assets/js/reels.js`. A reel appears when it has a video or post URL.

### Treatment directory

Choose **Our Treatments** above the homepage cards to open `/conditions/`. Each topic has a separate `/conditions/<slug>/` URL, an HTML title and description, and a patient information source. Maintain the homepage cards in `content/treatment-cards.json` and the directory topics in `content/conditions.json`. Each topic entry contains the slug, title, summary, preparation guidance, source URL, and an optional flag for topics where medical care comes first. Groups marked `information_only` contain general health information.

To export the condition pages into an existing static release folder, run `python3 scripts/conditions.py <release-folder>`. Include the `assets/` folder at the same path in the release. The export writes `conditions/index.html` and one `index.html` per topic so hosting can serve them without Python.

### Clinic content and photos

Edit the clinic introduction in `sections/our-clinic.html`. Update the shared address, map pin, phone, WhatsApp number, sessions and approved areas in `content/local-seo.json`. The interior photo is cropped from the supplied design. Keep its alternative text and caption accurate when replacing it. Call Now dials the clinic, and Book a Consultation opens the appointment popup.

### Appointment booking

Both forms use `sections/appointment.html` and accept the preferred date as Day, Month and Year. The clinic phone and WhatsApp destination are both +91 98606 57166. A valid request opens a prefilled WhatsApp draft for the patient to send. The website has no appointment storage or delivery backend. Keep the session times consistent with the hours shown in the clinic section.

## Branches and releases

- Do development and testing on `develop`. Preview each section on desktop and mobile before committing. Review changed files and use commit messages that describe the change.
- Push development commits to `origin/develop`. Treat `main` as production. After the owner approves the preview and authorizes a release, review a pull request from `develop` to `main` and merge it with approval.
- Preserve Git history. Keep credentials, patient records, and local exports out of commits. Use the approved public-facing assets for the finished site.

## Hostinger deployment

The [temporary Hostinger site](https://beaming-mediumpurple-cod-41.hostingersite.com/) serves `codex/hostinger-demo`. After a merge into `main`, the [demo workflow](.github/workflows/hostinger-demo.yml) tests and builds the review site, then publishes the generated files to that branch. The review build includes `noindex` on every page.

Production uses an approved release from `main`. The build runs locally or in a separately configured GitHub workflow. Hostinger serves the resulting static files.

1. Run `python3 -m unittest discover -s tests -v`. To run browser regressions, supply Playwright through the QA environment, start the preview and run `node tests/browser.cjs`. Set `CLINIC_TEST_URL` to test a local release server and `CLINIC_ENGINE=webkit` for WebKit. Tests intercept WhatsApp drafts locally.
2. For a local review build, run `python3 scripts/build.py .tmp/review` using a fresh output directory. Serve it with `python3 -m http.server --bind 127.0.0.1 --directory .tmp/review 8001`. This build marks every page noindex. An Apache-compatible server is needed to exercise the bundled error page and security headers.
3. For a production build, run `python3 scripts/build.py .tmp/production --production` using a fresh directory. This uses the origin in `content/local-seo.json`. To use a different approved domain, pass `--origin "$CLINIC_ORIGIN"` in place of `--production`. The build generates canonical URLs, social metadata, redirects, robots.txt and a sitemap with image entries. Review the homepage, directory, booking, missing-page response and headers against that exact output.
4. After explicit deployment approval, deliver **only the contents of the build directory**, including its hidden `.htaccess`, to the confirmed domain document root (typically `public_html`). For Git-based delivery configure an approved pipeline that builds the approved `main` revision and publishes its artifact. A raw source checkout into the public directory would expose project files and lacks a root homepage.
5. Verify DNS, the HTTPS certificate and redirects, the canonical hostname, sitemap, headers, and clinic contact actions on the public domain. Keep a copy of the existing PHP site and its database for rollback. See [the earlier migration audit](SEO-AUDIT.md) and [local search setup](GEO-LOCAL-SEO-AUDIT.md) for Hostinger and registration steps.

## Maintenance

Review changes to the guides and illustrations with the clinic before publication. [Image inventory and prompts](IMAGE-GENERATION-MANIFEST.md) · [Local SEO tracking](LOCAL-SEO-TRACKING.md)

When updating content, verify section anchors, asset paths, keyboard navigation, mobile layout, and carousel controls. Test video playback with a valid file once media is configured. Check the booking and social links without sending a consultation request during testing. Record the production commit at each release so an approved fix or rollback can be traced.
