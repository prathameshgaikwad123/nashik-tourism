"""Shared pieces for editorial batch 10 (four new guides) and the wine-industry guide held from batch 09.

SOURCING RULE (standing): nothing new here is marked Verified. Every figure below was read on a named page on CHECKED and carries a "Reported" chip, or is
labelled "Sources differ" or "Check before you go". Pages that could not be read on CHECKED (the Ahilyanagar district pages, the SAGE and Academia pages for the
Tambat study, the Conservation Science and Practice article, the Sula history page whose content did not load, and a local nightlife site that timed out)
are not cited as read. The Tambat study is cited through its DOI record, whose abstract was read. No restaurant, cafe, mall, shop, jeweller or workshop is
named or ranked; the one winery named is Sula, which has its own guide here. Private individuals (the Sula founder, winemakers, researchers, a petitioner)
are not named. Covers are AI-generated images and are captioned as such.
"""
from nt import aeo

CHECKED = "2026-12-14"
REP = aeo.claim("reported", short=True)
NV = aeo.claim("not_verified", short=True)
DIS = aeo.claim("disputed", short=True)

# Wine
IE_WINE = ("The Indian Express: Nashik built India's wine dream (2026 feature)", "https://indianexpress.com/article/express-sunday-eye/nashik-built-indias-wine-dream-can-it-survive-what-comes-next-10630959/")
RBI_GRAPES = ("Reserve Bank of India working paper 06/2024: price dynamics and value chain of fruits (grapes)", "https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=22721")
# Silver
PIB_SILVER_2025 = ("PIB, 4 Sep 2025: HUID-based silver hallmarking begins", "https://www.pib.gov.in/Pressreleaseshare.aspx?PRID=2163768&lang=2&reg=48")
PIB_HALLMARK_2026 = ("PIB, 5 Nov 2026: hallmarking update", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2332987&lang=2&reg=48")
ANTIQUITY = ("Antiquity: ethnoarchaeology of foreign coins in India (2019 fieldwork in Nashik)", "https://www.cambridge.org/core/journals/antiquity/article/ethnoarchaeology-of-foreign-coins-in-india-reinterpreting-venetian-ducat-design-and-implications-for-archaeonumismatics/E886AB209CE40B9161B655280BDBB7B4")
# Tambat Ali
TAMBAT_DOI = ("Journal of Heritage Management 2(1), 2017, pp 53-75: Old Tambat Ali, Nashik (DOI record and abstract)", "https://doi.org/10.1177/2455929617726930")
# Fireflies
SAKAL_FIREFLY = ("Sakal, 26 May 2026: firefly festival rules at Bhandardara (in Marathi)", "https://www.esakal.com/ahmednagar/strict-rules-introduced-for-firefly-festival-only-2000-visitors-allowed-daily-sdj87")
HT_NGT = ("Hindustan Times, 2025: NGT asks for a visitor-policy report before the fireflies festival", "https://www.hindustantimes.com/cities/pune-news/ngt-asks-authorities-to-submit-report-on-visitors-policy-ahead-of-fireflies-festival-101745694298984.html")
XERCES_FIREFLY = ("Xerces Society: firefly tourism (US conservation guidance)", "https://xerces.org/endangered-species/fireflies/tourism")
# Night
MP_FACILITIES = ("Maharashtra Police, Nashik Range: facilities (emergency number)", "https://nashikrange.mahapolice.gov.in/facilities.php?lang=en")
