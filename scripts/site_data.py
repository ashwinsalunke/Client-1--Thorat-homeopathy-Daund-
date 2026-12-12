"""Public clinic details for templates and structured data."""

import json
from datetime import datetime
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCAL = json.loads((ROOT / "content/local-seo.json").read_text(encoding="utf-8"))
CLINIC = LOCAL["clinic_name"]
ADDRESS = LOCAL["address"]
PHONE = LOCAL["phone_number"]
WHATSAPP = f'https://wa.me/{LOCAL["whatsapp_number"]}'


def hours(session):
    return " – ".join(datetime.strptime(value, "%H:%M").strftime("%I:%M %p").lstrip("0")
                      for value in LOCAL["sessions"][session])


def fragment(name):
    markup = (ROOT / name).read_text(encoding="utf-8")
    public_details = {
        "clinic_name": CLINIC,
        "phone_number": PHONE,
        "phone_display": LOCAL["phone_display"],
        "whatsapp_number": LOCAL["whatsapp_number"],
        "whatsapp_url": WHATSAPP,
        "maps_url": LOCAL["maps_url"],
        "street": ADDRESS["street"],
        "landmark": ADDRESS["landmark"],
        "locality": ADDRESS["locality"],
        "region": ADDRESS["region"],
        "postal_code": ADDRESS["postal_code"],
        "marathi_address": LOCAL["marathi_address"],
        "afternoon_hours": hours("afternoon"),
        "evening_hours": hours("evening"),
        **{f"{name}_url": url for name, url in LOCAL["profiles"].items()},
    }
    for key, value in public_details.items():
        markup = markup.replace("{{" + key + "}}", escape(value))
    return markup
