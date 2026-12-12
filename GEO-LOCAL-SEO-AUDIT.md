# Local search and AI search audit

**Thorat Modern Homeopathy · 12 December 2026**

The Phase 2 build prepares the Daund clinic site for search and local discovery. The new release is in local review on `develop`. See [the final test report](FINAL-SEO-AUDIT.md) and [the client confirmation list](CLIENT-VERIFICATION.md).

## Implemented

- Production builds generate root `robots.txt` with `User-agent: *` and `Allow: /`, followed by the configured absolute sitemap URL. The XML lists the canonical public pages and their eligible content images. A wildcard gives the public configuration the same access rules for Googlebot, Bingbot, OAI-SearchBot, GPTBot, ClaudeBot, Claude-SearchBot, PerplexityBot and Applebot. Apache checks exercised those eight user-agent names on local routes and an image. [Google crawler guidance](https://developers.google.com/search/docs/essentials/technical) · [OpenAI crawlers](https://developers.openai.com/api/docs/bots) · [Claude crawlers](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) · [Perplexity crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) · [Applebot](https://support.apple.com/en-gb/119829)
- A production build uses `expected_origin` in `content/local-seo.json` for canonicals, metadata, sitemap and redirects. Set it to the approved final HTTPS hostname before building. Review artifacts keep crawl access and use HTML and HTTP `noindex`, including when the production artifact is tested with a temporary hostname. The build prevents temporary Hostinger hostnames from being selected as the canonical origin.
- The homepage gives direct answers on location, booking and the doctor's role. Marathi visit copy uses `lang="mr-IN"`. One existing clinic address is represented. Only Daund is currently confirmed for the public area list. Nearby search terms and their targets are in [LOCAL-SEO-TRACKING.md](LOCAL-SEO-TRACKING.md).
- The shared business configuration feeds the website’s address, telephone, WhatsApp, hours, Maps, social links and schema. `MedicalClinic` is the appropriate local business subtype for this clinic. Linked `Person`, `WebSite`, `WebPage`, `MedicalWebPage`, `BreadcrumbList` and `ImageObject` data describe the visible site. The doctor’s verified BHMS and registration details link to the public record on the homepage.
- HTML answers, descriptive page text, stable canonicals and links to verified sources make the site easier to find and interpret. Follow the same crawl and indexing requirements for Google’s AI search features. Pursue factual citations and discoverable content across the other services using their documented crawlers. [Google AI search guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) · [Google Local Business structured data](https://developers.google.com/search/docs/appearance/structured-data/local-business)

## Hosting and crawler observations

| Check | Observed result and follow-up |
| --- | --- |
| Expected production domain | The live `thoratmodernhomeopathy.com` homepage responded over HTTPS through Hostinger CDN. It serves the older site. Its `robots.txt` and `sitemap.xml` returned 404. The new generated artifacts are ready for the approved cutover. |
| Temporary demo | The Hostinger demo returned HTTP 200 for the homepage and robots file. The homepage uses a page-level `noindex` directive. The demo sitemap returned 404 as expected for the review build. |
| DNS | Public NS lookup returned `ns1.dns-parking.com` and `ns2.dns-parking.com`. Confirm the active zone in hPanel before adding ownership records. TXT and CNAME verification records depend on the chosen method. |
| Private hosting settings | The Hostinger connector exposed no account operations in this session. The audit covers public responses and local Apache fixtures. hPanel crawler switches, CDN security rules and firewall allow/block settings need inspection in the owner’s account. |

At cutover, open **Websites → Manage → Analytics** and review the AI crawler switches for the approved production site. Confirm crawler blocks align with the user's requested access. Under **Performance → CDN → Security**, review browser challenges, Under Attack mode and IP rules for both public hosts. Check the current edge response for the homepage, XML sitemap, robots file, condition pages and images. For suspected filtering, use owner-authorised crawl inspection, logs and official provider IP or hostname verification. User-agent checks diagnose origin rules. Actual crawler reach also depends on the edge and provider. [Hostinger AI crawlers](https://www.hostinger.com/support/how-to-allow-or-block-ai-crawlers-on-your-hostinger-website/) · [Hostinger CDN troubleshooting](https://www.hostinger.com/support/hostinger-cdn-how-to-fix-blocked-legitimate-requests/) · [Google crawler verification](https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests)

The public artifact contains the website and allowlisted assets. Apache denies hidden file paths, with the certificate-validation path available. Appointments create a WhatsApp draft on the visitor’s device, and the default build contains no booking database or optional analytics relay. The patient sends the draft directly. Keep hosting credentials, account tokens, draft appointment data and source files outside the document root.

## Search Console and Bing setup

### Google Search Console

1. In Search Console, choose **Add property → Domain** and enter `thoratmodernhomeopathy.com`. Copy the exact DNS TXT record Google supplies.
2. In Hostinger open **Domains**, select the domain and open **DNS / Nameservers → DNS records**. In the active DNS Zone Editor add a TXT record at the host Google specifies, normally `@` for the root. Paste the verification value and keep the normal TTL. Keep existing email records in place.
3. Verify after the record becomes visible in public DNS. For a URL-prefix property, the HTML tag alternative uses `CLINIC_GSC_TOKEN` in the production build environment. Set it to the supplied `content` value.
4. Once the approved site is live, submit `https://thoratmodernhomeopathy.com/sitemap.xml` in **Sitemaps**. Inspect the homepage, directory and a sample guide. Check their selected canonicals and indexing eligibility. [Google verification](https://support.google.com/webmasters/answer/9008080) · [Google sitemap submission](https://support.google.com/webmasters/answer/7451001) · [Hostinger TXT records](https://www.hostinger.com/support/1583664-how-to-manage-txt-records-at-hostinger/)

### Bing Webmaster Tools

1. Add the approved site or import the verified Search Console property using the owner’s account.
2. For manual DNS verification, use the exact CNAME name and target Bing provides. In hPanel **DNS / Nameservers → DNS records**, add that CNAME at the specified name. If Bing offers Domain Connect, follow its account flow. For HTML meta verification, set `CLINIC_BING_TOKEN` to the `msvalidate.01` content value in the production build environment.
3. Confirm ownership in Bing. Once the approved site is live, submit the same production sitemap in **Sitemaps** and review URL Inspection and crawl results. [Bing site verification](https://www2.bing.com/webmasters/help/add-and-verify-site-12184f8b) · [Bing sitemap submission](https://www.bing.com/webmasters/help/Sitemaps-3b5cf6ed) · [Hostinger DNS records](https://www.hostinger.com/support/1583249-how-to-manage-dns-records-at-hostinger/)

Both configurable verification tags appear only on the canonical build’s homepage. Account verification, sitemap submission, Search Console reports and Bing reports require the owner’s access.

## Google Maps follow-up

Public business information and the site’s shared contact details are ready for comparison with the managed listing. Confirm the clinic entrance pin, name, address, regular and holiday hours, primary phone and WhatsApp destination. In the Business Profile, edit the website to the canonical homepage after cutover and use the homepage’s appointment anchor for a booking link if the Profile supports it. Confirm the genuine location and category before updating it. Patient reviews, photos and local ranking measurements require real activity in the owner’s account. [Google Business Profile guidelines](https://support.google.com/business/answer/3038177) · [Google local ranking guidance](https://support.google.com/business/answer/7091)

Use [LOCAL-SEO-TRACKING.md](LOCAL-SEO-TRACKING.md) to collect observed rankings, indexing and AI citations after the approved site goes live.
