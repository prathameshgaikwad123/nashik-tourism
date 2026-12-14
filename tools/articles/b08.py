"""Shared pieces for editorial batch 08 (seven new guides).

SOURCING RULE (standing): nothing new here is marked Verified. Every figure below was read on a named page on CHECKED and carries a "Reported" chip,
or is labelled "Sources differ" or "Check before you go". Pages we could not open on CHECKED (the Incredible India shopping page, which returned
"not found", the Nashik Municipal Corporation tourism pages, MSRDC and the NHAI toll site) are not cited as read. The MTDC booking page opened as a search
form with no activity content, so it is cited only as the place to check. Private individuals (the forest officer named in the press reports, historians)
are not named, and no cafe, restaurant, shop or stall is named or ranked. Covers are AI-generated images and are captioned as such.
"""
from nt import aeo

CHECKED = "2026-12-14"
REP = aeo.claim("reported", short=True)
NV = aeo.claim("not_verified", short=True)
DIS = aeo.claim("disputed", short=True)

# Harihar
FPJ_HARIHAR = ("Free Press Journal, 20 Aug 2026: Harihar Fort shut until further notice", "https://www.freepressjournal.in/pune/nashik-harihar-fort-shut-until-further-notice-due-to-adverse-weather-safety-risks")
DESHDOOT_HARIHAR = ("Deshdoot, Aug 2026: entry ban on Harihar Fort (in Marathi)", "https://deshdoot.com/nashik-news-tourists-banned-from-entering-harihar-fort/")
TNT_ALERTS = ("Treks and Trails: closure alerts tracker (checked 8 Dec 2026)", "https://www.treksandtrails.in/alerts/")
# Sita Gufa, name origin, Panchavati
DIST_POI = ("Nashik District: Places of interest", "https://nashik.gov.in/en/tourism/places-of-interest/")
MT_NASHIK = ("Maharashtra Tourism: Nashik district", "https://maharashtratourism.gov.in/districts/nashik/")
DIST_ABOUT = ("Nashik District: About the district (name origin)", "https://nashik.gov.in/en/about-district/")
DIST_HISTORY = ("Nashik District: History", "https://nashik.gov.in/en/about-district/history/")
DIST_TOURISM = ("Nashik District: Tourism", "https://nashik.gov.in/en/tourism/")
# Gangapur
MT_GANGAPUR = ("Maharashtra Tourism: Gangapur Dam", "https://maharashtratourism.gov.in/nature/gangapur-dam/")
FPJ_GANGAPUR = ("Free Press Journal, 25 Nov 2026: Gangapur boat club and pending permissions", "https://www.freepressjournal.in/pune/nashik-gangapur-dam-boat-club-unlikely-to-reopen-before-december-amid-pending-permissions")
TOI_GANGAPUR = ("Times of India, 6 Jul 2024: boat rides stopped on low water", "https://timesofindia.indiatimes.com/city/nashik/mtdc-stops-boat-rides-in-gangapur-backwaters-due-to-dropping-water-levels-in-the-reservoir/amp_articleshow/111525576.cms")
MTDC_BOOKING = ("MTDC booking page (a search form; no activity details without a search)", "https://www.mtdc.co/listing?tab=aquatic")
# Mumbai to Nashik by car
HWP_LIST = ("Maharashtra Highway Traffic Police: list of highways", "https://highwaypolice.maharashtra.gov.in/list-of-highway/")
PIB_ROADS = ("PIB, 14 Feb 2026: regional road projects (Igatpuri interchange)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2228000&lang=2&reg=48")
TOI_ROAD = ("Times of India, 21 May 2026: Mumbai-Agra highway roadworks", "https://timesofindia.indiatimes.com/city/nashik/road-work-on-mumbai-agra-highway-stretch-reduces-traffic-to-a-crawl-commuters-fume/amp_articleshow/131234911.cms")
# Shopping
SOCITY_SHOP = ("So City, 2 May 2018: shopping in Nashik (an older article)", "https://so.city/nashik/article/best-shopping-haunts-in-nashik")
HOLIDIFY_SHOP = ("Holidify: shopping in Nashik", "https://www.holidify.com/places/nasik/city-shopping-sightseeing-3052.html")
TT_SHOP = ("TravelTriangle: shopping in Nashik", "https://traveltriangle.com/blog/shopping-in-nashik/")
