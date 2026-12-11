"""Shared pieces for editorial batch 05 (seven new guides).

SOURCING RULE (standing): nothing new here is marked Verified. Every figure was read on a named page on CHECKED and carries a "Reported" chip, or is
labelled "Not yet verified". Pages we could not read on CHECKED (NMC tourism pages, UNESCO, NDTV, MakeMyTrip, Central Railway timetables) are not
cited as read. Private individuals (priests, shop founders, mask-makers, researchers, officials) are not named. Covers are AI-generated images.
"""
from nt import aeo

CHECKED = "2026-12-11"
REP = aeo.claim("reported", short=True)
NV = aeo.claim("not_verified", short=True)
DIS = aeo.claim("disputed", short=True)

DIST = "https://nashik.gov.in/en/"
DIST_MANGI = ("Nashik District: Mangi Tungi Temple", DIST + "tourist-place/mangi-tungi-temple/")
DIST_DHAMMA = ("Nashik District: Dhammagiri Vipassana Centre", DIST + "tourist-place/dhammagiri-vipassana-centre/")
PIB_AHIMSA = ("PIB, 22 October 2018: Vishwashanti Ahimsa Sammelan at Mangi Tungi", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=1550682&lang=2&reg=48")
VRIDHAMMA = ("Vipassana International Academy, Dhamma Giri: official website", "https://giri.vridhamma.org/")
DHAMMA_SCHEDULE = ("Dhamma.org: course schedule for Dhamma Giri", "https://www.dhamma.org/en/schedules/schgiri/")
II_FOOD = ("Incredible India: Nashik food guide", "https://www.incredibleindia.gov.in/en/maharashtra/nashik/food-guide")
DH_BELLS = ("Deccan Herald, 3 December 2016: The journey of church bells to temples", "https://www.deccanherald.com/amp/content/584659/journey-church-bells-temples.html")
DEVALAYAM = ("Devalayam: Naroshankar Temple, Nashik (secondary source)", "https://www.devalayam.org/temple/naroshankar-nashik/")
ENVSTAT = ("Maharashtra Directorate of Economics and Statistics: Environment Statistics of Maharashtra, Statement 1.10 (printed page 32)",
           "https://mahaces.maharashtra.gov.in/files/publication/Environment_Statistics_Maharashtra.pdf")
SAKAL_MAMDAPUR = ("Sakal, 22 August 2026: Rajapur-Mamdapur wildlife report (in Marathi)",
                  "https://www.esakal.com/uttar-maharashtra/nashik/rajapur-mamdapur-wildlife-conservation-area-deer-blackbuck-population-yeola-nashik-maharashtra-tourism-forest-news-bam92")
MAHAFOREST = ("Maharashtra Forest Department: official website", "https://mahaforest.gov.in/")
WIKI_KASARA = ("Wikipedia: Kasara railway station (secondary source)", "https://en.wikipedia.org/wiki/Kasara_railway_station")
WIKIVOYAGE = ("Wikivoyage: Nashik (secondary travel guide)", "https://en.wikivoyage.org/wiki/Nashik")
MSRTC_PORTAL = ("MSRTC: online reservation portal", "https://npublic.msrtcors.com/reservation-home?deviceType=browser&faces-redirect=true")
MTDC_BOHADA = ("MTDC Heritage Villages: Bohada mask", "https://heritagevillagesmtdc.com/experience/bohada-mask/")
MTDC_FEST = ("MTDC Heritage Villages: Nashik Festival 2026", "https://heritagevillagesmtdc.com/events/nashik-festival-2026/")
