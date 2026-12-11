"""Shared pieces for editorial batch 01 (six new guides, plus the merge into the Ramkund or Trimbakeshwar page).

SOURCING RULE (standing): nothing here is marked Verified. Every figure is read on a named page on CHECKED and carries a "Reported" chip, or is
labelled "Not yet verified". Where two sources disagree we show both ("Sources differ"). Pages we could not open on CHECKED are said so, never cited
as if read. The hero images are AI-generated illustrations and are captioned as such.
"""
from nt import aeo
from . import kit

CHECKED = "2026-12-11"
REP = aeo.claim("reported", short=True)
NV = aeo.claim("not_verified", short=True)
DIS = aeo.claim("disputed", short=True)

DIST_PLACES = ("Nashik District: Places of interest", "https://nashik.gov.in/en/tourism/places-of-interest/")
DIST_IMPORTANT = ("Nashik District: Important places", "https://nashik.gov.in/en/tourism/tourist-places/")
DIST_PANDAV = ("Nashik District: Pandav Caves", "https://nashik.gov.in/en/tourist-place/pandav-caves/")
DIST_REACH = ("Nashik District: How to reach", "https://nashik.gov.in/en/tourism/how-to-reach/")
NTKMA_NEARBY = ("NTKMA: Nearby Tourist Locations", kit.PORTAL + "nearby-tourist-locations")
NTKMA_CALENDAR = ("NTKMA: Snan Calendar", kit.PORTAL + "snan-calendar")
MTDC_NASHIK = ("Maharashtra Tourism: Nashik district", "https://maharashtratourism.gov.in/districts/nashik/")
II_ANJANERI = ("Incredible India: Anjaneri Hills", "https://www.incredibleindia.gov.in/en/maharashtra/nashik/anjaneri-hills")
II_FOOD = ("Incredible India: Nashik food guide", "https://www.incredibleindia.gov.in/en/maharashtra/nashik/food-guide")
DSOURCE = ("D’Source: About Pandavleni", "https://dsource.in/resource/pandavleni-nashik/about-pandavleni")
UTSAV = ("Ministry of Tourism Utsav: Nashik Grape Harvest Festival (listing is undated)", "https://utsav.gov.in/view-event/nashik-grape-harvest-festival-1")
FPJ_FOREST = ("Free Press Journal, 17 July 2026: forest department curbs at Harihar Fort, waterfalls and other sites",
              "https://www.freepressjournal.in/amp/pune/nashik-forest-department-imposes-strict-curbs-at-harihar-fort-waterfalls-after-tourist-attack-near-bhavli-dam")


def checked_note():
    return "Read on 11 December 2026."
