# Website image SEO audit

Reviewed **59 pre-existing local image files** and **297 YouTube thumbnail URLs**. The final public artifact contains **141 local image files**. The source inventory contains 169 local files including 28 unused design assets. All 297 catalogue thumbnail URLs responded with HTTP 200 and an image MIME type.

## Image improvements

- The homepage keeps the existing consultation photo with an eager responsive AVIF preload and WebP fallback. A 704-pixel AVIF fills the gap between the 640- and 800-pixel variants.
- Added small WebP renditions of the clinic interior, doctor portrait and YouTube wordmark. Larger photo files and their existing URLs remain available. Reels use their existing WebP covers with explicit dimensions and offscreen loading.
- Generated **51 unique hero illustrations**. Their **102 WebP variants** have dimensions, specific alt descriptions and an educational caption. Together with four resized existing-image variants, the release adds **106 optimised image files**. [Generation prompts and individual image inventory](IMAGE-GENERATION-MANIFEST.md)
- Informative images have subject-specific alt text. Icons and thumbnails that duplicate a nearby label or video title use empty alt text. Footer logo links have readable accessible names. Use the local website photographs for clinic identity and review generated anatomy before publication.
- The production sitemap has **54 image entries**. It identifies three homepage photos and one content image per health guide. The build discovers those associations from rendered HTML. Decorative icons, third-party thumbnails, legacy exports, noindex pages and responsive duplicates are excluded. [Google Image SEO](https://developers.google.com/search/docs/appearance/google-images) · [Image sitemap specification](https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps)

## Public source images and size variants

Condition variants are listed individually in the generation manifest. The table records the other public image URLs by path relative to `assets/`.

| Image path | Native dimensions | Size | Use |
| --- | --- | --- | --- |
| `images/brand/clinic-seal-128.webp` | 128 × 128 | 7.0 KiB | Site mark or favicon |
| `images/brand/favicon.png` | 64 × 64 | 7.8 KiB | Site mark or favicon |
| `images/clinic/clinic-share.jpg` | 1200 × 630 | 190.3 KiB | Clinic interior or social sharing image |
| `images/clinic/daund-consultation-room-400.webp` | 400 × 352 | 21.8 KiB | Clinic interior or social sharing image |
| `images/clinic/inside-clinic.webp` | 670 × 589 | 89.8 KiB | Clinic interior or social sharing image |
| `images/doctor/consultation-1200.avif` | 1200 × 968 | 84.4 KiB | Doctor portrait or homepage hero |
| `images/doctor/consultation-1200.webp` | 1200 × 968 | 125.7 KiB | Doctor portrait or homepage hero |
| `images/doctor/consultation-640.avif` | 640 × 516 | 32.7 KiB | Doctor portrait or homepage hero |
| `images/doctor/consultation-640.webp` | 640 × 516 | 50.4 KiB | Doctor portrait or homepage hero |
| `images/doctor/consultation-704.avif` | 704 × 568 | 31.3 KiB | Doctor portrait or homepage hero |
| `images/doctor/consultation-800.avif` | 800 × 645 | 46.0 KiB | Doctor portrait or homepage hero |
| `images/doctor/dr-ranjit-thorat-240.webp` | 240 × 251 | 12.3 KiB | Doctor portrait or homepage hero |
| `images/doctor/dr-ranjit-thorat.webp` | 360 × 376 | 43.2 KiB | Doctor portrait or homepage hero |
| `images/social/facebook.svg` | Scalable vector | 0.5 KiB | Decorative mark inside a named social link |
| `images/social/instagram.svg` | Scalable vector | 1.2 KiB | Decorative mark inside a named social link |
| `images/social/whatsapp.svg` | Scalable vector | 1.1 KiB | Decorative mark inside a named social link |
| `images/social/youtube.svg` | Scalable vector | 0.7 KiB | Decorative mark inside a named social link |
| `images/treatments/icons/child.svg` | Scalable vector | 5.4 KiB | Decorative treatment label or card icon |
| `images/treatments/icons/digestive.svg` | Scalable vector | 2.7 KiB | Decorative treatment label or card icon |
| `images/treatments/icons/ent.svg` | Scalable vector | 3.4 KiB | Decorative treatment label or card icon |
| `images/treatments/icons/eye.svg` | Scalable vector | 2.1 KiB | Decorative treatment label or card icon |
| `images/treatments/icons/hair.svg` | Scalable vector | 3.7 KiB | Decorative treatment label or card icon |
| `images/treatments/icons/heart.svg` | Scalable vector | 2.0 KiB | Decorative treatment label or card icon |
| `images/treatments/icons/hormonal.svg` | Scalable vector | 8.4 KiB | Decorative treatment label or card icon |
| `images/treatments/icons/immunity.svg` | Scalable vector | 3.5 KiB | Decorative treatment label or card icon |
| `images/treatments/icons/joint.svg` | Scalable vector | 2.3 KiB | Decorative treatment label or card icon |
| `images/treatments/icons/liver.svg` | Scalable vector | 3.1 KiB | Decorative treatment label or card icon |
| `images/treatments/icons/migraine.svg` | Scalable vector | 8.0 KiB | Decorative treatment label or card icon |
| `images/treatments/icons/respiratory.svg` | Scalable vector | 3.0 KiB | Decorative treatment label or card icon |
| `images/treatments/icons/skin.svg` | Scalable vector | 2.7 KiB | Decorative treatment label or card icon |
| `images/treatments/icons/weight.svg` | Scalable vector | 2.3 KiB | Decorative treatment label or card icon |
| `images/treatments/label-leaf.webp` | 26 × 23 | 1.3 KiB | Decorative treatment label or card icon |
| `images/youtube/youtube-logo.png` | 1705 × 573 | 19.4 KiB | YouTube section wordmark |
| `images/youtube/youtube-wordmark-342.webp` | 342 × 115 | 5.7 KiB | YouTube section wordmark |
| `media/reels/DeJ9YocST3j.webp` | 360 × 640 | 38.9 KiB | Reel cover, labelled by title |
| `media/reels/DgbpSzJIqAN.webp` | 360 × 640 | 26.7 KiB | Reel cover, labelled by title |
| `media/reels/Dge8eHCIr1u.webp` | 360 × 640 | 27.8 KiB | Reel cover, labelled by title |
| `media/reels/DgfjBL5tSRF.webp` | 360 × 640 | 28.9 KiB | Reel cover, labelled by title |
| `media/reels/Dgg78djt263.webp` | 360 × 640 | 28.4 KiB | Reel cover, labelled by title |

## Unused source artwork

These files remain available for local design reference. The public artifact excludes them.

- `assets/images/brand/thorat-clinic-logo.webp`
- `assets/images/clinic/consultation-room.jpg`
- `assets/images/clinic/entrance.jpg`
- `assets/images/clinic/reception.jpg`
- `assets/images/treatments/allergies.webp`
- `assets/images/treatments/banner-base.webp`
- `assets/images/treatments/banner-leaf.webp`
- `assets/images/treatments/banner-photo.webp`
- `assets/images/treatments/banner-top.webp`
- `assets/images/treatments/child.webp`
- `assets/images/treatments/digestive.webp`
- `assets/images/treatments/ent.webp`
- `assets/images/treatments/eye.webp`
- `assets/images/treatments/hair.webp`
- `assets/images/treatments/heart.webp`
- `assets/images/treatments/hormonal.webp`
- `assets/images/treatments/immunity.webp`
- `assets/images/treatments/infections.webp`
- `assets/images/treatments/joint.webp`
- `assets/images/treatments/liver.webp`
- `assets/images/treatments/men.webp`
- `assets/images/treatments/mental-wellness.webp`
- `assets/images/treatments/migraine.webp`
- `assets/images/treatments/respiratory.webp`
- `assets/images/treatments/skin.webp`
- `assets/images/treatments/urinary.webp`
- `assets/images/treatments/weight.webp`
- `assets/images/treatments/women.webp`

The production artifact keeps existing public image URLs so older links and social shares can continue to resolve. For recorded sizes and performance, see [FINAL-SEO-AUDIT.md](FINAL-SEO-AUDIT.md).
