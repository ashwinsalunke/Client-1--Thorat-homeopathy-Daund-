# Phase 2 final SEO audit

**Thorat Modern Homeopathy · 12 December 2026**

The release is ready for local review on `develop`. It extends the earlier SEO implementation with a shared footer, Marathi visit information, illustrated condition guides, image sitemap entries and Bing verification support. GitHub publication and Hostinger deployment await approval.

## Delivered

| Area | Result |
| --- | --- |
| Public routes | 57 canonical URLs. The homepage, directory, 51 guides and Privacy Policy retain their URLs. Terms of Use, Medical Disclaimer and Site Map add three public pages. |
| Global footer | All 58 rendered pages including the custom 404 use the same footer. Its four logo buttons open WhatsApp, Instagram, YouTube and the supplied Facebook page. |
| Condition guides | 51 redesigned guides with patient education, references, related topics, a source link, warning signs and an original hero illustration. The established booking and medical-care-first rules continue to apply. |
| Image SEO | 59 original local image files and 297 hosted YouTube thumbnails audited. 51 generated images became 102 WebP deliveries. Four variants of existing images bring the total optimisation work to 106 new delivery files. The release contains 141 local image files. |
| Image sitemap | 54 content image associations in the main sitemap. All URLs were verified against the local production artifact. |
| Local and AI search | Server-rendered clinic answers, Marathi visit copy and centralised clinic details. Google and Bing verification settings are optional and production-only. |
| Migration | All 33 previous legacy redirect rules passed. The two unmapped old routes remain on the migration review list. |

## Test results

| Check | Result |
| --- | --- |
| Build and source checks | Production and review artifacts built. Twelve automated Python regression tests, JavaScript and PHP syntax checks, and Git whitespace checks passed. |
| Crawler and index signals | 57 canonical URLs returned HTTP 200 with the intended canonical and production indexing signals. The same 57 pages served from the review artifact and temporary-host alias returned `noindex`. The review sitemap returned 404. Apache passed eight crawler user-agent checks. |
| Assets and redirects | 166 public asset paths returned 200, including the 54 sitemap images. All five reel MP4s returned 206 for a range request. Both the 33 legacy and seven canonical redirects passed. A synthetic hidden-file request and missing routes returned 404. |
| Schema | All 57 JSON-LD graphs passed type, property-domain and linked-entity range checks against Schema.org. |
| Responsive layout and images | All 58 pages were checked at 320, 390, 768 and 1,440 pixels in Chrome. Local image rendering, mobile illustration selection and footer consistency passed. |
| Accessibility and scripts | Axe reported zero automated violations across the 58 reviewed pages. Browser QA reported zero local asset errors and uncaught page script errors. |
| Booking and media | Chrome and WebKit passed the existing form, navigation, WhatsApp draft, reel playback and video library suite. Browser QA exercised each direct footer social link and the homepage appointment anchor. WhatsApp draft testing used a local interception. |
| External image and social references | All 297 unique YouTube thumbnail URLs returned an image. Public checks received HTTP 200 for the configured social destinations or their platform redirects. [Footer details](FOOTER-IMPLEMENTATION.md) |

## Homepage performance

Medians of three runs per profile with Lighthouse 13.6 on the Phase 1 baseline and Phase 2 release. Both used local Apache with the production HTTPS hostname mapped to loopback and compression enabled. The previous Phase 1 report recorded 98 and 2.48 s on mobile. A fresh baseline under this test setup measured 98 and 2.40 s.

| Profile | Performance before → after | LCP before → after | CLS before → after | TBT after |
| --- | --- | --- | --- | --- |
| Mobile | 98 → 98 | 2.40 s → 2.40 s | 0 → 0 | 0 ms |
| Desktop | 100 → 100 | 0.61 s → 0.52 s | 0.0012 → 0.0037 | 0 ms |

The release scored 100 for homepage accessibility and SEO in both profiles. Acne, asthma and diabetes scored 98, 98 and 99 for mobile performance, with LCP of 2.27 s, 2.27 s and 2.03 s. Those three guides each scored 100 for accessibility and SEO in Lighthouse.

The mobile hero now has a 704-pixel AVIF option that was 31.3 KiB in the build. The new guide images measured median 7.7 KiB at 480 px and 23.3 KiB at 900 px. Navigation, booking and media interactions peaked at 40 ms in a sampled 4× CPU slowdown run. These are lab results. Measure field Core Web Vitals after the public launch. [Core Web Vitals guidance](https://web.dev/articles/vitals)

## Owner and clinician review

1. Confirm the clinic’s address, entrance pin, hours, phone and WhatsApp, the exact PG HOM credential and villages genuinely served. The older site uses a different address and primary phone. See [CLIENT-VERIFICATION.md](CLIENT-VERIFICATION.md).
2. Approve all new medical text, the 51 educational illustrations and the policy copy. Confirm the right to use existing patient-identifiable photos, footage and titles. See [CONDITION-CONTENT-AUDIT.md](CONDITION-CONTENT-AUDIT.md) and [IMAGE-GENERATION-MANIFEST.md](IMAGE-GENERATION-MANIFEST.md).
3. Review the approved Hostinger target, crawler controls, canonical host, and Google Business Profile details. Search Console and Bing account verification, submission and actual performance measurements require account access. See [GEO-LOCAL-SEO-AUDIT.md](GEO-LOCAL-SEO-AUDIT.md).
4. Approve the GitHub and deployment steps after preview review. Recheck production crawler, redirect and booking responses after the approved cutover.

The image inventory is in [IMAGE-SEO-AUDIT.md](IMAGE-SEO-AUDIT.md). Search, Maps and AI monitoring procedures are in [LOCAL-SEO-TRACKING.md](LOCAL-SEO-TRACKING.md).
