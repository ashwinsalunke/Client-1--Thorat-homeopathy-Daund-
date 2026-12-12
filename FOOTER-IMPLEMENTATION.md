# Global footer

The same footer is rendered on the homepage, directory, all 51 health guides, Privacy Policy, Terms of Use, Medical Disclaimer, Site Map and the custom 404 page. It uses the site’s existing logo, Coastal Teal palette, DM Sans and Bricolage Grotesque.

| Area | Implementation |
| --- | --- |
| Appointment | Book Appointment jumps to the homepage form. Call the clinic uses the same phone number as the form’s contact actions. Medical-first pages keep their urgent care guidance and use the shared footer for general clinic navigation. |
| Social links | Full-colour WhatsApp, Instagram, YouTube and Facebook brand marks link directly to the configured destinations. Their links have accessible names and open in a separate tab. |
| Clinic contact | Shared address, hours, calls, WhatsApp and the Maps pin come from `content/local-seo.json`. The team can confirm the appointment time after the patient sends a WhatsApp request. |
| Quick links and health guides | Links lead to the doctor, clinic, appointment form and existing directory categories. The supplied site has no separately approved patient-stories page. |
| Local area | The footer lists Daund. The homepage’s final section has a dropdown FAQ with English and Marathi visit information. |
| Support links | Privacy Policy, Terms of Use, Medical Disclaimer and the HTML Site Map are real public pages. The sitemap reads the existing condition directory during each build. |
| Footer credit | The year is calculated at build or preview time. The bottom bar displays “Designed and Developed by Zntx Lab”. |
| Responsive layout | One, two or four columns depending on available width, with wrapping actions, 44-pixel social targets, visible keyboard focus and hover motion respecting reduced-motion settings. |
| Floating call | The phone icon uses the configured clinic phone number, stays in the lower-right corner and rings twice briefly on page load when motion is enabled. |

The brand marks are local SVGs copied from Wikimedia Commons. [WhatsApp](https://commons.wikimedia.org/wiki/File:WhatsApp.svg), [Instagram](https://commons.wikimedia.org/wiki/File:Instagram_logo_2022.svg), [YouTube](https://commons.wikimedia.org/wiki/File:YouTube_full-color_icon_(2024).svg), [Facebook](https://commons.wikimedia.org/wiki/File:2023_Facebook_icon.svg).

The release test compares the shared footer across all 58 HTML files and checks the four social destinations, contact actions and public legal links.
