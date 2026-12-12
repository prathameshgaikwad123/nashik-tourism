"""Shared pieces for editorial batch 07 (seven new guides).

SOURCING RULE (standing): nothing new here is marked Verified. Every figure below was read on a named page on CHECKED and carries a "Reported" chip,
or is labelled "Sources differ" or "Not yet verified". Pages we could not open on CHECKED (Indiahikes, forts.in, MakeMyTrip, AbhiBus, RedBus and the Incredible
India food pages) are not cited as read; where a search-result summary is used it is said so. Private individuals (historians, mandal members, a named
industrialist, a painter, outlet owners) are not named, and no restaurant or stall is named or ranked. Covers are AI-generated images and are captioned as such.
"""
from nt import aeo

CHECKED = "2026-12-12"
REP = aeo.claim("reported", short=True)
NV = aeo.claim("not_verified", short=True)
DIS = aeo.claim("disputed", short=True)

# Kapaleshwar and Muktidham
KAP_TRUST = ("Kapaleshwar Mahadev Mandir (temple website)", "https://kapaleshwar.in/")
NTKMA_REGISTER = ("Kumbh Authority: temple register and significance", "https://simhasthamahakumbh.maharashtra.gov.in/temple-register-and-significance")
MT_KALARAM = ("Maharashtra Tourism: Kalaram Temple", "https://maharashtratourism.gov.in/temple/kalaram/")
DIST_POI = ("Nashik District: Places of interest", "https://nashik.gov.in/en/tourism/places-of-interest/")
II_MUKTI = ("Incredible India: Muktidham, Nashik", "https://www.incredibleindia.gov.in/en/maharashtra/nashik/muktidham")
# Vada pav
JUSTNASHIK = ("Just Nashik: street food in Nashik", "https://justnashik.com/explorenashik/street-food-in-nashik/")
LOCALSAMOSA = ("Local Samosa: Nashik food trail", "https://www.localsamosa.com/food-and-drinks/nashik-food-trail-9359400")
SOCITY = ("So City: street food in Nashik (older article)", "https://so.city/nashik/article/find-the-7-best-spots-for-tucking-into-some-authentic-street-food-in-nashik")
# Gondeshwar
DEVALAYAM = ("Devalayam: Gondeshwar Temple, Sinnar", "https://www.devalayam.org/temple/gondeshwar-sinnar/")
HDHERITAGE = ("HD Heritage Walks: Gondeshwara Temple, Sinnar (2023)", "https://hdheritagewalks.wordpress.com/2023/09/28/gondeshwara-temple-sinnar-nashik-district-maharashtra/")
# Dhodap
WIKI_DHODAP = ("Wikipedia: Dhodap (the article carries a citations-needed banner)", "https://en.wikipedia.org/wiki/Dhodap")
FPJ_DHODAP = ("Free Press Journal, 17 Feb 2024: Dhodap Fort", "https://www.freepressjournal.in/amp/pune/exploring-nashiks-hidden-treasures-dhodap-fort")
MP_DHODAP = ("Maharashtra Planet: how to reach Dhodap Fort", "https://maharashtraplanet.com/?p=3437")
HOLIDIFY_DHODAP = ("Holidify: Dhodap trek", "https://www.holidify.com/places/nasik/dhodap-trek-sightseeing-8245.html")
# Saputara
GSRTC_ENQ = ("GSRTC: bus enquiry directory", "https://www.gsrtc.in/site/downloads/innerPages/busEnquiry.html")
GSRTC_BOOK = ("GSRTC: online reservation", "https://www.gsrtc.in/GSRTCPhonepe/")
GT_SAPUTARA = ("Gujarat Tourism: Saputara Lake", "https://gujarattourism.com/south-zone/dang/saputara-lake.html")
# Rahad
INDIAN_EXPRESS = ("Indian Express, 9 Mar 2026: Nashik's Rahad festival", "https://indianexpress.com/article/cities/pune/nashiks-rahad-festival-the-over-250-year-old-peshwa-tradition-of-plunging-into-pools-of-colour-10572564/lite/")
LOKSATTA_RAHAD = ("Loksatta, 8 Mar 2026: Rahad celebration in Old Nashik (in Marathi)", "https://www.loksatta.com/nashik/nashik-rangpanchami-tradition-rahadi-festival-celebration-dhappa-culture-old-nashik-panchavati-sap-05-5758687/lite/")
PUDHARI_RAHAD = ("Pudhari, 5 Mar 2026: Rahad found in Rajebahadur Lane (in Marathi)", "https://pudhari.news/maharashtra/north-maharashtra/nashik/peshwa-era-rahad-found-in-nashik-rajebahadur-lane-rangpanchami-tradition-sd22")
