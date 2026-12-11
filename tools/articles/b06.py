"""Shared pieces for editorial batch 06 (seven new guides).

SOURCING RULE (standing): nothing new here is marked Verified. Every figure was read on a named page on CHECKED and carries a "Reported" chip, or is
labelled "Not yet verified". Pages we could not read on CHECKED (the INHCRF museum site, the NMC tourism pages, the Incredible India Nashik itinerary,
a 2026 tender listing, commercial menu pages) are not cited as read. Private individuals (priests, mask-makers, quoted visitors, officials, dignitaries
who attended ceremonies) are not named. Covers are AI-generated images and are captioned as such.
"""
from nt import aeo

CHECKED = "2026-12-11"
REP = aeo.claim("reported", short=True)
NV = aeo.claim("not_verified", short=True)
DIS = aeo.claim("disputed", short=True)

NTKMA = "https://simhasthamahakumbh.maharashtra.gov.in/"
NTKMA_OPEN = ("Kumbh Authority: Dhwajarohan ceremony", NTKMA + "dhwajaarohan-ceremony")
NTKMA_CLOSE = ("Kumbh Authority: Dhwajavatarana and flag lowering", NTKMA + "dhwajavatarana-and-flag-lowering")
NTKMA_CAL = ("Kumbh Authority: Snan calendar", NTKMA + "snan-calendar")
NTKMA_LIVE = ("Kumbh Authority: official live streams", NTKMA + "official-live-streams")
II_COIN = ("Incredible India: Coin Museum, Nashik", "https://www.incredibleindia.gov.in/en/maharashtra/nashik/coin-museum")
TASTEYATRA = ("TasteYatra: Nashik fasting food (secondary source)", "https://www.tasteyatra.com/india/nashik/sabudana-khichdi-vada-fasting-food")
CINEHUB = ("India Cine Hub: Rang Mahal, Chandwad", "https://www.indiacinehub.gov.in/location/rang-mahal-chandwada")
DIST_POI = ("Nashik District: Places of interest (Chandwad, Renuka Mata Temple, Someshwar, Ganga Godavari Temple)", "https://nashik.gov.in/en/tourism/places-of-interest/")
DIST_PLACES = ("Nashik District: Tourist places (Dudhsagar Waterfall, Gargoti Museum)", "https://nashik.gov.in/en/tourism/tourist-places/")
PUDHARI_RANGMAHAL = ("Pudhari, 25 March 2025: condition of the Rang Mahal at Chandwad (in Marathi)",
                     "https://pudhari.news/maharashtra/north-maharashtra/nashik/historical-rangmahal-nashik-a-game-of-disinterest-in-historical-theatre")
TOI_MONSOON = ("Times of India, July 2024: Forest dept deploys manpower, rescue kits at tourist hotspots",
               "https://timesofindia.indiatimes.com/city/nashik/forest-dept-deploys-manpower-rescue-kits-at-tourist-hotspots/amp_articleshow/111416906.cms")
SAI_REACH = ("Shri Saibaba Sansthan Trust, Shirdi: how to reach (by bus)", "https://sai.org.in/en/node/69")
MSRTC_PORTAL = ("MSRTC: online reservation portal", "https://npublic.msrtcors.com/reservation-home?deviceType=browser&faces-redirect=true")
ROUTE_GUIDE = ("Independent MSRTC route guide: Nashik to Shirdi (not an MSRTC site; page updated 6 December 2026)", "https://msrtc.shivrajsinh.in/routes/nashik-to-shirdi-bus-time-table")
TOI_EBUS = ("Times of India, 27 July 2024: MSRTC starts Nashik to Shirdi e-buses", "https://timesofindia.indiatimes.com/city/nashik/msrtc-introduces-electric-bus-service-from-nashik-to-shirdi/articleshow/112054302.cms")
NAVBHARAT = ("Navbharat Times, 25 November 2026: Tripurari Purnima deepotsav at the Godavari ghats (in Hindi)",
             "https://navbharatlive.com/maharashtra/nashik/nashik-tripuri-purnima-dev-deepawali-godavari-ghats-diya-celebration-mgb06")
TEMPLECITY = ("Temple City Nashik: Kartik Purnima 2026 (secondary source)", "https://templecitynashik.com/kartik-purnima/")
