(function () {
  "use strict";
  // This page carries its own CSS (tools/inline-home-css.py). Fetch the shared file for the next page once nothing here needs the line.
  window.addEventListener("load", () => {
    const next = document.createElement("link");
    next.rel = "prefetch";
    next.as = "style";
    next.href = document.querySelector('style[data-from^="/style.css"]').dataset.from; // with its version, so the next page finds it
    document.head.append(next);
  });
  const controls = document.querySelector("#nt-controls");
  document.querySelector("#mainNav .nav-tools").prepend(controls);
  controls.hidden = false;
  // The header link goes to /plan-your-trip/ everywhere; here it opens the planner in place.
  const ask = document.querySelector("#mainNav .nav-cta");
  document.querySelector("#nt-river").classList.add("interactive");
  const base = "https://nashiktourism.com",
    $ = (q) => document.querySelector(q),
    all = (q) => Array.from(document.querySelectorAll(q));
  const arrow =
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12H20M13 5l7 7-7 7"/></svg>';
  const icons = [
    "M3 19V5m0 10h18v4M3 9h6a3 3 0 013 3v3M12 9h6a3 3 0 013 3v3M6 12h2",
    "M5 3h14v18H5zM9 7h6M9 11h.5m5 0h.5M9 14h.5m5 0h.5M9 17h.5m5 0h.5",
    "M2 6l7-3 6 3 7-3v15l-7 3-6-3-7 3zM9 3v15M15 6v15",
    "M5 3h14a2 2 0 012 2v14a2 2 0 01-2 2H5a2 2 0 01-2-2V5a2 2 0 012-2zM10 17V7h3a3 3 0 010 6h-3",
  ];
  const enquiry = "/kumbh-mela-2027/plan-my-trip/#trip-enquiry";
  const tools = [
    "/blog/where-to-stay-nashik-kumbh-mela/#stay-finder",
    "/kumbh-mela-2027/plan-my-trip/#trip-budget",
    "/kumbh-mela-2027/map/",
    "/blog/nashik-kumbh-mela-2027-parking-shuttle-bus/#parking-route-finder",
  ];
  const images = ["dusk", "igatpuri-hero", "sula-vineyards-hero"],
    paths = [
      "/kumbh-mela-2027/",
      "/discover-nashik/igatpuri/",
      "/discover-nashik/sula-vineyards/",
    ];
  const cards = [
    "how-nashik-got-its-name-history",
    "kapaleshwar-temple-nashik-nandi-tradition",
    "pandavleni-caves-history-nashik",
    "nashik-misal-pav-food-guide",
    "maharashtrian-thali-nashik-food-guide",
    "old-nashik-sweets-jalebi-khurchan-wadi",
    "anjaneri-hills-trek-guide-nashik",
    "gangapur-dam-nashik-boating-sunset",
    "someshwar-dudhsagar-waterfall-nashik",
  ];
  const copy = {
    en: {
      nav: [
        "Explore",
        "Kumbh Mela 2027",
        "Travel guides",
        "Plan my trip",
        "Menu",
        "Previous scene",
        "Next scene",
      ],
      hero: [
        [
          "Maharashtra, India",
          "Discover <em>Nashik</em>",
          "Walk the Godavari ghats at dusk, explore Panchavati and plan your visit to Simhastha 2027.",
          "Plan your Kumbh visit",
        ],
        [
          "The Western Ghats",
          "Escape to <em>Igatpuri</em>",
          "Follow the hills west of Nashik for misty valleys and quiet lakes.",
          "Explore Igatpuri",
        ],
        [
          "Wine country",
          "Visit <em>Sula</em>",
          "Plan an afternoon among the vines on the outskirts of Nashik.",
          "Visit the vineyards",
        ],
      ],
      tools: [
        "Find a stay",
        "36 places to compare",
        "Trip budget",
        "Estimate your costs",
        "Kumbh map",
        "Explore the ghats",
        "Parking & buses",
        "Check your route",
      ],
      title: "Explore <em>your way</em>",
      filters: ["Heritage", "Food", "Nature"],
      places: [
        "Old Nashik",
        "The story behind the city’s name",
        "Kapaleshwar Temple",
        "The temple without a Nandi",
        "Pandavleni Caves",
        "Rock-cut history above the city",
        "Nashik misal",
        "A spicy start to the day",
        "Maharashtrian thali",
        "A local lunch, dish by dish",
        "Old city sweets",
        "Jalebi, khurchan and wadi",
        "Anjaneri Hills",
        "Plan a trek in the Sahyadris",
        "Gangapur Dam",
        "Sunset by the water",
        "Someshwar Falls",
        "A riverside stop near the city",
      ],
      note: "Illustrative images created with AI",
      help: "Ask for help planning your trip",
    },
    hi: {
      nav: [
        "नाशिक घूमें",
        "कुंभ मेला 2027",
        "यात्रा गाइड",
        "यात्रा की योजना बनाएँ",
        "मेन्यू",
        "पिछला दृश्य",
        "अगला दृश्य",
      ],
      hero: [
        [
          "महाराष्ट्र, भारत",
          "आइए <em>नाशिक</em>",
          "गोदावरी के घाटों पर शाम बिताएँ, पंचवटी घूमें और सिंहस्थ 2027 की तैयारी करें।",
          "कुंभ यात्रा की तैयारी करें",
        ],
        [
          "पश्चिमी घाट",
          "चलें <em>इगतपुरी</em>",
          "नाशिक के पश्चिम में धुंध से ढकी घाटियों और शांत झीलों की सैर करें।",
          "इगतपुरी घूमें",
        ],
        [
          "अंगूर के बाग",
          "घूमिए <em>सुला</em>",
          "नाशिक के बाहरी इलाके में अंगूर के बागों के बीच एक दोपहर बिताएँ।",
          "सुला की जानकारी लें",
        ],
      ],
      tools: [
        "कहाँ ठहरें",
        "36 जगहों की तुलना करें",
        "यात्रा का बजट",
        "खर्च का अनुमान लगाएँ",
        "कुंभ का नक्शा",
        "नक्शे पर घाट देखें",
        "पार्किंग और बसें",
        "मार्ग देखें",
      ],
      title: "नाशिक <em>अपनी पसंद से</em>",
      filters: ["विरासत", "खानपान", "प्रकृति"],
      places: [
        "पुराना नाशिक",
        "शहर के नाम की कहानी",
        "कपालेश्वर मंदिर",
        "जहाँ नंदी की प्रतिमा नहीं है",
        "पांडवलेणी गुफाएँ",
        "पहाड़ में तराशा गया इतिहास",
        "नाशिक की मिसल",
        "तीखे नाश्ते से दिन की शुरुआत",
        "महाराष्ट्रीय थाली",
        "स्थानीय पकवानों का स्वाद",
        "पुराने शहर की मिठाइयाँ",
        "जलेबी, खुरचन और वड़ी",
        "अंजनेरी की पहाड़ियाँ",
        "सह्याद्रि में ट्रेक की तैयारी",
        "गंगापुर बाँध",
        "पानी के किनारे सूर्यास्त",
        "सोमेश्वर झरना",
        "शहर के पास नदी की सैर",
      ],
      note: "ये सांकेतिक चित्र एआई से बनाए गए हैं।",
      help: "यात्रा की योजना बनाने में मदद लें",
    },
    mr: {
      nav: [
        "नाशिक फिरा",
        "कुंभमेळा 2027",
        "प्रवास मार्गदर्शक",
        "सहलीचे नियोजन करा",
        "मेनू",
        "मागील दृश्य",
        "पुढील दृश्य",
      ],
      hero: [
        [
          "महाराष्ट्र, भारत",
          "अनुभवा <em>नाशिक</em>",
          "गोदाकाठी संध्याकाळ घालवा, पंचवटी फिरा आणि सिंहस्थ 2027 च्या यात्रेचे नियोजन करा.",
          "कुंभयात्रेची तयारी करा",
        ],
        [
          "सह्याद्री",
          "चला <em>इगतपुरीला</em>",
          "नाशिकच्या पश्चिमेला धुक्यात हरवलेल्या दऱ्या आणि शांत तलावांची सफर करा.",
          "इगतपुरी फिरा",
        ],
        [
          "द्राक्षबागा",
          "फिरूया <em>सुलामध्ये</em>",
          "नाशिकच्या बाहेर द्राक्षवेलींमध्ये निवांत दुपार घालवा.",
          "सुलाची माहिती घ्या",
        ],
      ],
      tools: [
        "मुक्कामाची सोय",
        "36 ठिकाणांची तुलना करा",
        "प्रवासाचे बजेट",
        "खर्चाचा अंदाज घ्या",
        "कुंभमेळ्याचा नकाशा",
        "नकाशावर घाट पाहा",
        "पार्किंग आणि बस",
        "मार्ग तपासा",
      ],
      title: "नाशिक <em>तुमच्या आवडीनुसार</em>",
      filters: ["वारसा", "खाद्यभ्रमंती", "निसर्ग"],
      places: [
        "जुने नाशिक",
        "शहराच्या नावामागची गोष्ट",
        "कपालेश्वर मंदिर",
        "नंदी नसलेले शिवमंदिर",
        "पांडवलेणी",
        "कातळात कोरलेला इतिहास",
        "नाशिकची मिसळ",
        "दिवसाची झणझणीत सुरुवात",
        "महाराष्ट्रीय थाळी",
        "स्थानिक पदार्थांची चव",
        "जुन्या नाशिकचा गोडवा",
        "जिलबी, खुरचन आणि वडी",
        "अंजनेरीचा डोंगर",
        "सह्याद्रीत भटकंतीची तयारी",
        "गंगापूर धरण",
        "पाण्याकाठी मावळतीचे रंग",
        "सोमेश्वर धबधबा",
        "शहराजवळ गोदाकाठची सफर",
      ],
      note: "प्रतीकात्मक चित्रे एआयच्या मदतीने तयार केली आहेत.",
      help: "सहलीच्या नियोजनासाठी मदत घ्या",
    },
  };
  let words = {}; // {hi, mr} from /godavari/home-lang.json, once a language is chosen
  let lang = "en",
    category = 0;
  try {
    lang = sessionStorage.getItem("nt-river-language");
  } catch {}
  if (!["en", "hi", "mr"].includes(lang)) lang = "en";
  const linkTo = (a, path) => {
    a.href = (words[lang] && words[lang].links[path]) || path;
  };
  const calendar =
    '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M7 3v4m10-4v4M3 10h18M8 14h2m4 0h2m-8 3h2"/></svg>';

  const features = {
    en: [
      "Nashik",
      "Explore the ghats of Panchavati, the vineyards of Sula and the hills of Igatpuri.",
      "Kumbh 2027 guide",
      "Build a day plan",
      "Highlights",
      "Sula Vineyards",
      "A day among the vines",
      "Igatpuri",
      "Waterfalls and misty hills",
      "Explore Nashik",
      "Trip enquiry",
    ],
    hi: [
      "नाशिक",
      "पंचवटी के घाटों से सुला के अंगूर के बागों और इगतपुरी की पहाड़ियों तक घूमें।",
      "कुंभ 2027 गाइड",
      "दिन की योजना बनाएँ",
      "ख़ास जगहें",
      "सुला वाइनयार्ड्स",
      "अंगूर के बागों में एक दिन",
      "इगतपुरी",
      "झरने और धुंध से ढकी पहाड़ियाँ",
      "नाशिक घूमें",
      "यात्रा की पूछताछ",
    ],
    mr: [
      "नाशिक",
      "पंचवटीचे घाट, सुलाच्या द्राक्षबागा आणि इगतपुरीच्या डोंगरांची सफर करा.",
      "कुंभमेळा 2027",
      "दिवसाचे नियोजन करा",
      "खास ठिकाणे",
      "सुला वाइनयार्ड्स",
      "एक दिवस द्राक्षबागेत",
      "इगतपुरी",
      "धबधबे आणि धुक्यातील डोंगर",
      "नाशिक फिरा",
      "सहलीची चौकशी",
    ],
  };
  const groups = [
    [0, 9, 10],
    [1, 2, 0],
    [3, 4, 5],
    [6, 7, 8],
  ];
  const hrefFor = (n) =>
    n === 9 ? paths[2] : n === 10 ? paths[1] : "/blog/" + cards[n] + "/";
  const imgFor = (n) =>
    n >= 9
      ? "/img/hero/" + images[n === 9 ? 2 : 1].replace("-hero", "-grid-640") + ".webp"
      : "/img/blog/" + cards[n] + "-card.webp";
  // Smaller copies for smaller screens. `sizes` is the drawn width of the picture, which is wider than its card where
  // object-fit crops the sides. Same values as the static cards in tools/templates/home/godavari.html.
  const sizesFor = (n) =>
    n === 9
      ? "(max-width: 740px) calc(123vw - 49px), (max-width: 990px) 65vw, (max-width: 1700px) 42vw, 687px"
      : n === 10
        ? "(max-width: 740px) calc(100vw - 40px), (max-width: 990px) 49vw, (max-width: 1700px) 31vw, 511px"
        : "(max-width: 740px) calc(104vw - 42px), (max-width: 990px) 55vw, (max-width: 1700px) 35vw, 580px";
  const srcsetFor = (n) => {
    const full = imgFor(n),
      base = full.replace(/(-640)?\.webp$/, "");
    return (n >= 9 ? [400, 540] : [400, 540, 700])
      .map((w) => base + "-" + w + ".webp " + w + "w, ")
      .join("") + full + (n >= 9 ? " 640w" : " 960w");
  };
  for (const key in features) {
    const f = features[key];
    copy[key].places.push(...f.slice(5, 9));
    copy[key].filters.unshift(f[4]);
    copy[key].title = f[9];
  }
  function scene() {
    const f = features[lang];
    $("#kicker").innerHTML =
      '<svg viewBox="0 0 40 24" aria-hidden="true"><path d="M1 18h38M8 22h24M10 18a10 10 0 0 1 20 0M20 1v3M9 4l2 3M2 10l4 2M31 4l-2 3M38 10l-4 2"/></svg>' +
      copy[lang].hero[0][0];
    $("#story h1").textContent = f[0];
    $("#story p").textContent = f[1];
    $("#primary").innerHTML = f[2] + arrow;
    linkTo($("#primary"), paths[0]);
    $("#itineraries").innerHTML = calendar + f[3];
  }
  function picks() {
    const t = copy[lang];
    all("#categories button").forEach((b, i) =>
      b.setAttribute("aria-pressed", i === category),
    );
    $("#picks").innerHTML = groups[category]
      .map(
        (n) =>
          '<a class="pick"><img alt="" loading="lazy" ' + (n >= 9 ? 'width="1600" height="900"' : 'width="960" height="640"') + ' srcset="' +
          srcsetFor(n) +
          '" sizes="' +
          sizesFor(n) +
          '" src="' +
          imgFor(n) +
          '"><span class="circle">' +
          arrow +
          "</span><strong>" +
          t.places[2 * n] +
          "</strong><small>" +
          t.places[2 * n + 1] +
          "</small></a>",
      )
      .join("");
    all("#picks .pick").forEach((a, i) =>
      linkTo(a, hrefFor(groups[category][i])),
    );
    bookmarks();
  }
  function render() {
    const t = copy[lang];
    const placeLabels = {
      en: ["Trimbakeshwar", "Panchavati & Ramkund", "Pandavleni Caves", "All destinations →"],
      hi: ["त्र्यंबकेश्वर", "पंचवटी और रामकुंड", "पांडवलेणी गुफाएँ", "सभी जगहें →"],
      mr: ["त्र्यंबकेश्वर", "पंचवटी आणि रामकुंड", "पांडवलेणी", "सर्व ठिकाणे →"]
    };
    all("#place-links a").forEach((a,i) => a.textContent = placeLabels[lang][i]);
    $("#nt-river").lang = lang;
    $("#nt-controls").lang = lang;
    all("#languages button").forEach((b) =>
      b.setAttribute("aria-pressed", b.lang === lang),
    );
    ask.innerHTML = t.nav[3] + arrow;
    ask.lang = lang;
    $("#dock").innerHTML = tools
      .map(
        (p, i) =>
          '<a><i><svg viewBox="0 0 24 24" aria-hidden="true"><path d="' +
          icons[i] +
          '"/></svg></i><div><strong>' +
          t.tools[2 * i] +
          "</strong><small>" +
          t.tools[2 * i + 1] +
          "</small></div>" +
          arrow +
          "</a>",
      )
      .join("");
    all("#dock a").forEach((a, i) => linkTo(a, tools[i]));
    $("#explore h2").innerHTML = t.title;
    $("#categories").innerHTML = t.filters
      .map((label) => "<button>" + label + "</button>")
      .join("");
    all("#categories button").forEach(
      (b, i) =>
        (b.onclick = () => {
          category = i;
          picks();
        }),
    );
    $(".river-end small").textContent = t.note;
    scene();
    picks();
  }
  all("#languages button").forEach(
    (b) =>
      (b.onclick = () => {
        lang = b.lang;
        render();
        translatePage();
        try {
          sessionStorage.setItem("nt-river-language", lang);
        } catch {}
      }),
  );

  const plannerCopy = {
    en: [
      "Your Nashik trip",
      "Suggested itinerary",
      "1 day",
      "2 days",
      "3 days",
      "Day",
      "Save",
      "Remove",
      "Saved places",
      "Tap the bookmark on a guide to save it here.",
      "Copy plan",
      "Trip enquiry",
      "Plan copied",
      "Close",
      "Browse more itineraries",
      "View plan",
      "Saved in this tab",
      "Copy this text",
    ],
    hi: [
      "आपकी नाशिक यात्रा",
      "सुझाई गई योजना",
      "1 दिन",
      "2 दिन",
      "3 दिन",
      "दिन",
      "सहेजें",
      "हटाएँ",
      "सहेजी गई जगहें",
      "गाइड यहाँ सहेजने के लिए उसका बुकमार्क दबाएँ।",
      "योजना कॉपी करें",
      "पूछताछ करें",
      "योजना कॉपी हो गई",
      "बंद करें",
      "और यात्रा योजनाएँ देखें",
      "योजना देखें",
      "इस टैब में सहेजा गया",
      "यह टेक्स्ट कॉपी करें",
    ],
    mr: [
      "तुमची नाशिक सहल",
      "सुचवलेले नियोजन",
      "1 दिवस",
      "2 दिवस",
      "3 दिवस",
      "दिवस",
      "जतन करा",
      "काढा",
      "जतन केलेली ठिकाणे",
      "आवडते ठिकाण जतन करण्यासाठी बुकमार्कवर टॅप करा.",
      "नियोजन कॉपी करा",
      "चौकशी करा",
      "नियोजन कॉपी झाले",
      "बंद करा",
      "इतर सहलींचे पर्याय पाहा",
      "सहल पाहा",
      "या टॅबमध्ये जतन केले",
      "हा मजकूर कॉपी करा",
    ],
  };
  const mark =
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v17l-6-4-6 4z"/></svg>';
  const duplicate =
    '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="8" y="8" width="13" height="13" rx="3"/><path d="M16 5V4a1 1 0 0 0-1-1H5a2 2 0 0 0-2 2v10q0 1 2 1"/></svg>';
  const shortlist = new Set(),
    plan = $("#plan"),
    days = [
      [3, 1, 0],
      [2, 4, 7],
      [8, 5],
    ],
    storageKey = "nt-river-places-v1";
  let lengthOfVisit = 1;
  try {
    for (const i of JSON.parse(sessionStorage.getItem(storageKey) || "[]"))
      if (Number.isInteger(i) && i >= 0 && i <= 10) shortlist.add(i);
  } catch {}
  const titleFor = (i) => copy[lang].places[i * 2];
  const pageFor = (i) => base + hrefFor(i);
  const num = String;
  function toggle(i) {
    if (shortlist.has(i)) shortlist.delete(i);
    else shortlist.add(i);
    try {
      sessionStorage.setItem(storageKey, JSON.stringify([...shortlist]));
    } catch {}
    refreshSaves();
    if (plan.open) fillPlan();
  }
  function refreshSaves() {
    const t = plannerCopy[lang];
    all("#picks .save").forEach((b, i) => {
      const n = groups[category][i],
        on = shortlist.has(n);
      b.setAttribute("aria-pressed", on);
      b.setAttribute("aria-label", t[on ? 7 : 6] + " · " + titleFor(n));
      b.title = b.getAttribute("aria-label");
    });
    all(".badgeCount").forEach((el) => el.remove());
    if (shortlist.size)
      for (const el of [ask])
        el.insertAdjacentHTML(
          "beforeend",
          '<span class="badgeCount">' + num(shortlist.size) + "</span>",
        );
    $("#myPlan").hidden = !shortlist.size;
    $("#myPlan").innerHTML = mark + t[15] + " (" + num(shortlist.size) + ")";
  }
  function bookmarks() {
    all("#picks .pick").forEach((a, i) => {
      const wrap = document.createElement("article");
      a.replaceWith(wrap);
      wrap.append(a);
      const b = document.createElement("button");
      b.className = "save";
      b.innerHTML = mark;
      b.onclick = () => toggle(groups[category][i]);
      wrap.append(b);
    });
    refreshSaves();
  }
  function fillPlan() {
    const t = plannerCopy[lang];
    $("#line").textContent = t[1];
    $("#planTitle").textContent = t[0];
    $("#close").setAttribute("aria-label", t[13]);
    all("#durations button").forEach((b, i) => {
      b.textContent = t[i + 2];
      b.setAttribute("aria-pressed", lengthOfVisit === i + 1);
      b.onclick = () => {
        lengthOfVisit = i + 1;
        fillPlan();
      };
    });
    $("#route").innerHTML =
      days
        .slice(0, lengthOfVisit)
        .map(
          (day, d) =>
            '<section class="day"><h3>' +
            t[5] +
            " " +
            num(d + 1) +
            "</h3>" +
            day
              .map(
                (i) =>
                  '<a href="' +
                  pageFor(i) +
                  '" target="_blank" rel="noopener"><img alt="" src="' +
                  imgFor(i) +
                  '"><div><strong>' +
                  titleFor(i) +
                  "</strong><small>" +
                  copy[lang].places[i * 2 + 1] +
                  "</small></div>" +
                  arrow +
                  "</a>",
              )
              .join("") +
            "</section>",
        )
        .join("") +
      '<a class="more" target="_blank" rel="noopener" href="' +
      base +
      '/plan-your-trip/#itineraries">' +
      t[14] +
      arrow +
      "</a>";
    $("#saved").innerHTML =
      "<h3>" +
      t[8] +
      " (" +
      num(shortlist.size) +
      ")</h3>" +
      (shortlist.size
        ? [...shortlist]
            .map(
              (i) =>
                '<div class="entry"><a href="' +
                pageFor(i) +
                '" target="_blank" rel="noopener">' +
                titleFor(i) +
                '</a><button data-i="' +
                i +
                '">' +
                t[7] +
                "</button></div>",
            )
            .join("")
        : "<small>" + t[9] + "</small>");
    all("#saved .entry button").forEach(
      (b) =>
        (b.onclick = () => {
          toggle(Number(b.dataset.i));
          ($("#saved button") || $("#share")).focus();
        }),
    );
    $("#quote").innerHTML = t[11] + arrow;
    linkTo($("#quote"), enquiry);
    $("#share").innerHTML = duplicate + t[10];
    $("#response").replaceChildren();
  }
  function openPlan() {
    fillPlan();
    plan.showModal();
    plan.scrollTop = 0;
  }
  $("#share").onclick = async () => {
    const t = plannerCopy[lang];
    const txt = [
      t[0],
      ...days
        .slice(0, lengthOfVisit)
        .map(
          (d, i) =>
            t[5] + " " + num(i + 1) + " — " + d.map(titleFor).join(" → "),
        ),
      ...(shortlist.size
        ? [t[8], ...[...shortlist].map((i) => titleFor(i) + " " + pageFor(i))]
        : []),
      base + "/plan-your-trip/#itineraries",
    ].join("\n");
    try {
      await navigator.clipboard.writeText(txt);
      $("#response").textContent = t[12];
    } catch {
      const area = document.createElement("textarea");
      area.readOnly = true;
      area.value = txt;
      area.setAttribute("aria-label", t[17]);
      $("#response").replaceChildren(area);
      area.focus();
      area.select();
    }
  };
  $("#close").onclick = () => plan.close();
  plan.onclick = (e) => {
    if (e.target === plan && e.clientX < plan.getBoundingClientRect().left)
      plan.close();
  };
  $("#explore").insertAdjacentHTML(
    "beforeend",
    '<button id="myPlan" class="button" hidden></button>',
  );
  ask.setAttribute("role", "button");
  ask.setAttribute("aria-haspopup", "dialog");
  ask.onkeydown = (e) => {
    if (e.key === " ") ask.onclick(e);
  };
  for (const b of [ask, ...all("#myPlan,#itineraries")])
    b.onclick = (e) => {
      e.preventDefault();
      openPlan();
    };
  /* The rest of the page: header, menus, every section and the footer. The English page is the source; each text is swapped by its
     exact English wording (tools/build-home-lang.py), so anything without a current translation simply stays in English. */
  const english = new WeakMap(); // text node or element -> what it said in English
  const SKIP =
    "script,style,svg,#nt-river,#nt-controls,.nav-cta,[data-weather-ready],[data-countdown],[data-t],#langNote,#nt-consent";
  const LABELS = ["aria-label", "placeholder", "alt"];
  const tidy = (s) => s.replace(/\s+/g, " ").trim();
  let shown = "en";
  const original = (key, now) => {
    if (!english.has(key)) {
      // A node drawn while another language was on (the search dialog redraws its suggestions): find its English again.
      const t = shown === "en" ? null : words[shown].text;
      const back = t && Object.keys(t).find((k) => t[k] === tidy(now));
      english.set(key, back || now);
    }
    return english.get(key);
  };
  function swapPage() {
    const w = lang === "en" ? null : words[lang];
    if (!w && (lang !== "en" || shown === "en")) return;
    const walk = document.createTreeWalker(document.body, 5, {
      acceptNode: (n) => (n.nodeType === 1 && n.matches(SKIP) ? 2 : 1),
    });
    const texts = [],
      labelled = [];
    while (walk.nextNode()) {
      const n = walk.currentNode;
      if (n.nodeType === 3) {
        if (/\S/.test(n.nodeValue)) texts.push(n);
      } else if (LABELS.some((a) => n.hasAttribute(a))) labelled.push(n);
    }
    for (const n of texts) {
      const en = original(n, n.nodeValue),
        t = w && w.text[tidy(en)];
      n.nodeValue = t
        ? en.match(/^\s*/)[0] + t + en.match(/\s*$/)[0]
        : en;
      const p = n.parentElement;
      if (w && !t && /[A-Za-z]{2}/.test(en) && !p.lang) {
        p.lang = "en";
        p.dataset.fallback = "";
      } else if ("fallback" in p.dataset && (!w || t)) {
        p.removeAttribute("lang");
        delete p.dataset.fallback;
      }
    }
    for (const n of labelled) {
      if (!english.has(n))
        english.set(
          n,
          Object.fromEntries(LABELS.map((a) => [a, n.getAttribute(a)])),
        );
      for (const [a, en] of Object.entries(english.get(n)))
        if (en) n.setAttribute(a, (w && w.text[tidy(en)]) || en);
    }
    for (const n of all("[data-t]")) {
      if (!english.has(n)) english.set(n, n.innerHTML);
      n.innerHTML = (w && w.blocks[n.dataset.t]) || english.get(n);
    }
    for (const a of all("a[href]")) {
      if (a.closest("#nt-river")) continue;
      if (!a.dataset.en) a.dataset.en = a.getAttribute("href");
      a.setAttribute("href", (w && w.links[a.dataset.en]) || a.dataset.en);
    }
    for (const n of all("[data-countdown]")) {
      const days = parseInt(n.textContent, 10) || 0;
      n.dataset.lang = lang;
      n.textContent = {
        en: days === 0 ? "today" : days === 1 ? "1 day" : days + " days",
        hi: days === 0 ? "आज" : days + " दिन",
        mr: days === 0 ? "आज" : days === 1 ? "1 दिवस" : days + " दिवस",
      }[lang];
    }
    const menu = $("#hamburger"),
      isOpen = menu.getAttribute("aria-expanded") === "true";
    if (w) {
      menu.dataset.labelOpen = w.menu.open;
      menu.dataset.labelClose = w.menu.close;
    } else {
      delete menu.dataset.labelOpen;
      delete menu.dataset.labelClose;
    }
    menu.setAttribute(
      "aria-label",
      w ? (isOpen ? w.menu.close : w.menu.open) : isOpen ? "Close menu" : "Open menu",
    );
    const title = document.querySelector("title");
    const en = original(title, title.textContent);
    title.textContent = (w && w.text[tidy(en)]) || en;
    $("#langNote").hidden = !w;
    $("#langNote").textContent = w ? w.note : "";
    document.documentElement.lang = lang;
    window.NTLang = w ? { lang, weather: w.weather } : null;
    shown = lang;
    document.dispatchEvent(new CustomEvent("nt-lang"));
  }
  let loading = null;
  function translatePage() {
    if (lang === "en" || words[lang]) return swapPage();
    loading =
      loading ||
      fetch("/godavari/home-lang.json")
        .then((r) => {
          if (!r.ok) throw new Error(r.status);
          return r.json();
        })
        .then((j) => {
          words = j;
        });
    loading
      .then(() => {
        render(); // the links in the hero and the explorer
        swapPage();
      })
      .catch(() => {
        loading = null; // offline: the hero has switched, the rest stays in English; pressing the button again retries
      });
  }

  render();
  translatePage();
})();
