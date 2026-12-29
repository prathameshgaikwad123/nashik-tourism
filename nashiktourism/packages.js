// Presentation only. Keep one native form, its field values and its consent control.
(function () {
  'use strict';
  const panel = document.getElementById('trip-enquiry');
  const fields = document.getElementById('trip-fields');
  const picker = document.getElementById('pkg-lang');
  const quote = document.getElementById('quote_for');
  if (!panel || !fields || !picker || !quote) return;

  const labels = {
    'Nashik Kumbh 2027': ['नाशिक कुंभ 2027','नाशिक कुंभमेळा 2027'],
    'Which trip option fits your plans?': ['आपके लिए कौन सा विकल्प सही है?', 'तुमच्या प्रवासासाठी कोणता पर्याय योग्य आहे?'],
    'Compare what to ask for. Prices and availability need confirmation from the operator.': ['देखें कि किस विकल्प में क्या पूछें। दर और उपलब्धता की पुष्टि सेवा देने वाले से करें।','प्रत्येक पर्यायात काय विचारावे ते पाहा. दर आणि उपलब्धता सेवा पुरवठादाराकडून तपासा.'],
    'Stay only': ['सिर्फ़ ठहरना', 'फक्त मुक्काम'],
    'You have your tickets.': ['यात्रा के टिकट ले चुके हैं।','प्रवासाची तिकिटे घेतली आहेत.'],
    'Ask for the total room cost, taxes, extra beds and early check-in.': ['कमरे का कुल खर्च, कर, अतिरिक्त बिस्तर और जल्दी कमरा लेने का शुल्क पूछें।','खोलीचा एकूण खर्च, कर, जादा गादी आणि लवकर खोली घेण्याचे शुल्क विचारा.'],
    'Check the minimum stay.': ['कम से कम कितनी रातें रुकना होगा?', 'किमान किती रात्री राहावे लागेल?'],
    'Return cab': ['आने-जाने की कैब','जाण्या-येण्यासाठी कॅब'],
    'You have a room.': ['ठहरने की जगह तय है।','मुक्काम ठरला आहे.'],
    'Ask for both journeys, tolls, parking and driver allowance.': ['दोनों तरफ़ का किराया, टोल, पार्किंग और ड्राइवर का भत्ता पूछें।','दोन्ही बाजूंचे भाडे, टोल, पार्किंग आणि चालकाचा भत्ता विचारा.'],
    'Check the extra day charge.': ['एक दिन और रुकने का खर्च पूछें।','एक दिवस जास्त थांबल्यास किती खर्च येईल ते विचारा.'],
    'Stay + transport': ['ठहरना और यात्रा','मुक्काम आणि प्रवास'],
    'You want one itinerary.': ['पूरी यात्रा की एक साथ योजना चाहिए।','संपूर्ण सहलीचे एकत्र नियोजन हवे आहे.'],
    'Ask for a room and travel breakdown, meals and local transfers.': ['कमरे और यात्रा का खर्च अलग-अलग पूछें। भोजन और स्थानीय सफ़र शामिल हैं या नहीं, जाँचें।','खोली व प्रवासाचा वेगळा खर्च विचारा. जेवण व स्थानिक प्रवास समाविष्ट आहेत का ते तपासा.'],
    'Check pickup points and cancellation terms.': ['गाड़ी कहाँ मिलेगी और रद्द करने की शर्तें क्या हैं?', 'गाडी कुठे मिळेल आणि रद्द करण्याच्या अटी काय आहेत?'],
    'Choose this option': ['यह विकल्प चुनें','हा पर्याय निवडा'],
    'Compare totals for the same dates and group size. Ask how far you may need to walk from the last permitted drop.': ['समान तारीख़ों और यात्री संख्या के लिए कुल खर्च की तुलना करें। गाड़ी जहाँ तक जा सकेगी, वहाँ से कितना पैदल चलना होगा, पूछें।','त्याच तारखा व तितकेच प्रवासी धरून एकूण खर्चाची तुलना करा. गाडी जिथपर्यंत जाऊ शकते तिथून किती चालावे लागेल ते विचारा.'],
    'See all options and enquire': ['सभी विकल्प देखें और पूछताछ करें','सर्व पर्याय पाहा आणि चौकशी करा'],
    'Estimate costs (English)': ['खर्च का अनुमान (अंग्रेज़ी)','खर्चाचा अंदाज (इंग्रजी)'],
    'Send a trip enquiry': ['यात्रा की पूछताछ करें','प्रवासाची चौकशी करा'],
    'Before you send': ['भेजने से पहले','पाठवण्यापूर्वी'],
    'passes and registration': ['पास और पंजीकरण','पास आणि नोंदणी'],
    '. Anyone who asks you to pay for a Kumbh “pass” is not acting for the Authority.': ['। कुंभ के “पास” के लिए पैसे माँगने वाला व्यक्ति प्राधिकरण की ओर से काम नहीं कर रहा है।','. कुंभमेळ्याच्या “पास” साठी पैसे मागणारी व्यक्ती प्राधिकरणाच्या वतीने काम करत नाही.'],
    'What would you like a quote for?': ['किस सेवा का खर्च जानना चाहते हैं?', 'कशाचा खर्च जाणून घ्यायचा आहे?'],
    '(optional)': ['(वैकल्पिक)','(ऐच्छिक)'],
    'Choose one': ['चुनें','निवडा'],
    'General planning only': ['सिर्फ़ यात्रा की जानकारी','फक्त प्रवासाचे नियोजन'],
    'One-way cab to Nashik': ['नाशिक तक एक तरफ़ की कैब','नाशिकसाठी एकेरी कॅब'],
    'Return cab trip': ['आने-जाने की कैब','जाण्या-येण्यासाठी कॅब'],
    'Accommodation only': ['सिर्फ़ ठहरना','फक्त मुक्काम'],
    'Transport and stay package': ['यात्रा और ठहरना','प्रवास आणि मुक्काम'],
    'Local transfers in Nashik': ['नाशिक में स्थानीय सफ़र','नाशिकमधील स्थानिक प्रवास'],
    'We check requests manually. Quotes depend on partner coverage and availability.': ['हम हर अनुरोध खुद जाँचते हैं। दर मिलने की संभावना उस मार्ग पर सेवा और उपलब्धता पर निर्भर है।','आम्ही प्रत्येक विनंती स्वतः तपासतो. संबंधित मार्गावर सेवा उपलब्ध असल्यास दर मिळू शकतील.'],
    'Your name': ['आपका नाम','तुमचे नाव'],
    'Phone (WhatsApp)': ['फ़ोन (व्हाट्सऐप)','फोन (व्हॉट्सॲप)'],
    'Email': ['ईमेल','ईमेल'],
    'Travelling from (city and state)': ['कहाँ से आ रहे हैं (शहर और राज्य)','कुठून येणार आहात (शहर आणि राज्य)'],
    'Group size': ['कुल यात्री','एकूण प्रवासी'],
    'Approximate dates': ['यात्रा की अनुमानित तारीख़','प्रवासाची अंदाजे तारीख'],
    'A month, not a snan date (write it below)': ['स्नान की तारीख़ के बजाय महीना नीचे लिखें','स्नानाच्या तारखेऐवजी महिना खाली लिहा'],
    'Not decided yet': ['अभी तय नहीं है','अजून ठरले नाही'],
    'Month, if you chose “a month”': ['अगर महीना चुना है तो यहाँ लिखें','महिना निवडला असल्यास इथे लिहा'],
    'Budget for the whole trip, per person, not counting travel to Nashik': ['प्रति व्यक्ति कुल बजट (नाशिक आने का खर्च छोड़कर)','दरडोई एकूण बजेट (नाशिकला येण्याचा खर्च वगळून)'],
    'Under ₹10,000': ['₹10,000 से कम','₹10,000 पेक्षा कमी'],
    '₹10,000 to ₹25,000': ['₹10,000 से ₹25,000','₹10,000 ते ₹25,000'],
    '₹25,000 to ₹50,000': ['₹25,000 से ₹50,000','₹25,000 ते ₹50,000'],
    'Above ₹50,000': ['₹50,000 से अधिक','₹50,000 पेक्षा जास्त'],
    'Accommodation type': ['ठहरने की पसंद','मुक्कामाचा प्रकार'],
    'Dharamshala or ashram': ['धर्मशाला या आश्रम','धर्मशाळा किंवा आश्रम'],
    'Budget hotel': ['किफ़ायती होटल','किफायतशीर हॉटेल'],
    'Mid-range hotel': ['मध्यम श्रेणी का होटल','मध्यम श्रेणीचे हॉटेल'],
    'Premium hotel': ['प्रीमियम होटल','प्रीमियम हॉटेल'],
    'Undecided': ['तय नहीं है','ठरले नाही'],
    'No accommodation needed': ['ठहरने की ज़रूरत नहीं','मुक्कामाची गरज नाही'],
    'Ask about saved stays (optional)': ['सहेजे गए ठिकानों के बारे में पूछें (वैकल्पिक)','जतन केलेल्या ठिकाणांची चौकशी करा (ऐच्छिक)'],
    'Tick the places you want to include in your enquiry. Availability and prices need confirmation.': ['अपनी पसंद की जगहें चुनें। दर और उपलब्धता की पुष्टि करनी होगी।','हवी ती ठिकाणे निवडा. दर आणि उपलब्धता तपासावी लागेल.'],
    'Edit saved stays': ['सहेजी जगहें बदलें','जतन केलेली ठिकाणे बदला'],
    'Language you prefer to be contacted in': ['किस भाषा में बात करना चाहेंगे?', 'कोणत्या भाषेत संपर्क साधावा?'],
    Hindi: ['हिन्दी','हिंदी'], Marathi: ['मराठी','मराठी'], Gujarati: ['गुजराती','गुजराती'], English: ['अंग्रेज़ी','इंग्रजी'],
    'Send my enquiry': ['पूछताछ भेजें','चौकशी पाठवा'],
    'NashikTourism.com does not take bookings or payments and does not sell anything on this page. See the': ['NashikTourism.com इस पेज पर कोई बुकिंग, भुगतान या बिक्री नहीं करता। पढ़ें','NashikTourism.com या पानावर बुकिंग, पैसे किंवा विक्रीचे व्यवहार करत नाही. वाचा'],
    'privacy notice': ['गोपनीयता सूचना','गोपनीयता सूचना'],
    'Thank you. We have your enquiry.': ['धन्यवाद। आपकी पूछताछ मिल गई है।','धन्यवाद. तुमची चौकशी मिळाली आहे.'],
    'A person at NashikTourism.com reads each one. With your permission, we may share your enquiry with up to three verified travel partners who can contact you by phone.': ['हर पूछताछ हमारी टीम पढ़ती है। आपकी अनुमति से हम इसे अधिकतम तीन सत्यापित यात्रा साझेदारों को भेज सकते हैं, जो आपको फ़ोन कर सकते हैं।','आमची टीम प्रत्येक चौकशी वाचते. तुमच्या संमतीने आम्ही ती जास्तीत जास्त तीन पडताळलेल्या प्रवास सेवा पुरवठादारांना पाठवू शकतो. ते तुम्हाला फोन करू शकतात.']
  };
  const consent = [
    'मैं सहमत हूँ कि NashikTourism.com ये विवरण अधिकतम तीन सत्यापित यात्रा साझेदारों से साझा कर सकता है, जो मेरी यात्रा के बारे में मुझसे संपर्क करेंगे। मैं संपर्क पेज से कभी भी अपने विवरण हटाने का अनुरोध कर सकता हूँ।',
    'माझी संमती आहे की NashikTourism.com हे तपशील जास्तीत जास्त तीन पडताळलेल्या प्रवास सेवा पुरवठादारांना देऊ शकते. ते माझ्या प्रवासाबाबत माझ्याशी संपर्क साधतील. मी संपर्क पानावरून कधीही माझे तपशील हटवण्याची विनंती करू शकतो.'
  ];
  // Preserve dates and any future, unrecognised source status verbatim.
  function translate(text, i) {
    if (i < 0) return text;
    const key = text.trim();
    if (Object.prototype.hasOwnProperty.call(labels, key)) return text.replace(key, labels[key][i]);
    if (key.startsWith('I agree that NashikTourism.com')) return consent[i];
    if (key.startsWith('A general-visitor Kumbh pass:')) {
      return text.replace('A general-visitor Kumbh pass:', ['आम यात्री का कुंभ पास:', 'सामान्य भाविकांसाठी कुंभमेळा पास:'][i])
        .replace('Check before you go.', ['जाने से पहले जाँचें।','निघण्यापूर्वी तपासा.'][i])
        .replace('This form is not a booking and not a pass. See', ['यह फ़ॉर्म बुकिंग या पास नहीं है। देखें','हा अर्ज म्हणजे बुकिंग किंवा पास नाही. पाहा'][i]);
    }
    if (key.includes('Amrut Snan')) {
      return text.replace('1st Amrut Snan',['पहला अमृत स्नान','पहिले अमृत स्नान'][i])
        .replace('2nd Amrut Snan',['दूसरा अमृत स्नान','दुसरे अमृत स्नान'][i])
        .replace('3rd Amrut Snan',['तीसरा अमृत स्नान','तिसरे अमृत स्नान'][i])
        .replace('Nashik','नाशिक').replace('Trimbakeshwar','त्र्यंबकेश्वर')
        .replace(' Aug ',[' अगस्त ',' ऑगस्ट '][i]).replace(' Sep ',[' सितंबर ',' सप्टेंबर '][i])
        .replace('(Verified)', ['(सत्यापित)','(पडताळलेले)'][i]).replace('(Reported)', ['(रिपोर्ट के अनुसार)','(वृत्तानुसार)'][i]);
    }
    return text;
  }
  const nodes = [];
  for (const root of [panel, fields]) {
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    while (walker.nextNode()) {
      const node = walker.currentNode;
      if (node.data.trim() && !picker.contains(node)) nodes.push([node, node.data]);
    }
  }
  function language(lang) {
    const i = ['hi','mr'].indexOf(lang);
    panel.lang = fields.lang = i < 0 ? 'en' : lang;
    picker.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b.lang === panel.lang));
    for (const [node, text] of nodes) node.data = translate(text, i);
    fields.querySelector('.submit-btn').textContent = translate('Send my enquiry', i);
    panel.querySelectorAll('[data-quote]').forEach(a => {
      a.setAttribute('aria-label', a.textContent + ' · ' + a.parentElement.querySelector('h3').textContent);
    });
  }
  picker.hidden = false;
  picker.querySelectorAll('button').forEach(b => b.addEventListener('click', () => language(b.lang)));
  language(new URLSearchParams(location.search).get('lang'));
  const cards = panel.querySelectorAll('[data-quote]');
  function reflect() {
    cards.forEach(a => a.setAttribute('aria-current', String(a.dataset.quote === quote.value)));
  }
  cards.forEach(a => a.addEventListener('click', e => {
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey || e.defaultPrevented) return;
    quote.value = a.dataset.quote;
    reflect();
  }));
  quote.addEventListener('change', reflect);
  window.addEventListener('pageshow', reflect);
  // The shared submit handler owns network, consent, tracking and error recovery.
  const error = document.getElementById('enqError');
  new MutationObserver(() => {
    const i = ['hi','mr'].indexOf(fields.lang);
    if (i >= 0 && !error.hidden && /^[A-Z]/.test(error.textContent)) {
      error.textContent = ['पूछताछ नहीं भेजी जा सकी। कनेक्शन जाँचकर फिर कोशिश करें या संपर्क पेज का उपयोग करें।','चौकशी पाठवता आली नाही. इंटरनेट तपासून पुन्हा प्रयत्न करा किंवा संपर्क पान वापरा.'][i];
    }
  }).observe(error, {childList:true});
})();
