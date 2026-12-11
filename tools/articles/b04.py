"""Shared pieces for editorial batch 04 (seven new guides).

SOURCING RULE (standing): nothing new here is marked Verified. Every figure was read on a named page on CHECKED and carries a "Reported" chip, or is
labelled "Not yet verified"; where sources disagree we show both ("Sources differ"). Pages we could not read on CHECKED (the NMC tourism pages, the
FamilySearch collection page, the PTI/ThePrint report, Britannica) are not cited as read. Covers are illustrations and are captioned as such.
"""
from nt import aeo
from . import kit
from .b02 import NTKMA_SAFETY  # noqa: F401  (re-exported for the Ramshej page)

CHECKED = "2026-12-11"
REP = aeo.claim("reported", short=True)
NV = aeo.claim("not_verified", short=True)
DIS = aeo.claim("disputed", short=True)

DIST = "https://nashik.gov.in/en/"
DIST_HIST = ("Nashik District: History", DIST + "about-district/history/")
DIST_PROM = ("Nashik District: Prominent personalities", DIST + "about-district/prominent-personality/")
DIST_PLACES = ("Nashik District: Important places (Dadasaheb Phalke Smarak entry)", "https://nashik.gov.in/?p=2818")
DIST_SAPT = ("Nashik District: Shree Saptshrungi Gad, Vani", DIST + "tourist-place/shree-saptshrungi-gad-vani/")
TOI_GENEALOGY = ("Times of India, 13 December 2015: Priests with ancient paper trail help trace family tree",
                 "https://timesofindia.indiatimes.com/city/nashik/Priests-with-ancient-paper-trail-help-trace-family-tree/articleshow/50160318.cms")
MT_VANI = ("Maharashtra Tourism: Vani (Saptashrungi Devi Temple)", "https://maharashtratourism.gov.in/temple/vani/")
SGFRL = ("SGFRL (funicular operator): official website", "https://sgfrl.com/")
SAPT_TRUST = ("Shree Saptashrung Nivasini Devi Trust: official website", "https://ssndtonline.org/")
II_FOOD = ("Incredible India: Nashik food guide", "https://www.incredibleindia.gov.in/en/maharashtra/nashik/food-guide")
LOCAL_SAMOSA = ("Local Samosa: Nashik food trail (listing; third party)", "https://www.localsamosa.com/food-and-drinks/nashik-food-trail-9359400")
PIB_PHALKE = ("PIB, 29 April 2023: National Museum of Indian Cinema celebrates Phalke's birth anniversary", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=1920738&lang=2&reg=3")
WIKI_PHALKE = ("Wikipedia: Dadasaheb Phalke (secondary source; birthplace)", "https://en.wikipedia.org/wiki/Dadasaheb_Phalke")
TOI_PHALKE = ("Times of India, 16 November 2025: NMC to redevelop Dadasaheb Phalke memorial park",
              "https://timesofindia.indiatimes.com/city/nashik/nmc-to-redevelop-dadasaheb-phalke-memorial-park/articleshow/125368453.cms")
ZP_DINDORI = ("Nashik Zilla Parishad: Dindori panchayat samiti page", "https://zpnashik.maharashtra.gov.in/en/ps-dindori/")
MT_NASHIK = ("Maharashtra Tourism: Nashik district", "https://maharashtratourism.gov.in/districts/nashik/")
LOKSATTA_RAMSHEJ = ("Loksatta, 9 December 2024: Ramshej fort conservation drive (in Marathi)",
                    "https://www.loksatta.com/nashik/nashik-ramshej-fort-conservation-shivkarya-gadkot-sanstha-campaign-ssb-93-4759480/")
WIKI_RAMSEJ = ("Wikipedia: Siege of Ramsej (secondary source)", "https://en.wikipedia.org/wiki/Siege_of_Ramsej")
MSRTC_PORTAL = ("MSRTC: online reservation portal", "https://npublic.msrtcors.com/reservation-home?deviceType=browser&faces-redirect=true")
MSRTC_STANDS = ("MSRTC: bus stand and depot directory", "https://msrtc.innowave.co.in/GeneralPages/Bus-Stands-Depots.aspx")
ROUTE_GUIDE = ("Independent MSRTC route guide: Pune to Nashik (not an MSRTC site; page updated 6 December 2026)", "https://msrtc.shivrajsinh.in/routes/pune-to-nashik-bus-time-table")
LOKBHAVAN = ("Maharashtra Lok Bhavan, 28 February 2025: Governor attends Marathi Bhasha Gaurav Din programme",
             "https://lokbhavan.maharashtra.gov.in/en/27-02-2025-governor-attends-programme-on-marathi-bhasha-gaurav-din/")
KUSUM_HOME = ("Kusumagraj Pratishthan, Nashik: website", "https://kusumagraj.org/")
KUSUM_UP = ("Kusumagraj Pratishthan: activities at the memorial (in Marathi)", "https://www.kusumagraj.org/smarak/upkram.php")
