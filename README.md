# Thorat Homeopathy Clinic

Website project for Thorat Homeopathy Clinic in Daund, Maharashtra. The planned site uses plain HTML, CSS, and JavaScript and will be reviewed locally section by section before release.

## Repository contents

| Path | Purpose |
| --- | --- |
| `Coastal Teal - Elementor.html` | Existing Coastal Teal hero and sticky header reference. |
| `Coastal Teal - Instagram Reels Elementor.html` | Existing reels carousel reference. Its video, cover, and Instagram URLs are blank. |
| `sections/our-clinic.html` | Approved split-layout clinic section with a photo carousel. |
| `assets/css/our-clinic.css` | Responsive clinic layout and crossfade styles. |
| `assets/js/our-clinic.js` | Five-second rotation, manual controls, and accessible pause behavior. |
| `assets/images/clinic/` | Local reception, consultation room, and entrance photos. |
| `scripts/preview.py` | Local preview that assembles the sections on each refresh and serves public assets. |
| `.gitignore` | Excludes credentials, local files, and the existing design exports and source photos. |

The two snippets use browser-native HTML, CSS, and JavaScript. They have no package manager, build command, or server runtime. The preview needs Python 3. The snippets load fonts from Google Fonts and the hero image from an external URL, so those assets need internet access. The original design exports are kept in the local workspace as visual references.

## Local development and preview

```sh
git switch develop
python3 scripts/preview.py
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/). Refresh after editing. If the port is busy, run `python3 scripts/preview.py --port 8001`. The server binds to localhost for review and is separate from hosting.

The preview contains the hero, Our Clinic, and reels. `#home`, `#our-clinic`, and `#instagram` resolve in the preview. Links to `#treatments`, `#doctor`, `#youtube`, and `#appointment` will resolve when those sections are built. Reel actions become available after their URLs are added.

### Clinic content and photos

Edit the clinic introduction and address in `sections/our-clinic.html`. Keep image alternatives and captions accurate when replacing photos in `assets/images/clinic/`. These three public-facing photos were copied from the clinic's Google Business Profile assets used during design review; the local originals remain intact.

The gallery changes photos every five seconds with a 700 ms opacity transition. Hover pauses it temporarily. Keyboard focus, manual navigation, or the pause button stops rotation until Play is selected. It also stops while outside the viewport or in a hidden browser tab. Reduced-motion preferences disable autoplay by default and remove transitions. Without JavaScript, the first photo and clinic information remain visible. Change `interval` in `assets/js/our-clinic.js` to adjust the timing.

## Branches and releases

- Do development and testing on `develop`. Preview each section on desktop and mobile before committing. Review changed files and use commit messages that describe the change.
- Push development commits to `origin/develop`. Treat `main` as production. After the owner approves the preview and authorizes a release, review a pull request from `develop` to `main` and merge it with approval.
- Preserve Git history. Keep credentials, patient records, and local exports out of commits. Use the approved public-facing assets for the finished site.

## Hostinger deployment

The production branch will be `main`. The plain HTML/CSS/JS site will require no install or build command. Its entry point should be `index.html` at the root of the release, with referenced styles, scripts, and media included. The baseline contains section snippets and has no production entry point.

After the owner approves the release and separately authorizes deployment:

1. Confirm the target Hostinger site and domain. Check what the target directory already contains and back it up before replacing existing files.
2. For a custom HTML site, open **Websites → Manage site → Advanced → Git** in hPanel. Authorize the private repository through **Connect with GitHub** and select `main`.
3. Use `public_html` for the domain root, or the target site's confirmed document root. Deploy only the approved production branch. Check how the chosen hosting plan handles automatic updates before enabling a deployment workflow.
4. Verify the deployed commit, HTTPS, page content, mobile navigation, and outbound links. Review Hostinger deployment history if a release fails.

[Hostinger Git deployment guide](https://www.hostinger.com/support/1583302-how-to-deploy-a-git-repository-in-hostinger/)

## Maintenance

When updating content, verify section anchors, asset paths, keyboard navigation, mobile layout, and carousel controls. Test video playback with a valid file once media is configured. Check the booking and social links without sending a consultation request during testing. Record the production commit at each release so an approved fix or rollback can be traced.
