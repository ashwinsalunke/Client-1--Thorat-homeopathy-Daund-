"""Image URLs and dimensions shared across HTML and page metadata."""

from typing import NamedTuple


class Image(NamedTuple):
    path: str
    width: int
    height: int
    alt: str

    @property
    def media_type(self):
        return "image/webp" if self.path.endswith(".webp") else "image/jpeg"


SOCIAL_SHARE = Image("/assets/images/clinic/clinic-share.jpg", 1200, 630,
                     "Consultation room at Thorat Modern Homeopathy in Daund")
HOME_HERO = Image("/assets/images/doctor/consultation-1200.webp", 1200, 968,
                  "Dr. Ranjit B. Thorat at his consultation desk in Daund")
GUIDE_IMAGE_WIDTH = 900
GUIDE_IMAGE_HEIGHT = 600
GUIDE_MOBILE_WIDTH = 480
GUIDE_IMAGE_SIZES = "(min-width: 900px) 420px, (min-width: 600px) 540px, calc(100vw - 80px)"


def guide_image_path(slug, width):
    return f"/assets/images/conditions/{slug}-illustration-{width}.webp"
