"""Shared Event JSON-LD policy for the generator and both site audits."""
import datetime as dt
from urllib.parse import urlparse

from . import store

ATTENDANCE = "https://schema.org/OfflineEventAttendanceMode"
STATUS = {
    "scheduled": "https://schema.org/EventScheduled",
    "cancelled": "https://schema.org/EventCancelled",
    "postponed": "https://schema.org/EventPostponed",
    "rescheduled": "https://schema.org/EventRescheduled",
    "completed": "https://schema.org/EventScheduled",
}


def start_date(event):
    # Google recommends a date without a fabricated time for all-day events
    # or when the start hour has not been published.
    return event["date"] + ("T" + event["startTime"] + ":00+05:30" if event.get("startTime") else "")


def places(event):
    result = [
        {"@type": "Place", "name": venue["name"],
         "address": {"@type": "PostalAddress", **venue["address"]}}
        for venue in event["schemaLocations"]
    ]
    # An event held simultaneously at two real venues has two Places, not a
    # fictitious single Place in the wrong town.
    return result[0] if len(result) == 1 else result


def free_offer(event, canonical):
    """No price or availability claim without independently verified free admission."""
    if event.get("verificationStatus") != "verified" or event.get("status") not in ("scheduled", "rescheduled"):
        return None
    price = event.get("price")
    if not isinstance(price, dict) or price.get("free") is not True:
        return None
    if price.get("amount") not in (None, 0, "0") or price.get("currency", "INR") != "INR":
        return None
    source = price.get("sourceUrl")
    if not isinstance(source, str):
        return None
    try:
        url = urlparse(source)
    except ValueError:
        return None
    if url.scheme != "https" or not url.netloc or any(c.isspace() for c in source):
        return None
    published, verified = price.get("publishedAt"), price.get("verifiedAt")
    if not store.is_date(published) or not store.is_date(verified) or published > verified:
        return None
    return {
        "@type": "Offer", "price": "0", "priceCurrency": "INR",
        "availability": "https://schema.org/InStock", "url": canonical,
        "validFrom": published,
    }


def source_events():
    return {e["id"]: e for e in store.load("events")["events"]}


def problems(node, canonical, records):
    """Check structure and ensure an Offer is exactly backed by editorial data."""
    errors = []
    for key in ("name", "startDate", "location", "eventStatus", "eventAttendanceMode"):
        if not node.get(key):
            errors.append("missing required " + key)
    start = node.get("startDate")
    if start and not store.is_date(start):
        try:
            parsed = dt.datetime.fromisoformat(start)
            if parsed.utcoffset() != dt.timedelta(hours=5, minutes=30) or "T" not in start or not start.endswith("+05:30"):
                raise ValueError("not IST")
        except (TypeError, ValueError):
            errors.append("startDate must be an ISO date or an ISO date-time with +05:30")
    location = node.get("location")
    locations = location if isinstance(location, list) else [location]
    if not locations:
        errors.append("location must contain a Place")
    for loc in locations:
        address = loc.get("address") if isinstance(loc, dict) else None
        if not (isinstance(loc, dict) and loc.get("@type") == "Place" and loc.get("name")
                and isinstance(address, dict) and address.get("@type") == "PostalAddress"
                and all(address.get(k) for k in ("addressLocality", "addressRegion", "addressCountry"))):
            errors.append("each location must be a named Place with a PostalAddress")
    if node.get("eventStatus") not in STATUS.values():
        errors.append("invalid eventStatus")
    if node.get("eventAttendanceMode") != ATTENDANCE:
        errors.append("eventAttendanceMode must be OfflineEventAttendanceMode")
    if "performer" in node:
        errors.append("performer must be omitted; no verified performer")
    node_id = node.get("@id", "")
    record = records.get(node_id.removeprefix(canonical + "#e-")) if isinstance(node_id, str) and node_id.startswith(canonical + "#e-") else None
    if record is None:
        errors.append("Event has no matching editorial record")
    else:
        if record.get("verificationStatus") != "verified" or node.get("startDate") != start_date(record):
            errors.append("Event date must match the verified editorial record")
        if node.get("location") != places(record):
            errors.append("location must match the editorial record")
        if node.get("eventStatus") != STATUS.get(record.get("status")):
            errors.append("eventStatus must match the editorial record")
    expected = free_offer(record, canonical) if record else None
    if ("offers" in node) != (expected is not None) or (expected is not None and node.get("offers") != expected):
        errors.append("offers must be absent unless an exact, verified free-admission Offer is supported by editorial data")
    return errors
