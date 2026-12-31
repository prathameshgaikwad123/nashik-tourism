const { chromium } = require('playwright');
const fs=require('fs'),path=require('path');
const CACHE=path.join(__dirname,'fontcache');  // optional; see README
let FONT_MAP={}, FONT_CSS='';
try { for(const l of fs.readFileSync(path.join(CACHE,'map.txt'),'utf8').trim().split('\n')){const[u,f]=l.split(' ');if(u&&f)FONT_MAP[u]=path.join(CACHE,f);}
      FONT_CSS=fs.readFileSync(path.join(CACHE,'fonts.css'),'utf8'); } catch(e) { /* no cache: fonts fall back */ }
const STUB=Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==','base64');
const B='http://127.0.0.1:8099';
let pass=0, fail=0;
function ok(name,cond,extra){ if(cond){pass++;console.log('  PASS  '+name);} else {fail++;console.log('  FAIL  '+name+(extra?'  ['+extra+']':''));} }
const good=r=>r.fulfill({status:200,contentType:'application/json',body:JSON.stringify({current:{temperature_2m:27.4,apparent_temperature:29.1,relative_humidity_2m:61,precipitation:0,weather_code:2,wind_speed_10m:9},daily:{time:['2026-10-04','2026-10-05','2026-10-06','2026-10-07'],weather_code:[2,3,61,1],temperature_2m_max:[31,30,28,32],temperature_2m_min:[21,20,20,21],precipitation_probability_max:[10,30,70,5]}})});
async function ctx(b,w=1280,h=900,mobile=false,opts={}){
  const c=await b.newContext({viewport:{width:w,height:h},hasTouch:mobile,isMobile:mobile,javaScriptEnabled:opts.javaScriptEnabled!==false,reducedMotion:opts.reducedMotion||null});
  ctx.weather=opts.weather||null;
  await c.route('**/*',async r=>{const u=r.request().url();
    if(u.startsWith('https://fonts.googleapis.com/'))return r.fulfill({status:200,contentType:'text/css',body:FONT_CSS});
    if(/api\.open-meteo\.com/.test(u)&&ctx.weather)return ctx.weather(r);
    if(FONT_MAP[u])return r.fulfill({status:200,contentType:'font/woff2',body:fs.readFileSync(FONT_MAP[u])});
    if(u.startsWith('https://fonts.gstatic.com/'))return r.fulfill({status:200,contentType:'font/woff2',body:Buffer.alloc(0)});
    if(/cloudinary|unsplash|googletagmanager|google-analytics/.test(u))return r.request().resourceType()==='image'?r.fulfill({status:200,contentType:'image/png',body:STUB}):r.fulfill({status:200,body:''});
    return r.continue();});
  return c;
}
(async()=>{
 const b=await chromium.launch();
 const errs=[];
 for(const width of [360,1280]){
   const c=await ctx(b,width,850,width<768), p=await c.newPage();
   await p.goto(B+'/transport/shirdi-to-trimbakeshwar/');
   const panel=p.locator('#shirdi-return'), fields=panel.locator('input');
   const result=panel.locator('[role=status]'), stay=panel.locator('#shirdi-stay');
   for(const [i,value] of ['18:00','180','30'].entries()) await fields.nth(i).fill(value);
   ok('return only '+width,(await result.innerText()).includes('2:30 pm'));
   await fields.nth(3).fill('11:15');
   ok('same-day visit '+width,(await result.innerText()).includes('3 h 15 min'));
   await fields.nth(3).fill('14:30');
   ok('no visit time '+width,await stay.isVisible());
   await fields.nth(1).fill('-1');
   ok('invalid drive clears suggestion '+width,!(await stay.isVisible()));
   await fields.nth(1).fill('180');
   await fields.nth(0).fill('01:00');
   ok('overnight '+width,(await result.innerText()).includes('before the arrival day'));
   ok('planner fits '+width,await panel.evaluate(el=>el.scrollWidth<=el.clientWidth));
   await p.goto(B+'/kumbh-mela-2027/');
   ok('official calendar outside disclosure '+width,await p.locator('#dates a[href$="/snan-calendar"]').first().isVisible());
   await c.close();
 }
 const stayPath='/blog/where-to-stay-nashik-kumbh-mela/#stay-finder';
 for(const width of [320,390,1280]){
   const c=await ctx(b,width,850,width<768), p=await c.newPage();
   p.on('pageerror',e=>errs.push('stay finder: '+e.message));
   await p.goto(B+stayPath,{waitUntil:'load'});
   const rows=p.locator('.sf-row:visible');
   ok('finder shows four stays '+width,await rows.count()===4);
   await p.selectOption('#sf-area',{label:'Trimbakeshwar'});
   await p.selectOption('#sf-kind',{label:'Hotel'});
   await p.fill('#sf-search','Dhruv');
   ok('combined stay filters '+width,await rows.count()===1);
   await rows.locator('input').evaluate(e=>e.click());
   await p.locator('#sf-reset').evaluate(e=>e.click());
   await p.locator('#sf-saved').evaluate(e=>e.click());
   ok('saved stay survives filter reset '+width,await rows.count()===1 && (await rows.first().innerText()).includes('Dhruv'));
   await p.locator('#sf-saved').evaluate(e=>e.click());
   await p.locator('#sf-more').evaluate(e=>e.click());
   ok('show more stays '+width,await rows.count()===10);
   await p.fill('#sf-search','zzzzzzz');
   ok('no matching stays '+width,await rows.count()===0 && await p.isHidden('#sf-more'));
   await p.fill('#sf-search','');
   await p.locator('#sf-controls input[value=Lift]').evaluate(e=>e.click());
   ok('lift filter '+width,await rows.count()>0 && await rows.evaluateAll(rs=>rs.every(r=>r.dataset.tags.includes('Lift'))));
   await p.locator('#sf-reset').evaluate(e=>e.click());
   await p.selectOption('#sf-area',{label:'Gangapur Road'});
   await p.selectOption('#sf-kind',{label:'Resort'});
   await p.selectOption('#sf-source',{label:'Property/operator website'});
   ok('area, resort and provider filters '+width,await rows.count()>=2 && await rows.evaluateAll(rs=>rs.every(r=>r.dataset.area==='Gangapur Road' && r.dataset.kind==='Resort' && r.dataset.source==='provider')));
   await p.locator('#sf-reset').evaluate(e=>e.click());
   await p.selectOption('#sf-source',{label:'YatraDham property listing'});
   ok('individual property evidence filter '+width,await rows.count()===4 && await rows.evaluateAll(rs=>rs.every(r=>r.dataset.source==='listing')));
   await p.locator('#sf-more').evaluate(e=>e.click());
   ok('more individual sources reachable '+width,await rows.count()>=6);
   await p.locator('#sf-reset').evaluate(e=>e.click());
   ok('source reset and no viewport overflow '+width,await p.locator('#sf-source').inputValue()==='' && await rows.count()===4 && await p.evaluate(()=>document.documentElement.scrollWidth<=document.documentElement.clientWidth+1));
   await p.reload();
   await p.locator('#sf-saved').evaluate(e=>e.click());
   ok('shortlist survives reload '+width,await rows.count()===1 && (await rows.first().innerText()).includes('Dhruv'));
   await p.locator('#sf-ask').evaluate(e=>e.click());
   await p.waitForURL('**/plan-my-trip/#trip-enquiry');
   const choices=p.locator('#sf-review input[type=checkbox]:visible');
   const included=()=>p.locator('#enquiryForm').evaluate(f=>new FormData(f).get('preferred_stays'));
   ok('saved property requires explicit selection '+width,await choices.count()===1 && await included()===null);
   await choices.first().evaluate(e=>e.click());
   ok('only selected stay included '+width,await included()==='Hotel Dhruv Palace');
   await choices.first().evaluate(e=>e.click());
   ok('untick removes property from submission '+width,await included()===null);
   await p.goto(B+stayPath);
   await p.locator('#sf-saved').evaluate(e=>e.click());
   await rows.first().locator('input').evaluate(e=>e.click());
   await p.goto(B+'/kumbh-mela-2027/plan-my-trip/');
   ok('unsaving clears choices '+width,await p.locator('#sf-review').isHidden() && await included()===null);
   await c.close();
 }
 {
   // reducedMotion: stayPath ends in #stay-finder, and the smooth scroll to it was still running when the summary was measured, so the click landed where it had been.
   const c=await ctx(b,1280,900,false,{javaScriptEnabled:false,reducedMotion:'reduce'}),p=await c.newPage();
   await p.goto(B+stayPath,{waitUntil:'load'});
   const list=p.locator('#sf-list'), summary=list.locator('summary');
   ok('without scripts finder controls stay hidden and native list starts closed',await p.locator('#sf-controls').isHidden() && await list.getAttribute('open')===null);
   // Real keyboard and pointer activation of the native disclosure. With JS
   // disabled, Playwright's locator.click() animation-frame stability check
   // times out even on this visible, stationary summary. Do not force a click
   // or mutate the open attribute: verify the target by hit-testing instead.
   await summary.press('Enter');
   const total=await list.locator('.sf-row').count();
   ok('keyboard opens all stays without scripts',await list.getAttribute('open')!==null && total>=20 && await list.locator('.sf-row:visible').count()===total);
   await summary.press('Space');
   ok('keyboard closes native stay list',await list.getAttribute('open')===null);
   await p.evaluate(()=>document.fonts.ready.then(()=>true));   // a late font swap would move the target between measuring and clicking
   const target=await summary.evaluate(el=>{
     el.scrollIntoView({block:'center',behavior:'instant'});
     const r=el.getBoundingClientRect(), x=r.left+r.width/2, y=r.top+r.height/2;
     return {x,y,hit:el.contains(document.elementFromPoint(x,y))};
   });
   ok('native stay summary is visible and receives pointer input',target.hit);
   if(target.hit) await p.mouse.click(target.x,target.y);
   ok('pointer opens all stays without scripts',await list.getAttribute('open')!==null && total>=20 && await list.locator('.sf-row:visible').count()===total);
   await c.close();
 }



 // ── Kumbh parking route finder: the static table stays readable without scripts.
 const parkingPath='/blog/nashik-kumbh-mela-2027-parking-shuttle-bus/#parking-route-finder';
 for(const width of [320,1280]){
   const c=await ctx(b,width,850,width<768), p=await c.newPage();
   p.on('pageerror',e=>errs.push('parking finder: '+e.message));
   await p.goto(B+parkingPath,{waitUntil:'load'});
   const f=p.locator('[data-filter-group="kumbh-parking"]'), rows=f.locator('tbody tr:visible');
   ok('parking finder shows all 12 routes '+width,await rows.count()===12);
   await f.locator('[data-filter="nashik"]').click();
   ok('parking finder Nashik filter '+width,await rows.count()===8);
   await f.locator('[data-filter="trimbakeshwar"]').click();
   ok('parking finder Trimbakeshwar filter '+width,await rows.count()===4);
   await f.locator('[data-filter-search]').fill('Khambale');
   await p.waitForFunction(()=>document.querySelector('[data-filter-group="kumbh-parking"] [data-filter-count]').textContent==='1 of 12');
   ok('parking finder combined route search '+width,await rows.count()===1 && (await rows.first().textContent()).includes('Khambale'));
   await f.locator('[data-filter-search]').fill('not-a-matching-road');
   await p.waitForFunction(()=>!document.querySelector('[data-filter-group="kumbh-parking"] [data-filter-empty]').hidden);
   ok('parking finder empty search '+width,await rows.count()===0);
   await f.locator('[data-filter-search]').fill('');
   await f.locator('[data-filter="all"]').click();
   await p.waitForFunction(()=>document.querySelector('[data-filter-group="kumbh-parking"] [data-filter-count]').textContent==='12');
   ok('parking finder reset and no page overflow '+width,await rows.count()===12 && await p.evaluate(()=>document.documentElement.scrollWidth<=document.documentElement.clientWidth+1));
   await c.close();
 }
 {
   const c=await ctx(b,390,850,true,{javaScriptEnabled:false}),p=await c.newPage();
   await p.goto(B+parkingPath,{waitUntil:'load'});
   ok('parking finder without scripts: all routes readable and controls hidden',await p.locator('.parking-route-table tbody tr:visible').count()===12 && await p.locator('.parking-filter-controls').isHidden());
   await c.close();
 }

 // ── Homepage grid images must load real same-origin assets, not external stubs.
 console.log('\nHOMEPAGE GRID IMAGES  /');
 for (const w of [1440,390]) {
   const c=await ctx(b,w,900,w<768), p=await c.newPage();
   p.on('pageerror',e=>errs.push('home images: '+e.message));
   await p.goto(B+'/',{waitUntil:'load'});
   for (const slug of ['igatpuri','sula-vineyards']) {
     const selector='a.pick[href="/discover-nashik/'+slug+'/"]';
     const img=p.locator(selector+' img');
     await img.scrollIntoViewIfNeeded();
     await img.evaluate(el=>el.decode());
     ok('homepage '+slug+' '+w+'px loads the supplied local image', await img.evaluate((el,s)=>el.naturalWidth>0 && new URL(el.currentSrc).origin===location.origin && new URL(el.currentSrc).pathname.startsWith('/img/hero/'+s+'-grid-'),slug));
     ok('homepage '+slug+' '+w+'px illustration is disclosed', /Illustrative images/.test(await p.locator('.river-end small').textContent()));
   }
   await c.close();
 }


 // A page without the homepage language picker must not move the desktop links.
 for (const w of [1200,1329,1330,1440]) {
   const c = await ctx(b,w,900), p = await c.newPage();
   const positions = () => p.evaluate(async () => {
     await document.fonts.ready;
     return Array.from(document.querySelectorAll('#mainNav .nav-logo, #mainNav .nav-menu > li > a, #mainNav .nav-cta, #mainNav .nav-search'),
       el => el.getBoundingClientRect().left);
   });
   await p.goto(B+'/',{waitUntil:'load'});
   const home = await positions();
   await p.goto(B+'/discover-nashik/',{waitUntil:'load'});
   const discover = await positions();
   ok('desktop '+w+'px: navigation stays aligned from Home to Discover',
     home.length>3 && home.length===discover.length && home.every((x,i)=>Math.abs(x-discover[i])<=1),
     JSON.stringify({home,discover}));
   await c.close();
 }

 // ── Approved compact homepage layout and intact primary navigation.
 console.log('\nHOMEPAGE LAYOUT  /');
 for (const w of [1920,1440,1280,1024,768,430,390,320]) {
   const c=await ctx(b,w,900,w<=600), p=await c.newPage();
   p.on('pageerror',e=>errs.push('home layout '+w+': '+e.message));
   await p.goto(B+'/',{waitUntil:'load'});
   await p.locator('#scene').evaluate(img=>img.decode());
   ok('homepage '+w+'px: Godavari image and four trip tools',await p.locator('#dock a[href]').count()===4 && await p.locator('#scene').isVisible());
   for(const lang of ['hi','mr','en']){
     await p.locator('#languages button[lang="'+lang+'"]').evaluate(el=>el.click());
     ok('homepage '+w+'px: '+lang+' language and navigation fit',await p.evaluate(l=>{
       const rect=s=>document.querySelector(s).getBoundingClientRect();
       const menu=rect('#mainNav .nav-menu'),logo=rect('#mainNav .nav-logo'),tools=rect('#mainNav .nav-tools');
       return document.querySelector('#nt-river').lang===l && rect('#languages').width>0 &&
         tools.right<=innerWidth+1 && logo.right<=tools.left && (!menu.width||(menu.left>=logo.right && menu.right<=tools.left)) &&
         document.documentElement.scrollWidth<=innerWidth+1;
     },lang));
   }
   if(w===390 || w===1440){
     await p.evaluate(()=>{
       document.querySelectorAll('#categories button')[1].click();
       document.querySelector('#picks .save').click();
       document.querySelector('#itineraries').click();
       document.querySelector('#durations button:last-child').click();
     });
     ok('homepage '+w+'px: saved guide and 3-day planner',await p.locator('#plan[open] .day').count()===3 && await p.locator('#saved .entry').count()===1 && await p.locator('#quote[href$="#trip-enquiry"]').count()===1);
     await p.keyboard.press('Escape');
     if(w===1440){
       ok('homepage 1440px: the header link opens the planner here',await p.locator('#mainNav .nav-cta').evaluate(a=>{a.click();return location.pathname==='/' && document.querySelector('#plan').open;}));
       await p.keyboard.press('Escape');
     }
   }
   const box=async sel=>p.locator(sel).boundingBox();
   const order=['#hero','#explore','.home-hero','.home-now','.home-guides','.home-ask','.home-partnership'];
   const boxes=[]; for(const sel of order){ ok('homepage '+w+'px: exactly one '+sel,await p.locator(sel).count()===1); boxes.push(await box(sel)); }
   ok('homepage '+w+'px: sections follow one another in one flow, none overlapping',boxes.every((r,i)=>!i||r.y>=boxes[i-1].y+boxes[i-1].height-2));
   const edge=await p.evaluate(()=>['#story','#dock','#explore','.home-now','.home-ask','.home-guides'].map(s=>Math.round(document.querySelector(s).getBoundingClientRect().left)));
   ok('homepage '+w+'px: hero, trip tools and sections share one left edge',Math.max(...edge.slice(1))-Math.min(...edge.slice(1))<=2 && Math.abs(edge[0]-edge[1])<=(w>=1550?24:2),edge.join(','));
   await p.locator('#categories button').first().evaluate(e=>e.click());
   const places=await p.locator('#explore a[href^="/discover-nashik/"]').evaluateAll(els=>els.map(a=>a.pathname));
   ok('homepage '+w+'px: five unique destinations and directory in one explorer',places.length===6 && new Set(places).size===6 && await p.locator('.home-places,.dur-sec').count()===0);
   ok('homepage '+w+'px: no overflow and search remains functional',await p.evaluate(()=>document.documentElement.scrollWidth<=document.documentElement.clientWidth+1 && document.querySelector('.hh-form').getAttribute('action')==='/search/' && document.querySelector('#hh-q').name==='q'));
   ok('homepage '+w+'px: dynamic modules and editorial sections present',await p.locator('[data-countdown-module]').count()===1 && await p.locator('[data-weather]').count()===1 && await p.locator('#nt-phases').count()===1 && await p.locator('#up-h,#intent-h,#guides-h,#trust-h,#partnership-h').count()===5);
   const fit=await p.locator('#place-links a, #picks .pick').evaluateAll(els=>els.every(el=>el.scrollWidth<=el.clientWidth+1));
   ok('homepage '+w+'px: destination names fit the explorer',fit);
   const summary=p.locator('.planning-links summary').first();
   await summary.evaluate(el=>el.click());
   ok('homepage '+w+'px: transport available from trip planning',await p.locator('.planning-links a[href="/transport/"]').isVisible());
   await summary.evaluate(el=>el.click());
   ok('homepage '+w+'px: one advertising panel, with both links',await p.locator('.home-partnership a[href="/advertise/"]').count()===1 && await p.locator('.home-partnership a[href="/advertise/#list-your-property"]').count()===1);
   ok('homepage '+w+'px: main actions are marigold on the plum panels and plum on paper',await p.evaluate(()=>{
     const bg=s=>getComputedStyle(document.querySelector(s)).backgroundColor, fg=s=>getComputedStyle(document.querySelector(s)).color;
     return ['.home-hero .btn-primary','.home-partnership .btn-white'].every(s=>bg(s)==='rgb(255, 191, 82)'&&fg(s)==='rgb(52, 19, 54)') && bg('.hh-search button')==='rgb(77, 30, 87)' && fg('.hh-search button')==='rgb(255, 255, 255)'; }));
   ok('homepage '+w+'px: '+(w<=740?'phone':'full')+' hero picture is the one downloaded',await p.locator('#scene').evaluate((e,phone)=>e.currentSrc.includes('ghats-phone')===phone,w<=740));
   await c.close();
 }

 // ── The homepage language buttons translate the whole page, and English comes back unchanged.
 console.log('\nHOMEPAGE LANGUAGES  /');
 {
   const c=await ctx(b), p=await c.newPage();
   await p.goto(B+'/');
   for (const width of [390,1023,1024,1440,390]) {
     await p.setViewportSize({width,height:850});
     const wide=width>=1024;
     await p.locator('footer .footer-top').waitFor({state:wide?'hidden':'visible'});
     if (width<=640) {
       const toggle=p.locator('footer .footer-col:has([data-privacy-choices]) button.footer-toggle');
       await toggle.waitFor();
       ok('footer '+width+'px: privacy starts inside the closed mobile group',
         await toggle.getAttribute('aria-expanded')==='false' && await p.locator('footer [data-privacy-choices]').isHidden());
       await toggle.evaluate(b=>b.click());
     }
     ok('footer '+width+'px: one visible layout and one privacy control',
       await p.locator('footer .pc-wrap').count()===Number(wide) &&
       await p.locator('footer [data-privacy-choices]:visible').count()===1);
     if (wide) {
       ok('footer '+width+'px: social icons align with Travel guides', await p.evaluate(()=>{
         const mid=el=>{const r=el.getBoundingClientRect();return r.top+r.height/2;};
         const guide=document.querySelector('.pc-links a[href="/blog/"]');
         const icons=[...document.querySelectorAll('.pc-social a')];
         return guide && icons.length===2 && icons.every((a,i)=>{
           const svg=a.querySelector('svg');
           return svg && a.hostname.endsWith(i?'facebook.com':'instagram.com') &&
             a.getAttribute('aria-label') && !a.textContent.trim() && a.offsetWidth>=44 &&
             a.offsetHeight>=44 && Math.abs(mid(svg)-mid(guide))<1;
         });
       }));
       ok('footer '+width+'px: four groups, search and trip comparison',
         await p.locator('.pc-pages h3:visible').count()===4 &&
         await p.locator('.pc-find form[action="/search/"] input[name=q]').isVisible() &&
         await p.locator('.pc-links a[href$="#trip-enquiry"]').isVisible());
     }
   }
   await c.close();
 }
 // A real forecast can fail before reload and succeed afterwards, changing both
 // the weather text and the IMD link. Exercise each state across the full round trip.
 for(const weather of [good, r=>r.abort()]) for(const w of [1440,1200,390,320]) for(const l of ['hi','mr']){
   const c=await ctx(b,w,900,w<700,{weather}), p=await c.newPage();
   p.on('pageerror',e=>errs.push('home '+l+' '+w+': '+e.message));
   await p.goto(B+'/',{waitUntil:'load'});
   await p.waitForSelector('[data-weather-ready]',{state:'attached'});
   const text=()=>p.evaluate(()=>[document.title,document.querySelector('header').textContent,document.querySelector('main').textContent,document.querySelector('footer').textContent].join(' ').replace(/\s+/g,' '));
   const hrefs=()=>p.evaluate(()=>[...document.querySelectorAll('a')].filter(a=>!a.closest('#plan')).map(a=>a.getAttribute('href')).join(' '));
   const en=await text(), links=await hrefs();
   ok('homepage '+w+'px: language test starts with expected weather state',
     weather===good ? en.includes('27°C') : en.includes('Weather is not available'));
   await p.locator('#languages button[lang="'+l+'"]').evaluate(e=>e.click());
   await p.waitForFunction(x=>document.documentElement.lang===x,l);
   const left=await p.evaluate(()=>{ const o=[], t=document.createTreeWalker(document.body,4);
     while(t.nextNode()){ const n=t.currentNode, e=n.parentElement; if(/[A-Za-z]{4}/.test(n.nodeValue) && !/[\u0900-\u097F]/.test(n.nodeValue) && !e.closest('script,style,svg,#nt-controls,#nt-consent,[data-fallback]')) o.push(n.nodeValue.trim()); } return o; });
   ok('homepage '+l+' '+w+'px: header, sections and footer are translated',left.length===0 && /[\u0900-\u097F]/.test(await p.title()),left.slice(0,5).join(' | '));
   ok('homepage '+l+' '+w+'px: Kumbh links go to the '+l+' pages',await p.locator('.home-hero .btn-primary').getAttribute('href').then(h=>h.startsWith('/'+l+'/')) && await p.locator('#primary').getAttribute('href').then(h=>h.startsWith('/'+l+'/')));
   ok('homepage '+l+' '+w+'px: fits, header included',await p.evaluate(()=>{ const r=s=>document.querySelector(s).getBoundingClientRect(), m=r('.nav-menu'), t=r('.nav-tools'), g=r('.nav-logo');
     return document.documentElement.scrollWidth<=innerWidth+1 && t.right<=innerWidth+1 && (!m.width||(m.left>=g.right && m.right<=t.left)); }));
   ok('homepage '+l+' '+w+'px: the choice survives a reload',await (async()=>{ await p.reload({waitUntil:'load'}); await p.waitForFunction(x=>document.documentElement.lang===x,l,{timeout:8000}); return true; })());
   await p.waitForSelector('[data-weather-ready]',{state:'attached'});
   await p.locator('#languages button[lang="en"]').evaluate(e=>e.click());
   ok('homepage '+l+' '+w+'px: English comes back word for word, links included',await text()===en && await hrefs()===links);
   await c.close();
 }
 { const c=await ctx(b), p=await c.newPage();
   p.on('pageerror',e=>errs.push('home offline language: '+e.message));
   await c.route('**/home-lang.json',r=>r.abort());
   await p.goto(B+'/',{waitUntil:'load'});
   await p.locator('#languages button[lang="hi"]').click(); await p.waitForTimeout(300);
   ok('homepage: if the translations cannot load, the page stays usable in English',await p.locator('#intent-h').textContent()==='Plan your trip' && await p.evaluate(()=>document.documentElement.lang)==='en');
   await c.close(); }

 // ── Destination explorer
 console.log('\nDESTINATION EXPLORER  /discover-nashik/');
 { const c=await ctx(b); const p=await c.newPage();
   p.on('pageerror',e=>errs.push('discover: '+e.message));
   await p.goto(B+'/discover-nashik/',{waitUntil:'load'}); await p.waitForTimeout(600);
   ok('each numbered place links to a guide', await p.evaluate(()=>{
     const items=[...document.querySelectorAll('.places-list > li')];
     return items.length>0 && items.every(item=>{
       const link=item.querySelector('h3 a');
       return link && link.origin===location.origin && link.pathname!==location.pathname;
     });
   }));
   ok('Discover shortcuts point to existing sections', await p.evaluate(()=>{
     const links=[...document.querySelectorAll('.guide-jumps a')];
     return links.length===3 && links.every(a=>a.hash && document.getElementById(a.hash.slice(1)));
   }));
   const visible=async()=>p.$$eval('[data-filter-items] [data-tags]',els=>els.filter(e=>!e.hidden).length);
   ok('all 6 shown initially', await visible()===6, 'got '+await visible());
   await p.evaluate(()=>window.scrollTo(0,document.body.scrollHeight)); await p.waitForTimeout(900);
   await p.evaluate(()=>window.scrollTo(0,0)); await p.waitForTimeout(400);
   ok('all cards reveal after scrolling (was the opacity:0 blocker)', await p.$$eval('.dest-card',els=>els.every(e=>+getComputedStyle(e).opacity>0.9)),
      'opacities: '+(await p.$$eval('.dest-card',els=>els.map(e=>getComputedStyle(e).opacity).join(','))));
   await p.click('#cat-spiritual'); await p.waitForTimeout(200);
   ok('spiritual filters to 2', await visible()===2, 'got '+await visible());
   ok('aria-pressed set', await p.getAttribute('#cat-spiritual','aria-pressed')==='true');
   ok('count text updates', (await p.textContent('[data-filter-count]')).includes('2'));
   ok('status live region announces', (await p.textContent('[data-filter-status]')).includes('2 results'));
   await p.click('#cat-wine'); await p.waitForTimeout(200);
   ok('wine filters to 1', await visible()===1, 'got '+await visible());
   await p.click('[data-filter="all"]'); await p.waitForTimeout(200);
   ok('all restores 6', await visible()===6);
   await c.close(); }

 // ── Deep link from a destination page CTA
 console.log('\nCONTEXTUAL CTA DEEP LINK');
 { const c=await ctx(b); const p=await c.newPage();
   await p.goto(B+'/discover-nashik/#cat-wine',{waitUntil:'load'}); await p.waitForTimeout(700);
   const v=await p.$$eval('[data-filter-items] [data-tags]',els=>els.filter(e=>!e.hidden).length);
   ok('#cat-wine preselects the wine filter', v===1, 'got '+v);
   await c.close(); }

 // ── Trip planner
 console.log('\nTRIP PLANNER  /plan-your-trip/');
 { const c=await ctx(b); const p=await c.newPage();
   p.on('pageerror',e=>errs.push('planner: '+e.message));
   await p.goto(B+'/plan-your-trip/',{waitUntil:'load'}); await p.waitForTimeout(600);
   const shown=async()=>p.$$eval('[data-plan]',els=>els.filter(e=>!e.hidden).map(e=>e.id));
   ok('all 4 itineraries visible before interaction', (await shown()).length===4, (await shown()).join(','));
   await p.click('#day-2'); await p.waitForTimeout(200);
   ok('2 days -> only the two-day plan', JSON.stringify(await shown())==='["plan-2"]', (await shown()).join(','));
   await p.click('#day-1'); await p.waitForTimeout(200);
   ok('1 day -> both one-day variants', (await shown()).length===2, (await shown()).join(','));
   await p.click('[data-interest="wine"]'); await p.waitForTimeout(200);
   ok('1 day + wine -> the vineyard variant', JSON.stringify(await shown())==='["plan-1-wine"]', (await shown()).join(','));
   await p.click('[data-interest="wine"]'); await p.waitForTimeout(200);
   ok('deselecting interest widens again', (await shown()).length===2);
   await p.click('#day-3'); await p.waitForTimeout(200);
   ok('3 days -> the three-day plan', JSON.stringify(await shown())==='["plan-3"]');
   await c.close(); }

 // ── Guide index filter + search
 console.log('\nGUIDE INDEX  /blog/');
 { const c=await ctx(b); const p=await c.newPage();
   p.on('pageerror',e=>errs.push('blog: '+e.message));
   await p.goto(B+'/blog/',{waitUntil:'load'}); await p.waitForTimeout(600);
   for (const width of [360,1280]) {
     await p.setViewportSize({width,height:900});
     ok('guide topics have no duplicate search at '+width,await p.evaluate(()=>
       !!document.querySelector('.guide-bar [data-filter="all"]') &&
       !document.querySelector('.guide-bar a[href="#guide-query"], .guide-bar .guide-jumps')));
     ok('guide filter and site search visible at '+width,
       await p.locator('#guide-query[data-filter-search="guides"]').isVisible() &&
       await p.locator('#searchOpen[href="/search/"]').isVisible());
   }
   // Expected counts come from the source data, never hard-coded: every posts.json entry plus each live sponsored
   // post (build-blog.py lists those only here, in the Kumbh Mela group) is one card.
   const posts=JSON.parse(fs.readFileSync(path.join(__dirname,'..','..','nashiktourism','posts.json'),'utf8'));
   const dataDir=path.join(__dirname,'..','..','data');
   const liveSponsored=fs.readdirSync(dataDir).filter(f=>/^beecodes-post\d+\.json$/.test(f)).filter(f=>{ try { return JSON.parse(fs.readFileSync(path.join(dataDir,f),'utf8')).mode==='live'; } catch(e) { return false; } }).length;   // every sponsored post file, not a fixed list
   const wantAll=posts.length+liveSponsored, wantKumbh=posts.filter(x=>x.category==='Kumbh Mela').length+liveSponsored;
   const vis=async()=>p.$$eval('[data-filter-items] [data-tags]',els=>els.filter(e=>!e.hidden).length);
   const total=await p.$$eval('[data-filter-items] [data-tags]',e=>e.length);
   const cards=await p.$$eval('[data-filter-items] .gcard, [data-filter-items] .feature-band',e=>e.length);   // the featured guide is a band, not a grid card
   ok('all '+wantAll+' guides (posts.json + live sponsored) participate in filtering', total===wantAll && cards===total, 'got '+total+' filterable of '+cards+' cards');
   await p.click('#cat-kumbh-mela'); await p.waitForTimeout(200);
   ok('Kumbh filter -> '+wantKumbh, await vis()===wantKumbh, 'got '+await vis());
   await p.click('[data-filter="all"]');
   await p.fill('[data-filter-search]','vineyard'); await p.waitForTimeout(320);
   const n=await vis(); ok('search "vineyard" narrows', n>0 && n<total, 'got '+n+' of '+total);
   await p.fill('[data-filter-search]','zzzzqqq'); await p.waitForTimeout(320);
   ok('no-match shows empty state', await p.$eval('[data-filter-empty]',e=>!e.hidden) && await vis()===0);
   await c.close(); }
 for(const [w,mobile] of [[1440,false],[390,true]]){
   const c=await ctx(b,w,844,mobile); const p=await c.newPage();
   p.on('pageerror',e=>errs.push('blog '+w+': '+e.message));
   await p.goto(B+'/blog/',{waitUntil:'load'}); await p.waitForTimeout(400);
   const decline=p.locator('[data-nt-consent=decline]'); if(await decline.isVisible()) await decline.click();
   const drawn=sel=>p.$$eval(sel,els=>els.filter(e=>e.getClientRects().length).length);
   ok('guides '+w+'px: no visible card title is cut off', await p.$$eval('.gcard h3',els=>els.filter(e=>e.getClientRects().length).every(e=>e.scrollHeight<=e.clientHeight+2)));
   ok('guides '+w+'px: every Sponsored label is visible, on top of its picture', await p.$$eval('.gcard-spons [data-sponsored]',els=>els.length>0 && els.every(e=>{
     e.scrollIntoView({block:'center',behavior:'instant'}); const r=e.getBoundingClientRect(), box=e.parentElement.getBoundingClientRect();
     return r.right<=box.right && document.elementFromPoint(r.x+r.width/2,r.y+r.height/2)===e; })));
   const sec=p.locator('#history-heritage'), more=sec.locator('[data-show-all]'), all=await sec.locator('.gcard').count();
   const before=await drawn('#history-heritage .gcard');
   await more.click(); await p.waitForTimeout(150);
   ok('guides '+w+'px: "Show more" unfolds the section, removes itself and moves focus to the first new card',
     before<all && await drawn('#history-heritage .gcard')===all && await more.isHidden() && await p.evaluate(()=>document.activeElement.matches('#history-heritage [data-extra]')));
   await p.evaluate(()=>window.scrollTo({top:document.querySelector('#food-culture').getBoundingClientRect().top+scrollY,behavior:'instant'})); await p.waitForTimeout(500);
   ok('guides '+w+'px: topic buttons stay on screen deep in the list', await p.evaluate(()=>{ const r=document.querySelector('.guide-bar .chips').getBoundingClientRect(); return r.top>=0 && r.bottom<=innerHeight/2; }));
   await p.click('#cat-nature-adventure'); await p.waitForTimeout(500);
   ok('guides '+w+'px: a topic shows only its own section, complete and from the top', await p.evaluate(()=>{
     const s=[...document.querySelectorAll('.guide-group')].filter(e=>e.getClientRects().length), cards=[...s[0].querySelectorAll('.gcard')], bar=document.querySelector('.guide-bar').getBoundingClientRect(), h=s[0].querySelector('h2').getBoundingClientRect();
     return s.length===1 && s[0].id==='nature-adventure' && cards.every(e=>e.getClientRects().length) && h.top>=bar.bottom && h.bottom<innerHeight && !document.querySelector('.asks').getClientRects().length; }));
   await p.click('[data-filter="all"]'); await p.fill('[data-filter-search]','trek'); await p.waitForTimeout(400);
   ok('guides '+w+'px: search gives one list with a visible count and no empty headings',
     await drawn('.guide-group > h2')===0 && await drawn('.gcard')>0 && (await p.textContent('.guide-status')).startsWith(String(await drawn('.gcard'))) && await p.locator('.guide-status').isVisible());
   await p.goto('about:blank'); await p.goto(B+'/blog/#travel-tips',{waitUntil:'load'}); await p.waitForTimeout(300);
   ok('guides '+w+'px: a link to a section opens it in full', await drawn('#travel-tips .gcard')===await p.locator('#travel-tips .gcard').count());
   await c.close(); }

 // ── Nav + mobile menu + keyboard
 console.log('\nNAVIGATION');
 { const c=await ctx(b,390,800,true); const p=await c.newPage();
   p.on('pageerror',e=>errs.push('nav: '+e.message));
   await p.goto(B+'/',{waitUntil:'load'}); await p.waitForTimeout(400);
   ok('mobile menu closed initially', await p.$eval('#mobileMenu',e=>!e.classList.contains('open')));
   ok('closed menu is out of the tab order (visibility:hidden)', await p.$eval('#mobileMenu',e=>getComputedStyle(e).visibility==='hidden'));
   await p.click('#hamburger'); await p.waitForTimeout(350);
   ok('hamburger opens menu', await p.$eval('#mobileMenu',e=>e.classList.contains('open')));
   ok('aria-expanded=true', await p.getAttribute('#hamburger','aria-expanded')==='true');
   ok('body scroll locked', await p.$eval('body',e=>e.style.overflow==='hidden'));
   await p.keyboard.press('Escape'); await p.waitForTimeout(350);
   ok('Escape closes menu', await p.$eval('#mobileMenu',e=>!e.classList.contains('open')));
   await p.click('#hamburger'); await p.waitForTimeout(350);
   const tiles=await p.$$eval('#mobileMenu .mm-tiles .mm-tile',els=>els.map(e=>({href:e.getAttribute('href'),height:Math.round(e.getBoundingClientRect().height)})));
   const priority=['/discover-nashik/','/plan-your-trip/','/kumbh-mela-2027/','/updates/','/events/','/nashik-now/'];
   ok('menu leads with six priority travel tiles, each >= 44px tall', tiles.length===priority.length && tiles.every((t,i)=>t.href===priority[i] && t.height>=44), JSON.stringify(tiles));
   const adTile=p.locator('#mobileMenu > .mm-advertise');
   ok('advertising is a separate visible mobile tile', await adTile.count()===1 && await adTile.isVisible());
   ok('advertising tile has a real link and a >=44px touch target', await adTile.getAttribute('href')==='/advertise/' && (await adTile.boundingBox()).height>=44);
   ok('desktop advertising link is hidden on mobile', await p.locator('.ks-advertise').isHidden());
   await p.keyboard.press('Escape'); await p.waitForTimeout(350);
   ok('body scroll restored', await p.$eval('body',e=>e.style.overflow===''));
   ok('homepage offers a real advertising link and property listing link', await p.locator('.home-partnership a[href="/advertise/"]').isVisible() && await p.locator('.home-partnership a[href="/advertise/#list-your-property"]').isVisible());
   await p.click('#hamburger'); await p.waitForTimeout(350);
   await Promise.all([p.waitForURL('**/advertise/'), adTile.click()]);
   ok('mobile advertising tile opens the advertising page', await p.locator('main h1').textContent()==='Advertise with NashikTourism.com');
   await c.close(); }
 { const c=await ctx(b); const p=await c.newPage();
   // The desktop bar exists from 1200px, where the design hides the chevrons: dropdowns open on hover and on keyboard
   // focus (:focus-within). Test that behaviour on the first item that has a dropdown, whatever it is called.
   await p.goto(B+'/blog/',{waitUntil:'load'}); await p.waitForTimeout(400);
   const shown=()=>p.$eval('.nav-menu > li:has(.dropdown) .dropdown',e=>{const s=getComputedStyle(e);return s.visibility==='visible'&&+s.opacity>0;});
   ok('chevrons stay hidden on the desktop bar (by design)', await p.$$eval('.chevron-btn',els=>els.every(e=>getComputedStyle(e).display==='none')));
   ok('dropdown hidden initially', !(await shown()));
   { const link=p.locator('.nav-menu > li > a').nth(2); await link.hover(); await p.waitForTimeout(450);
     const pill=await p.locator('.nav-pill').boundingBox(), l=await link.boundingBox();
     ok('the hover highlight sits behind the hovered item, not over the logo', Math.abs(pill.x-l.x)<=2 && Math.abs(pill.width-l.width)<=2 && Math.abs(pill.y-l.y)<=4, JSON.stringify([pill,l]));
     await p.mouse.move(700,700); await p.waitForTimeout(450); }
   await p.focus('.nav-menu > li:has(.dropdown) > a'); await p.waitForTimeout(450);
   ok('keyboard focus on the top link opens its dropdown', await shown());
   await p.focus('.nav-menu > li:has(.dropdown) .dropdown a'); await p.waitForTimeout(250);
   ok('dropdown links are reachable by keyboard (still open while focused)', await shown());
   await p.evaluate(()=>document.activeElement.blur()); await p.mouse.move(5,600); await p.waitForTimeout(450);
   ok('moving focus away closes the dropdown', !(await shown()));
   await p.hover('.nav-menu > li:has(.dropdown) > a'); await p.waitForTimeout(450);
   ok('hover opens the dropdown', await shown());
   const desktopAd=p.locator('.kumbh-strip .ks-advertise');
   ok('desktop countdown contains a visible advertising link', await desktopAd.count()===1 && await desktopAd.isVisible() && await desktopAd.getAttribute('href')==='/advertise/');
   const adBox=await desktopAd.boundingBox(), stripBox=await p.locator('.kumbh-strip').boundingBox();
   ok('desktop advertising link fits inside countdown strip', !!adBox && !!stripBox && adBox.x>=stripBox.x && adBox.x+adBox.width<=stripBox.x+stripBox.width && adBox.y>=stripBox.y && adBox.y+adBox.height<=stripBox.y+stripBox.height);
   await Promise.all([p.waitForURL('**/advertise/'), desktopAd.click()]);
   ok('desktop advertising link opens the advertising page', await p.locator('main h1').textContent()==='Advertise with NashikTourism.com');
   await c.close(); }

 // ── Sticky section nav active state
 console.log('\nSTICKY SECTION NAV  /discover-nashik/trimbakeshwar/');
 { const c=await ctx(b); const p=await c.newPage();
   p.on('pageerror',e=>errs.push('dest: '+e.message));
   await p.goto(B+'/discover-nashik/trimbakeshwar/',{waitUntil:'load'}); await p.waitForTimeout(500);
   await p.evaluate(()=>document.getElementById('tips').scrollIntoView()); await p.waitForTimeout(700);
   const cur=await p.$$eval('.dest-nav a.is-current',els=>els.map(e=>e.getAttribute('href')));
   ok('a section is marked current after scrolling', cur.length===1, cur.join(','));
   ok('quick facts rendered', await p.$$eval('.qf-item',e=>e.length)>=4);
   ok('plan-next CTA present', !!(await p.$('#plan-next .btn')));
   await c.close(); }


 // ── Search dialog
 console.log('\nSEARCH DIALOG');
 { const c=await ctx(b,390,800,true); const p=await c.newPage();
   p.on('pageerror',e=>errs.push('search: '+e.message));
   await p.goto(B+'/',{waitUntil:'load'}); await p.waitForTimeout(400);
   ok('header search is a real link to /search/ (works without JS)', await p.getAttribute('#searchOpen','href')==='/search/');
   await p.click('#searchOpen'); await p.waitForTimeout(300);
   ok('dialog opens', await p.$eval('#searchDialog',e=>e.open));
   ok('input is focused', await p.evaluate(()=>document.activeElement&&document.activeElement.id==='searchInput'));
   ok('popular searches are offered', (await p.$$('#searchTry a')).length>=8);
   await p.fill('#searchInput','Trimbakeshwar timing'); await p.waitForTimeout(700);
   const links=await p.$$eval('#searchBody .sr-item a',els=>els.map(e=>e.getAttribute('href')));
   ok('"Trimbakeshwar timing" finds the destination', links.some(h=>h.indexOf('/discover-nashik/trimbakeshwar/')===0), links.slice(0,4).join(' '));
   ok('result count announced in a live region', /result/.test(await p.textContent('#searchStatus')));
   await p.keyboard.press('ArrowDown'); await p.waitForTimeout(100);
   ok('ArrowDown moves focus to the first result', await p.evaluate(()=>!!document.activeElement.closest('.sr-item')));
   await p.keyboard.press('Escape'); await p.waitForTimeout(300);
   ok('Escape closes the dialog', await p.$eval('#searchDialog',e=>!e.open));
   ok('focus returns to the search control', await p.evaluate(()=>document.activeElement.id==='searchOpen'));
   await p.click('#searchOpen'); await p.fill('#searchInput','zzzzqq'); await p.waitForTimeout(600);
   ok('no match shows guidance, not a blank', /Nothing found/.test(await p.textContent('#searchBody')));
   await c.close(); }

 console.log('\nSEARCH PAGE  /search/?q=Kumbh+parking');
 { const c=await ctx(b); const p=await c.newPage();
   p.on('pageerror',e=>errs.push('search page: '+e.message));
   await p.goto(B+'/search/?q=Kumbh+parking',{waitUntil:'load'}); await p.waitForTimeout(900);
   const first=await p.$eval('#sp-results .sr-item a',e=>e.getAttribute('href')).catch(()=> '');
   ok('top result for "Kumbh parking" is the parking section', first.indexOf('/kumbh-mela-2027/#parking-roads')===0, first);
   ok('page is noindex', (await p.$eval('meta[name=robots]',e=>e.content)).indexOf('noindex')>-1);
   ok('browse-everything list is present', (await p.$$('#browse a')).length>20);
   await c.close(); }

 // ── Time-sensitive behaviour in the browser
 console.log('\nEXPIRY AND LIFECYCLE (client side)');
 { const c=await ctx(b); const p=await c.newPage();
   await p.route('**/updates/',async r=>{const resp=await r.fetch(); let body=await resp.text();
     body=body.replace(/data-status="changed"/,'data-status="changed" data-expires="2020-01-01T23:59:59+05:30"'); r.fulfill({response:resp,body});});
   await p.goto(B+'/updates/',{waitUntil:'load'}); await p.waitForTimeout(400);
   // Assert on the card the route handler modified (found by the injected expiry), not on whichever card happens to be first on the page.
   ok('an update past its expiry is shown as Archived without a rebuild', await p.$eval('.update-card[data-expires="2020-01-01T23:59:59+05:30"]',e=>e.getAttribute('data-status')==='archived' && /Archived/.test(e.querySelector('.st').textContent)).catch(()=>false));
   await c.close(); }
 for (const [when, wantBand, wantTop, wantReduced] of [['2026-10-04T10:00:00+05:30',false,true,false],['2027-08-02T10:00:00+05:30',true,true,false],['2028-08-05T10:00:00+05:30',false,false,true]]) {
   const c=await ctx(b); const p=await c.newPage();
   await p.clock.install({time:new Date(when)});
   await p.goto(B+'/',{waitUntil:'load'}); await p.waitForTimeout(400);
   const band=await p.$eval('[data-phase-flag="liveBand"]',e=>!e.hidden);
   const top=await p.$eval('[data-phase-id~="preparation"]',e=>!e.hidden);
   const red=await p.$eval('[data-phase-id~="post_kumbh"]',e=>!e.hidden);
   ok('phase for '+when.slice(0,10)+': live band '+(wantBand?'on':'off')+', Kumbh card '+(wantTop?'full':'reduced'), band===wantBand && top===wantTop && red===wantReduced, [band,top,red].join(','));
   await c.close(); }

 // ── Weather: success and graceful failure
 console.log('\nWEATHER');
 {
   const c=await ctx(b,1280,900,false,{weather:good}); const p=await c.newPage();
   await p.goto(B+'/nashik-now/',{waitUntil:'load'}); await p.waitForTimeout(800);
   const t=await p.textContent('[data-weather]');
   ok('weather renders temperature, condition and a fetch time', /27°C/.test(t) && /Partly cloudy/.test(t) && /Fetched/.test(t), t.slice(0,80));
   ok('weather is labelled model-based with an IMD link', /not an official forecast/.test(t) && !!(await p.$('[data-weather] a[href*="imd.gov.in"]')));
   ok('no raw undefined/NaN/null shown', !/undefined|NaN|null/.test(t));
   await c.close(); }
 for (const [label,handler] of [['network failure',r=>r.abort()],['HTTP 500',r=>r.fulfill({status:500,body:'x'})],['malformed JSON',r=>r.fulfill({status:200,contentType:'application/json',body:'{"current":{}}'})]]) {
   const c=await ctx(b,1280,900,false,{weather:handler}); const p=await c.newPage();
   await p.goto(B+'/nashik-now/',{waitUntil:'load'}); await p.waitForTimeout(900);
   const t=await p.textContent('[data-weather]');
   ok('weather '+label+' falls back to a sentence with an IMD link', /not available/.test(t) && !/undefined|NaN|null/.test(t) && !!(await p.$('[data-weather] a[href*="imd.gov.in"]')), t.slice(0,80));
   await c.close(); }


 // ── Contact layout: same shared width as Advertise, form first on mobile.
 console.log('\nCONTACT  /contact/');
 for (const w of [1440,390,320]) {
   const mobile=w<768, c=await ctx(b,w,900,mobile), p=await c.newPage();
   p.on('pageerror',e=>errs.push('contact: '+e.message));
   await p.goto(B+'/advertise/',{waitUntil:'load'});
   const reference=await p.locator('.ph-inner').boundingBox();
   await p.goto(B+'/contact/?topic=advertising',{waitUntil:'load'});
   const hero=await p.locator('.ph-inner').boundingBox();
   const grid=await p.locator('.contact-wrap').boundingBox();
   const form=await p.locator('.contact-form-wrap').boundingBox();
   const info=await p.locator('.contact-info').boundingBox();
   ok('contact '+w+'px: same width and left edge as Advertise',
      Math.abs(hero.x-reference.x)<2 && Math.abs(hero.width-reference.width)<2 &&
      Math.abs(grid.x-reference.x)<2 && Math.abs(grid.width-reference.width)<2);
   ok('contact '+w+'px: '+(mobile?'form first, single column':'information left, wider form right'),
      mobile ? form.y+form.height<=info.y+1 && Math.abs(form.width-info.width)<2 :
      info.x+info.width<=form.x+1 && Math.abs(form.y-info.y)<2 && form.width>info.width);
   const email=await p.locator('#email').boundingBox(), phone=await p.locator('#phone').boundingBox();
   ok('contact '+w+'px: personal details '+(mobile?'stack':'two columns'),
      mobile ? email.y+email.height<=phone.y+1 : Math.abs(email.y-phone.y)<2 && email.x+email.width<=phone.x+1);
   ok('contact '+w+'px: no horizontal overflow and usable inputs',
      await p.evaluate(()=>document.documentElement.scrollWidth<=document.documentElement.clientWidth+1 &&
        [...document.querySelectorAll('#contactForm input:not([type=hidden]):not([name=_gotcha]), #contactForm select, #contactForm textarea, #contactForm button')].every(e=>e.getBoundingClientRect().height>=44 && e.getBoundingClientRect().right<=document.documentElement.clientWidth+1)));
   ok('contact '+w+'px: advertising topic preselected',await p.inputValue('#subject')==='advertising');
   ok('contact '+w+'px: privacy link and all eight topics retained',
      await p.locator('#contactForm a[href="/privacy/"]').count()===1 && await p.locator('#subject option').count()===9);
   await c.close();
 }
 { const c=await ctx(b,390,800,true), p=await c.newPage();
   p.on('pageerror',e=>errs.push('contact form: '+e.message));
   // Exercise the real submission handler without sending a real enquiry.
   let sent=0;
   await c.route('https://formspree.io/**',r=>{sent++;return r.fulfill({status:200,contentType:'application/json',body:'{"ok":true}'});});
   await p.goto(B+'/advertise/',{waitUntil:'load'});
   await p.locator('.placement-link[href*="placement=sponsored-guide"]').click();
   await p.waitForURL('**/contact/?topic=advertising&placement=sponsored-guide#contact-form',{waitUntil:'load'});
   ok('guide enquiry selects the advertised placement',await p.inputValue('#subject')==='advertising' &&
     await p.inputValue('#placement')==='sponsored-guide' && await p.locator('#placement').isVisible());
   await p.selectOption('#placement','annual');
   ok('advertisers can choose a different format',await p.evaluate(()=>new FormData(document.querySelector('#contactForm')).get('placement')==='annual'));
   await p.selectOption('#subject','travel_query');
   ok('other topics exclude placement from the enquiry',await p.locator('#placement').isHidden() &&
     await p.evaluate(()=>!new FormData(document.querySelector('#contactForm')).has('placement')));
   await p.goto(B+'/contact/?topic=business_listing#contact-form',{waitUntil:'load'});
   ok('contact listing link selects business_listing',await p.inputValue('#subject')==='business_listing');
   await p.fill('#fname','QA'); await p.fill('#email','qa@example.test'); await p.fill('#message','Mock enquiry');
   await p.locator('#contactForm button[type=submit]').click();
   await p.locator('#formSuccess').waitFor({state:'visible'});
   ok('contact submission keeps success feedback and sends exactly once',sent===1 && await p.locator('#contactForm').isHidden());
   await c.close();
 }


 // ── Shared editorial typography, casing and conversion CTA consistency.
 console.log('\nEDITORIAL UI POLISH /');
 const polishPages=[
   ['/', ['#place-links a','.home-now-h','.kc-title','.bmeta'], ['.hh-search button']],
   ['/blog/', ['.gmeta','.rlink','.chip'], []],
   ['/discover-nashik/', ['.dest-card .dc-kicker','.dest-card .rlink','.qa-label'], []],
   ['/kumbh-mela-2027/', ['.ph-eyebrow','.answer .a-q','.kc-title'], ['#main .btn-primary']],
   ['/blog/harihar-fort-nashik-trek-safety/', ['.ph-eyebrow','.qa-label'], []],
   ['/nashik-now/', ['.ph-eyebrow'], []],
   ['/advertise/', ['.ph-eyebrow','.advertise-page .mini'], ['.page-head .signup-row .btn-white[href="/contact/?topic=advertising"]']],
   ['/contact/', ['.ph-eyebrow'], ['#contactForm .submit-btn']]
 ];
 for(const w of [1440,390]){
   const c=await ctx(b,w,900,w<768),p=await c.newPage();
   p.on('pageerror',e=>errs.push('editorial polish '+w+': '+e.message));
   for(const [url,labels,buttons] of polishPages){
     await p.goto(B+url,{waitUntil:'load'});
     for(const sel of labels){
       const el=p.locator(sel).first();
       ok('editorial '+w+'px '+url+' '+sel+': natural casing',await el.count()>0 && await el.evaluate(e=>getComputedStyle(e).textTransform==='none'));
     }
     for(const sel of buttons){
       const el=p.locator(sel).first();
       ok('editorial '+w+'px '+url+' '+sel+': consistent plum primary action',await el.count()>0 && await el.evaluate(e=>{const s=getComputedStyle(e);return s.color==='rgb(255, 255, 255)' && s.backgroundColor==='rgb(77, 30, 87)' && s.backgroundImage==='none';}));
     }
     ok('editorial '+w+'px '+url+': normal navigation and no horizontal overflow',
       await p.evaluate(()=>getComputedStyle(document.querySelector('.nav-menu > li > a')).textTransform==='none' && document.documentElement.scrollWidth<=document.documentElement.clientWidth+1));
   }
   await p.goto(B+'/blog/',{waitUntil:'load'});
   const disclosure=p.locator('.sponsored-label').first();
   ok('editorial '+w+'px: sponsored disclosure styling retained',await disclosure.count()>0 && await disclosure.evaluate(e=>getComputedStyle(e).textTransform==='uppercase'));
   await p.goto(B+'/',{waitUntil:'load'});
   ok('editorial '+w+'px: homepage section headings visible, no decorative eyebrow above them',await p.locator('#main .section-eyebrow').count()===0 && await p.locator('#explore-h').isVisible() && await p.locator('#guides-h').isVisible());
   await c.close();
 }


 // Check the localized handoff with no submissions.
 for (const path of ['/kumbh-mela-2027/', '/hi/kumbh-mela-2027/', '/mr/kumbhmela-2027/']) {
   const c = await ctx(b,390,900,true), p = await c.newPage();
   await p.goto(B+path+'#from-indore',{waitUntil:'load'});
   ok(path+' city deep link', await p.locator('#from-indore').evaluate(e=>e.open));
   const quote = await p.locator('#from-indore a[href*="origin="]').getAttribute('href');
   await p.goto(B+quote,{waitUntil:'load'});
   if(!quote.includes('/plan-my-trip/')) {
     const onward = await p.locator('#trip-enquiry a[href*="origin="]').getAttribute('href');
     await p.goto(new URL(onward,B).href,{waitUntil:'load'});
   }
   ok(path+' prefill with consent untouched', await p.locator('#from').inputValue()==='Indore, Madhya Pradesh' && !await p.locator('#consent').isChecked());
   await c.close();
 }

 // Compare options in all languages. Never send visitor data to the live endpoint.
 {
   const c = await ctx(b,320,880,true), p = await c.newPage();
   let posts = 0;
   await c.route('https://formspree.io/**', r => {
     posts++;
     return r.fulfill({status: posts === 1 ? 500 : 200, body:'{}'});
   });
   await p.goto(B+'/kumbh-mela-2027/plan-my-trip/?origin=surat&lang=hi#trip-enquiry',{waitUntil:'load'});
   const decline = p.locator('[data-nt-consent=decline]');
   if (await decline.isVisible()) await decline.click();
   ok('Hindi form on arrival', (await p.locator('label[for=name]').innerText()).includes('आपका'));
   for (const choice of ['stay','cab_return','package']) {
     await p.locator('[data-quote="'+choice+'"]').click();
     ok('request '+choice, await p.inputValue('#quote_for')===choice && posts===0);
   }
   await p.fill('#group','4');
   await p.locator('#pkg-lang button[lang=mr]').click();
   ok('Marathi preserves choices without consent', (await p.locator('label[for=name]').innerText()).includes('तुमचे') &&
     await p.inputValue('#from')==='Surat, Gujarat' && await p.inputValue('#group')==='4' &&
     await p.inputValue('#quote_for')==='package' && !await p.isChecked('#consent'));
   await p.fill('#name','QA');
   await p.fill('#phone','0000000000');
   for (const id of ['dates','budget','accommodation','language']) await p.selectOption('#'+id,{index:1});
   const send = p.locator('#enquiryForm button[type=submit]');
   await send.click();
   ok('no submission before permission',posts===0);
   await p.check('#consent');
   await send.click();
   await p.locator('#enqError').waitFor({state:'visible'});
   ok('localized failure preserves request', (await p.innerText('#enqError')).includes('चौकशी') && await p.inputValue('#quote_for')==='package');
   await send.click();
   await p.locator('#enqSuccess').waitFor({state:'visible'});
   ok('localized confirmation after retry',posts===2 && (await p.innerText('#enqSuccess')).includes('धन्यवाद'));
   await c.close();
 }

 // ── Quote-based trip budget calculator: no price defaults or live submissions.
 console.log('\nKUMBH TRIP BUDGET');
 for (const w of [1440, 390, 320]) {
   const c = await ctx(b,w,900,w<768), p = await c.newPage();
   p.on('pageerror',e=>errs.push('trip budget '+w+': '+e.message));
   let submissions=0;
   await c.route('https://formspree.io/**',r=>{submissions++; return r.fulfill({status:200,body:'{}'});});
   await p.goto(B+'/kumbh-mela-2027/plan-my-trip/',{waitUntil:'load'});
   const decline=p.locator('[data-nt-consent=decline]');
   if(await decline.isVisible()) await decline.click();
   await p.evaluate(()=>{ window.__budgetCalls=[]; window.NTA={track:(...args)=>window.__budgetCalls.push(args)}; });
   const calc=p.locator('#tripBudgetForm button[type=submit]');
   ok('budget '+w+'px: price inputs are blank',await p.inputValue('#tb-stay')==='' && await p.inputValue('#tb-food')==='' && await p.inputValue('#tb-transport')==='');
   await calc.click();
   ok('budget '+w+'px: unknown rates cannot silently become zero',await p.locator('#tb-breakdown').isHidden());
   await p.fill('#tb-people','4'); await p.fill('#tb-days','3'); await p.fill('#tb-nights','2'); await p.fill('#tb-rooms','2');
   await p.fill('#tb-stay','2000'); await p.fill('#tb-food','500'); await p.fill('#tb-transport','1500'); await p.fill('#tb-extras','500');
   await calc.click();
   ok('budget '+w+'px: group total and per-person math',await p.locator('#tb-total').textContent()==='₹16,000' && await p.locator('#tb-per-person').textContent()==='₹4,000');
   ok('budget '+w+'px: analytics contains only page path, no amounts or personal inputs',await p.evaluate(()=>{const calls=window.__budgetCalls.filter(a=>a[0]==='trip_budget_calculated'); return calls.length===1 && JSON.stringify(calls[0][1])===JSON.stringify({page_path:location.pathname}) && calls[0][2].once==='page';}));
   ok('budget '+w+'px: no horizontal overflow or clipped fields',await p.evaluate(()=>document.documentElement.scrollWidth<=document.documentElement.clientWidth+1 && [...document.querySelectorAll('#tripBudgetForm input')].every(e=>e.getBoundingClientRect().height>=44 && e.getBoundingClientRect().right<=document.documentElement.clientWidth+1)));
   await p.locator('#tb-use').click();
   ok('budget '+w+'px: transfer only existing group size and budget band, never submit',await p.inputValue('#group')==='4' && await p.inputValue('#budget')==='Under ₹10,000' && submissions===0);
   await p.fill('#tb-nights','4'); await calc.click();
   ok('budget '+w+'px: impossible nights rejected and old estimate hidden',await p.locator('#tb-error').isVisible() && await p.locator('#tb-breakdown').isHidden());
   await p.fill('#tb-nights','0'); await p.fill('#tb-extras',''); await calc.click();
   ok('budget '+w+'px: day-only trip ignores lodging and blank optional extras',await p.locator('#tb-stay').isDisabled() && await p.locator('#tb-total').textContent()==='₹7,500');
   await p.fill('#tb-food','0');
   ok('budget '+w+'px: stale estimate cannot be transferred',await p.locator('#tb-use').isHidden());
   await p.locator('#tripBudgetForm button[type=reset]').click();
   ok('budget '+w+'px: reset clears quotes and re-enables overnight fields',await p.inputValue('#tb-stay')==='' && await p.locator('#tb-stay').isEnabled() && await p.locator('#tb-breakdown').isHidden());
   await c.close();
 }
 { const c=await ctx(b,1280,900,false,{javaScriptEnabled:false}), p=await c.newPage();
   await p.goto(B+'/kumbh-mela-2027/plan-my-trip/',{waitUntil:'load'});
   ok('budget without JavaScript: calculator hidden but existing enquiry remains accessible',await p.locator('#trip-budget').isHidden() && await p.locator('#enquiryForm').isVisible());
   await c.close();
 }

 // ── Keyboard: skip link is first, focus is visible
 { const c=await ctx(b,390,844,true); const p=await c.newPage();
   await p.goto(B+'/kumbh-mela-2027/#parking-roads',{waitUntil:'load'});
   ok('Kumbh search links open parking',await p.locator('#parking-roads details.hub-panel[open]').count()===1);
   ok('four bathing dates visible without expanding sources',await p.locator('.bath-days time:visible').count()===4);
   await p.goto(B+'/kumbh-mela-2027/#where-to-stay');
   await p.waitForSelector('#stay details.hub-panel[open]',{timeout:3000});
   ok('legacy stay link opens stay guide',await p.locator('#stay details.hub-panel').evaluate(el=>el.open));
   await c.close(); }

 console.log('\nKEYBOARD');
 { const c=await ctx(b,1280,900); const p=await c.newPage();
   await p.goto(B+'/kumbh-mela-2027/',{waitUntil:'load'}); await p.waitForTimeout(300);
   await p.keyboard.press('Tab');
   ok('first Tab stop is the skip link', await p.evaluate(()=>document.activeElement.classList.contains('skip-link')));
   await p.keyboard.press('Enter'); await p.waitForTimeout(150);
   ok('skip link lands on <main>', await p.evaluate(()=>location.hash==='#main'));
   const out=await p.evaluate(()=>{document.querySelector('.faq-item summary').focus();const cs=getComputedStyle(document.activeElement);return cs.outlineStyle!=='none'&&parseFloat(cs.outlineWidth)>=2;});
   ok('focus indicator is visible on an FAQ control', out);
   await c.close(); }

 await b.close();
 if(errs.length){ console.log('\nPAGE ERRORS:'); errs.forEach(e=>console.log('  '+e)); }
 console.log('\n'+pass+' passed, '+fail+' failed, '+errs.length+' page errors');
 process.exit(fail||errs.length?1:0);
})();
