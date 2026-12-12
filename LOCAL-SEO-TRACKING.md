# Local SEO tracking

Use the approved production site and one clinic profile in Daund. Record observations with dates. The queries below are a monitoring list.

## Query and landing-page map

| Intent | English queries | Marathi queries | Landing page |
| --- | --- | --- | --- |
| Clinic search | homeopathy clinic in Daund, homeopathy clinic Daund taluka, homeopathic clinic Pune district | दौंड होमिओपॅथी क्लिनिक, दौंड तालुक्यात होमिओपॅथी क्लिनिक | `/` and `/#our-clinic` |
| Doctor search | Dr Ranjit Thorat Daund, BHMS doctor in Daund, homeopathy doctor Daund | डॉ रणजित थोरात दौंड, दौंड होमिओपॅथी डॉक्टर | `/#doctor` |
| Visit or booking | homeopathy consultation in Daund, Thorat Modern Homeopathy appointment | दौंडमध्ये होमिओपॅथी सल्लामसलत, डॉ थोरात भेटीची वेळ | `/#book-appointment` |
| Directions and nearby intent | Thorat Modern Homeopathy address, homeopathy clinic near me, homeopathy doctor near Daund | थोरात मॉडर्न होमिओपॅथी पत्ता, माझ्या जवळचे होमिओपॅथी क्लिनिक | Maps listing and `/#our-clinic` |
| Patient information | acne care information, sinusitis symptoms, migraine questions, joint pain assessment | मुरुमांची माहिती, सायनसची लक्षणे, मायग्रेनची माहिती, सांधेदुखीची तपासणी | `/conditions/acne/`, `/conditions/sinusitis/`, `/conditions/headache-and-migraine/`, `/conditions/arthritis/` |

Use queries containing “best” or “near me” to understand search intent. The site answers with its address, booking details and verified professional information.

| Geographic query sample | Marathi place | Target after confirmation |
| --- | --- | --- |
| homeopathy clinic near Patas | पाटस | `/#our-clinic` |
| homeopathy consultation near Kurkumbh | कुरकुंभ | `/#our-clinic` |
| homeopathy doctor near Kedgaon | केडगाव | `/#our-clinic` |
| homeopathy clinic near Yavat | यवत | `/#our-clinic` |
| homeopathy consultation near Varvand | वरवंड | `/#our-clinic` |
| homeopathy clinic near Kasti | काष्टी | `/#our-clinic` |
| homeopathy consultation near Gopalwadi | गोपाळवाडी | `/#our-clinic` |
| homeopathy doctor near Girim | गिरीम | `/#our-clinic` |
| homeopathy consultation near Rahu | राहू | `/#our-clinic` |
| homeopathy clinic near Shrigonda | श्रीगोंदा | `/#our-clinic` |

Add an area to the visit copy when the clinic confirms that patients routinely travel from it. Record place spellings and district separately. These queries refer to travel to the Daund clinic.

## Google Search Console and Bing

1. Set up ownership and submit the production sitemap after the cutover. Follow [the registration steps](GEO-LOCAL-SEO-AUDIT.md).
2. In Search Console **Performance → Search results**, track clicks, impressions, CTR, and average position. Compare the last complete 28 days to the prior 28 days. Filter by India and optionally mobile. Group the queries by brand, location, Marathi script and condition intent.
3. Add page filters for the homepage, directory and individual guide paths. Use an example regex such as `(?i)daund|दौंड|thorat|थोरात` to start a local query view. Use **Page indexing**, **Sitemaps**, and **URL Inspection** for canonical selection and crawl status. Average position is an aggregate Search Console metric. Record Maps observations separately.
4. In Bing Webmaster Tools, review **Search Performance**, **Site Explorer** and **Sitemaps** for clicks, impressions and crawl or indexing issues. Compare the same date windows where data is available. [Google Search Console Performance](https://support.google.com/webmasters/answer/7576553) · [Bing sitemaps help](https://www.bing.com/webmasters/help/Sitemaps-3b5cf6ed)

## Google Maps and Business Profile

Choose consistent observation points in Daund and the approved nearby towns. Record the date, approximate observation area, query language, device and whether the listing appeared in Maps or in the local results in Search. Use actual local checks or a service with authorised geographic reporting. Compare equivalent observations across weeks. Relevance, distance and prominence affect local results. [Google local ranking guidance](https://support.google.com/business/answer/7091)

Export Business Profile Performance monthly under the verified profile. Record profile views, available search terms, direction requests, call clicks, website clicks and bookings when reported. Use the appointment system or clinic records to count completed visits. Keep aggregate counts and omit patient details. Record findings such as an outdated number, mismatched hours or map-pin issue as factual corrections. [Google Business Profile performance](https://support.google.com/business/answer/9918094)

## AI search visibility checks

1. After launch, pick a small repeatable set of natural questions. Include “Where is Dr Ranjit Thorat’s clinic in Daund?”, “How do I book a homeopathy consultation in Daund?” and “दौंडमध्ये डॉ. रणजित थोरात यांची भेट कशी ठरवायची?”.
2. Test available search-enabled surfaces such as Google AI features, ChatGPT Search, Claude web search, Perplexity and Bing with the same language and region settings where possible.
3. Record date, product, exact prompt, quoted factual result, citation domain and cited page. Check the answer against the site’s phone, address, appointment instructions and clinician details. Use a second run to check variability. Log an answer without a citation as such.
4. Investigate mismatches using the underlying source, indexing checks and public listing details. Review generative result eligibility through standard crawl and content checks. [Google AI search guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) · [OpenAI crawler guidance](https://developers.openai.com/api/docs/bots)

## Maintenance cadence

| Frequency | Work |
| --- | --- |
| Weekly | Check the sitemap, homepage and booking flow. Review crawl errors, broken guide references, clinic hours, Google Maps details and owner-provided changes. Respond to reviews through the clinic account using privacy-safe replies. |
| Monthly | Export Search Console and Business Profile data, repeat the geographic and AI search observations, check mobile field performance, and review seasonal opening hours and top guide content. Update clinically reviewed information where needed. |
| Every deployment | Run the automated checks, verify the approved host and noindex status, crawl the sitemap, and confirm the clinic’s booking and contact destinations. |
