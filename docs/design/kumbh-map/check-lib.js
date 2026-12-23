// Shared by the check scripts: presses buttons the way a visitor has to, now that a phone keeps some of them out of sight.
module.exports=p=>{p.setDefaultNavigationTimeout(20000);const click=p.click.bind(p);p.click=async(s,o)=>{
 if(/^\[data-t=/.test(s))for(let i=0;i<6&&!await p.locator(s).first().isVisible();i++)await click('#bk');
 // on a phone the map choices and the round buttons are behind one button
 if(/^(#z[a-z]|#ns|#sw .*|\[data-v=\w+\])$/.test(s)&&!await p.locator(s).first().isVisible()&&await p.locator('#opt').isVisible())await click('#opt');
 return click(s.startsWith('[data-t=')||s.startsWith('[data-v=')?s+' >> nth=0':s,o)};
 // district and city lie on top of each other, so the question is not which painting shows but which map is in charge
 const vis=p.isVisible.bind(p),of={'#wc':'city','#wd':'dist','#wp':'pan'};p.isVisible=async(s,o)=>of[s]?await p.locator('#map').getAttribute('data-w')==of[s]:vis(s,o);
 // waits until the map has stopped moving, however busy the computer is
 p.rest=()=>p.evaluate(async()=>{let a='',n=0;for(let i=0;i<400&&n<8;i++){const b=document.getElementById('art').style.transform+[...document.querySelectorAll('.sg,.pin')].map(e=>e.className).join();n=a==b?n+1:0;a=b;await new Promise(r=>setTimeout(r,40))}});
 // the part of the map that can be seen: a phone has a sheet over the rest
 p.seen=()=>p.evaluate(()=>{const m=document.getElementById('map').getBoundingClientRect(),q=document.getElementById('panel').getBoundingClientRect();return{x:m.x,y:m.y,width:m.width,height:innerWidth>760||!q.height?m.height:q.top-m.y}});return p};
