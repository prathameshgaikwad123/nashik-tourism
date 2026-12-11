"""Shared pieces for editorial batch 03 (seven new guides).

SOURCING RULE (standing): nothing new here is marked Verified. The one dated "Verified" chip on the Nagar Pradakshina page is the site's existing fact
for the Authority's date (verified 22 Nov 2026 by the editorial team). Every other figure was read on a named page on CHECKED and carries a "Reported"
chip, or is labelled "Not yet verified". Where two sources disagree we show both. Pages we could not read on CHECKED (the UNESCO decision text, the NMC
tourism and booking pages) are not cited as read. Covers are illustrations and are captioned as such.
"""
from nt import aeo
from . import kit

CHECKED = "2026-12-11"
REP = aeo.claim("reported", short=True)
NV = aeo.claim("not_verified", short=True)
DIS = aeo.claim("disputed", short=True)

NTKMA_LIVE = ("NTKMA: Live Event Schedule", kit.PORTAL + "live-event-schedule")
NTKMA_FAQ = ("NTKMA: Frequently Asked Questions (page last updated 17 Nov 2026)", kit.PORTAL + "faqs")
NTKMA_CAL = ("NTKMA: Snan Calendar", kit.PORTAL + "snan-calendar")
IXIGO = ("ixigo: Mumbai to Nashik trains (listing for 12 December 2026; third party)", "https://www.ixigo.com/by-train-rail/mumbai-to-nashik-by-train")
CONFIRMTKT = ("ConfirmTkt: Mumbai to Nashik trains (Hindi listing; third party)", "https://www.confirmtkt.com/hi/trains/mumbai-to-nashik-train-tickets")
DIST_REACH = ("Nashik District: How to reach", "https://nashik.gov.in/en/tourism/how-to-reach/")
OALD = ("Oxford Advanced Learner's Dictionary: doolally", "https://www.oxfordlearnersdictionaries.com/definition/english/doolally")
NAM_DEOLALEE = ("National Army Museum: 'Deolalee' (watercolour sketch)", "https://collection.nam.ac.uk/detail.php?acc=1997-11-107-9")
NAM_1921 = ("National Army Museum: Colour Party, Deolali, 1921", "https://collection.nam.ac.uk/detail.php?acc=2000-09-144-5")
PIB_MARATHA = ("PIB, 4 August 2025: Maratha Military Landscapes of India (inscription and list of forts)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2152148&lang=2&reg=3")
GI_ONION = ("Geographical Indications Registry: Lasalgaon Onion (application 491)", "https://search.ipindia.gov.in/GIRPublicSearch/Application/Details/491")
APEDA_MH = ("APEDA: Maharashtra geographical indications", "https://apeda.gov.in/Maharashtra")
TOI_ONION = ("Times of India, 23 October 2026: New kharif onion arrivals begin at Lasalgaon",
             "https://timesofindia.indiatimes.com/city/nashik/new-kharif-onion-arrivals-begin-at-lasalgaon-price-trails-summer-crop/articleshow/135152047.cms")
DIC = ("Nashik District: District Industries Centre (One District One Product)", "https://nashik.gov.in/en/district-industries-centre/")
GI_PAITHANI = ("Geographical Indications Registry: Paithani Saree & Fabrics (application 150)", "https://search.ipindia.gov.in/GIRPublicSearch/Application/Details/150")
HANDLOOM_TALES = ("Handloom Tales: services (operator's own page)", "https://handloomtales.com/pages/servies")
PUDHARI = ("Pudhari, 5 December 2026: Kalidas Kalamandir online booking temporarily suspended (in Marathi)",
           "https://pudhari.news/%E0%A4%85%E0%A4%AA%E0%A4%A1%E0%A5%87%E0%A4%9F%E0%A5%8D%E0%A4%B8/nmc-temporarily-suspends-online-booking-for-mahakavi-kalidas-kalamandir-nashik-ss88")
MYR_VENUE = ("Myrangabhoomi: Mahakavi Kalidas Kala Mandir (commercial listing)", "https://myrangabhoomi.com/venue/mahakavi-kalidas-kala-mandir-nashik/")
MYR_CITY = ("Myrangabhoomi: Marathi natak in Nashik (commercial listing)", "https://myrangabhoomi.com/marathi-natak-in-nashik/")
