"""Shared pieces for editorial batch 09 (six new guides; the wine-industry draft is held until its cover arrives).

SOURCING RULE (standing): nothing new here is marked Verified. Every figure below was read on a named page on CHECKED and carries a "Reported" chip, or is
labelled "Sources differ" or "Check before you go". Pages that could not be opened on CHECKED (the Sula experiences page, AbhiBus, Rome2Rio, IRCTC, NTES,
the NHAI and MSRDC sites) are not cited as read. No restaurant, cafe or shop is named or ranked, and private individuals named in press reports are not
named here. Covers are AI-generated images and are captioned as such.
"""
from nt import aeo

CHECKED = "2026-12-14"
REP = aeo.claim("reported", short=True)
NV = aeo.claim("not_verified", short=True)
DIS = aeo.claim("disputed", short=True)

DESHDOOT_DUG = ("Deshdoot, 17 Jul 2026: entry ban at Dugarwadi waterfall (in Marathi)", "https://deshdoot.com/nashik-news-dugarwadi-waterfall-closed-for-tourist/")
HS_DUG = ("Hindusthan Samachar, 18 Jul 2026: Dugarwadi waterfall closed indefinitely (in Marathi)", "https://marathi.hindusthansamachar.in/Encyc/2026/7/18/Dugarwadi-waterfall-closed-.php")
TRIVIO_DUG = ("Trivio: Dugarwadi waterfall guide (secondary; used for location only)", "https://nashik.sooubh.in/guides/dugarwadi-waterfall-trimbak-complete-guide")
II_TRING = ("Incredible India: Tringalwadi Fort", "https://www.incredibleindia.gov.in/en/maharashtra/nashik/tringalwadi-fort")
MT_IGATPURI = ("Maharashtra Tourism: Igatpuri", "https://maharashtratourism.gov.in/nature/igatpuri/")
PIB_ASI = ("PIB, 2016: centrally protected monuments in Maharashtra", "https://www.pib.gov.in/newsite/PrintRelease.aspx?lang=2&reg=48&relid=137167")
II_FOOD = ("Incredible India: Nashik food guide", "https://www.incredibleindia.gov.in/en/maharashtra/nashik/food-guide")
ASI_FAQ = ("Archaeological Survey of India: FAQ on photography and filming", "https://asi.nic.in/HQ/faq/")
GSRTCBUS = ("GSRTCbus.in: Surat to Nashik timetable (unofficial listing)", "https://www.gsrtcbus.in/surat-to-nashik-bus")
ETRAIN = ("etrain.info: Surat to Nasik Road via Kalyan (third-party planner)", "https://etrain.info/trains/Surat-ST-to-Nasik-Road-NK-via-Kalyan-Jn-KYN")
DISTFROM_232 = ("DistancesFrom: Surat to Nashik via Saputara, 232 km (third-party)", "https://www.distancesfrom.com/in/directions-from-Surat-to-Nashik-via-Saputara/DirectionHistory/124049.aspx")
DISTFROM_263 = ("DistancesFrom: Surat to Nashik via Saputara, 263 km (third-party)", "https://www.distancesfrom.com/in/directions-from-Surat-to-Nashik-Maharashtra-via-Saputara/DirectionHistory/1371890.aspx")
