"""City-specific Simhastha travel notes. Third-party bus listings checked 29 Dec 2026.
The figures are displayed as listed, not projected fares for festival dates.
"""
from html import escape

# Slug, state, hours, minutes, listed minimum, then native city names and advice.
ROUTES = (
    ("surat", "Gujarat", 6, 13, 266, ("Surat", "सूरत", "सूरत"), (
        "Compare a direct bus with a shared car. Check the actual Nashik drop before choosing a room. For a Ramkund visit, ask the hotel how to reach Panchavati if the bus stops outside town.",
        "सीधी बस के किराये की तुलना पूरे परिवार के लिए कार के खर्च से करें। कमरा लेने से पहले बस का आखिरी पड़ाव पूछें। रामकुंड जाना है तो होटल से पूछें कि शहर के बाहर उतरने पर पंचवटी कैसे पहुँचेंगे।",
        "थेट बसची तिकिटे आणि संपूर्ण कुटुंबासाठी गाडीचा खर्च यांची तुलना करा. खोली ठरवण्याआधी बस कुठे सोडेल ते विचारा. रामकुंडाला जाणार असाल तर शहराबाहेर उतरल्यावर पंचवटीला कसे पोहोचायचे ते हॉटेलकडून जाणून घ्या.")),
    ("ahmedabad", "Gujarat", 11, 15, 464, ("Ahmedabad", "अहमदाबाद", "अहमदाबाद"), (
        "Taking an overnight bus? Check the date you arrive before booking a room. If you reach Nashik before check-in, confirm luggage storage and ask what an early check-in costs.",
        "रात की बस से आ रहे हैं तो होटल बुक करते समय नाशिक पहुँचने की तारीख देखें। कमरा मिलने से पहले पहुँचेंगे तो सामान रखने की सुविधा और जल्दी चेक-इन का शुल्क पूछ लें।",
        "रात्रीच्या बसने येत असाल तर खोली बुक करताना नाशिकला पोहोचण्याची तारीख तपासा. खोली मिळण्याआधी पोहोचणार असाल तर सामान ठेवण्याची सोय आणि लवकर चेक-इनचे शुल्क विचारा.")),
    ("indore", "Madhya Pradesh", 8, 44, 699, ("Indore", "इंदौर", "इंदूर"), (
        "For a return cab, get the daily kilometre minimum and the cost of an extra night in writing. If your main destination is Kushavarta, compare a stay in Trimbakeshwar with a separate transfer from Nashik.",
        "आने-जाने के लिए टैक्सी ले रहे हैं तो रोज़ के न्यूनतम किलोमीटर और एक रात और रुकने का खर्च लिखित में लें। कुशावर्त जाना है तो त्र्यंबकेश्वर में ठहरने और नाशिक से अलग गाड़ी लेने का खर्च मिलाएँ।",
        "परतीसह गाडी ठरवताना रोजचे किमान किलोमीटर आणि जादा मुक्कामाचा खर्च लेखी घ्या. कुशावर्ताला जाणार असाल तर त्र्यंबकेश्वरचा मुक्काम आणि नाशिकहून वेगळी गाडी यांचा खर्च ताडून पाहा.")),
    ("hyderabad", "Telangana", 16, 57, 891, ("Hyderabad", "हैदराबाद", "हैदराबाद"), (
        "Combining Shirdi and Nashik? Ask where the tour spends the night after Shirdi. For a morning at Ramkund, plan to sleep in Nashik the night before and check the permitted drop point.",
        "शिर्डी और नाशिक दोनों जाना है तो पहले पूछें कि शिर्डी के बाद रात कहाँ रुकेंगे। सुबह रामकुंड जाना हो तो पिछली रात नाशिक में रुकें और पता करें कि गाड़ी कहाँ तक जा सकती है।",
        "शिर्डी आणि नाशिक दोन्ही ठिकाणी जाणार असाल तर शिर्डीनंतरचा मुक्काम कुठे आहे ते विचारा. सकाळी रामकुंडाला जायचे असल्यास आदल्या रात्री नाशिकमध्ये थांबा. गाडी कुठपर्यंत जाऊ शकते ते तपासा.")),
    ("bengaluru", "Karnataka", 21, 6, 1200, ("Bengaluru (Bangalore)", "बेंगलुरु", "बेंगळुरू"), (
        "Compare the long bus journey with a flight plus a road transfer. On a Pune or Shirdi itinerary, check who pays for the onward drive to Nashik. Leave Trimbakeshwar for a separate day after resting.",
        "लंबी बस यात्रा और उड़ान के बाद सड़क से आने का कुल खर्च मिलाएँ। पुणे या शिर्डी के रास्ते आ रहे हैं तो पूछें कि नाशिक तक का किराया पैकेज में है या नहीं। आराम के बाद त्र्यंबकेश्वर के लिए अलग दिन रखें।",
        "बसचा लांब प्रवास आणि विमानानंतरचा रस्तेप्रवास यांचा एकूण खर्च तपासा. पुणे किंवा शिर्डीमार्गे येताना नाशिकपर्यंतचे भाडे पॅकेजमध्ये आहे का ते विचारा. विश्रांतीनंतर त्र्यंबकेश्वरसाठी वेगळा दिवस ठेवा.")),
    ("delhi", "Delhi", 29, 1, 2199, ("Delhi", "दिल्ली", "दिल्ली"), (
        "Check rail options to Nasik Road (NK) before committing to a long bus journey. Confirm your Delhi departure station and the arrival date on the ticket. Avoid a fixed return train immediately after bathing.",
        "लंबी बस यात्रा तय करने से पहले नासिक रोड तक की ट्रेन देखें। टिकट पर दिल्ली का सही स्टेशन और पहुँचने की तारीख जाँचें। स्नान के तुरंत बाद की वापसी ट्रेन न रखें।",
        "लांबचा बस प्रवास ठरवण्याआधी नाशिक रोड पर्यंतच्या रेल्वेचा पर्याय तपासा. तिकिटावर दिल्लीतील सुटण्याचे स्थानक आणि पोहोचण्याची तारीख पाहा. स्नानानंतर लगेचच परतीची गाडी ठेवू नका.")),
)

TEXT = {
    "en": ("From your city to Nashik Kumbh 2027",
           "Choose a city for travel and stay tips. These are approximate bus times and the lowest listed one-way fares per person on redBus, checked 29 December 2026. They are not Kumbh quotes. Recheck your dates and the final stop before paying.",
           "h", "min", "from", "Fare source", "Request a quote", "Where to stay", "Compare rail options", "Surat route guide"),
    "hi": ("अपने शहर से नाशिक कुंभ 2027 कैसे पहुँचें?",
           "यात्रा और ठहरने की जानकारी के लिए शहर चुनें। बस का समय अनुमानित है। प्रति व्यक्ति एक तरफ़ का न्यूनतम किराया 29 दिसंबर 2026 को रेडबस पर देखा था। कुंभ के लिए ये दरें तय नहीं हैं। भुगतान से पहले तारीख और उतरने की जगह जाँचें।",
           "घं.", "मि.", "से", "किराये का स्रोत", "ठहरने और पूछताछ के विकल्प", "कहाँ ठहरें", "ट्रेन देखें", "सूरत मार्ग (अंग्रेज़ी)"),
    "mr": ("तुमच्या शहरातून नाशिक कुंभमेळा 2027 साठी कसे याल?",
           "प्रवास आणि मुक्कामाची माहिती पाहण्यासाठी शहर निवडा. बसचा वेळ अंदाजे आहे. एकेरी प्रवासाचे दरडोई किमान भाडे 29 डिसेंबर 2026 रोजी रेडबसवर पाहिले. हे कुंभमेळ्यासाठी ठरलेले दर नाहीत. पैसे भरण्यापूर्वी तारीख आणि उतरण्याचे ठिकाण तपासा.",
           "ता.", "मि.", "पासून", "भाड्याचा स्रोत", "मुक्काम व चौकशीचे पर्याय", "कुठे राहाल", "रेल्वे पाहा", "सूरत मार्ग (इंग्रजी)"),
}
STAY = dict(en="/blog/where-to-stay-nashik-kumbh-mela/", hi="/hi/kumbh-mela-mein-rehne-ki-vyavastha/", mr="/mr/kumbhmela-nivas-vyavastha/")
HEAD = '<link rel="stylesheet" href="/godavari/departures.css" />'


def origins():
    return {slug: names[0].split(" (")[0] + (", " + state if state != names[0] else "")
            for slug, state, _, _, _, names, _ in ROUTES}


def panel(lang):
    i = ("en", "hi", "mr").index(lang)
    title, note, hour, minute, start, buses, quote, stay, rail, surat = TEXT[lang]
    cards = []
    for slug, _, h, m, price, names, tips in ROUTES:
        city = names[i]
        fare = f"₹{price:,}"
        amount = f"{start} {fare}" if not i else f"{fare} {start}"
        route = "bangalore" if slug == "bengaluru" else slug
        url = f"https://www.redbus.in/bus-tickets/{route}-to-nashik"
        extra = f'<a href="/blog/surat-to-nashik-bus-train-road-guide/">{surat}</a>' if slug == "surat" and not i else ""
        dest = STAY[lang] if i else "/kumbh-mela-2027/plan-my-trip/"
        rail_label = ("IRCTC", "आईआरसीटीसी", "आयआरसीटीसी")[i]
        source = ("redBus", "रेडबस", "रेडबस")[i]
        evidence = (f'<a href="{url}">{buses} · {source}</a>' if not i else
                    f'<a href="/kumbh-mela-2027/#from-{slug}">{buses} · {source} ({("","अंग्रेज़ी","इंग्रजी")[i]})</a>')
        cards.append(f"""<details class="dep-card" id="from-{slug}">
<summary><strong>{city}</strong><span>{h} {hour} {m} {minute} · {amount}</span></summary>
<p>{escape(tips[i])}</p><div class="dep-links">
{evidence}{extra}
<a href="{dest}?origin={slug}#trip-enquiry">{quote} →</a></div></details>""")
    return f"""<div id="from-your-city" class="dep" role="region" aria-labelledby="dep-heading">
<h2 id="dep-heading">{title}</h2><p>{note}</p>
<div class="dep-grid">{''.join(cards)}</div>
<div class="dep-links"><a href="{STAY[lang]}">{stay}</a>
<a href="https://www.irctc.co.in/nget/train-search">{rail} · {rail_label}</a></div></div>"""
