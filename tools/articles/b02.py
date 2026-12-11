"""Shared pieces for editorial batch 02 (seven new guides).

SOURCING RULE (standing): nothing here is marked Verified. Each figure was read on a named page on CHECKED and carries a "Reported" chip, or is labelled
"Not yet verified". Where two sources disagree we show both ("Sources differ"). Pages we could not open on CHECKED (the Citilinc portal text, the NMC
tourism pages, the Ramsar record, the BAWS letters) are not cited as read. The hero images are illustrations and are captioned as such.
"""
from nt import aeo
from . import kit

CHECKED = "2026-12-11"
REP = aeo.claim("reported", short=True)
NV = aeo.claim("not_verified", short=True)
DIS = aeo.claim("disputed", short=True)

KALPAVAS = ("NTKMA: Kalpavas and the Practice of Stay", kit.PORTAL + "kalpavas-and-the-practice-of-stay")
NTKMA_SAFETY = ("NTKMA: Safety Guidelines", kit.PORTAL + "safety-guidelines")
GARGOTI_OP = ("Gargoti Museum: About us (operator)", "https://gargoti.com/pages/about-us")
II_GARGOTI = ("Incredible India: Gargoti Museum", "https://www.incredibleindia.gov.in/en/maharashtra/nashik/gargoti-museum")
DIST_IMPORTANT = ("Nashik District: Important places", "https://nashik.gov.in/en/tourism/tourist-places/")
MT_CHIVDA = ("Maharashtra Times, 6 December 2022: Nashik chivda (in Marathi)",
             "https://maharashtratimes.com/maharashtra/nashik/the-juicy-scream-that-rushed-home/articleshow/74245257.cms")
MUSEUMS = ("Museums of India: Kalaram Mandir Satyagraha (photograph record, Dr Babasaheb Ambedkar Museum & Memorial, Pune)",
           "https://museumsofindia.gov.in/repository/record/avm_pun-P0015-452")
DIST_KALARAM = ("Nashik District: Shree Kalaram Mandir", "https://nashik.gov.in/en/tourist-place/shree-kalaram-mandir/")
TOI_RATH26 = ("Times of India, 28 March 2026: Annual processions of Shri Ram Rath and Garud Rath today",
              "https://timesofindia.indiatimes.com/city/nashik/annual-processions-of-shri-ram-rath-and-garud-rath-today/articleshow/129868813.cms")
TOI_RATH17 = ("Times of India, 7 April 2017: Traffic diversions today for festivities",
              "https://timesofindia.indiatimes.com/city/nashik/traffic-diversions-today-for-festivities/articleshow/58059191.cms")
MTDC_NANDUR = ("Maharashtra Tourism: Nandur Madhmeshwar Bird Sanctuary", "https://maharashtratourism.gov.in/wildlife/nandur-madhmeshwar-bird-sanctuary/")
II_NANDUR = ("Incredible India: Nandur Madhyameshwar Sanctuary", "https://www.incredibleindia.gov.in/en/maharashtra/nashik/nandur-madhyameshwar-sanctuary")
PIB_RAMSAR = ("PIB, 27 April 2023: India's wetlands wonder multiply", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=1920194&lang=2&reg=48")
PLAY_BUS = ("Google Play: Nashik City Bus app (Nashik Mahanagar Parivahan Mahamandal Ltd)", "https://play.google.com/store/apps/details?id=com.nmpml")
FPJ_DIGITAL = ("Free Press Journal, 25 June 2026: Nashik Citilinc launches digital ticketing",
               "https://www.freepressjournal.in/amp/pune/nashik-citilinc-launches-digital-ticketing-passengers-can-now-pay-via-upi-cards")
