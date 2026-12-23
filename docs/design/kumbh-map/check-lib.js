// Shared by the check scripts: presses buttons the way a visitor has to, now that a phone keeps some of them out of sight.
module.exports=p=>{p.setDefaultNavigationTimeout(20000);const click=p.click.bind(p);p.click=async(s,o)=>{
 if(/^\[data-t=/.test(s))for(let i=0;i<6&&!await p.locator(s).first().isVisible();i++)await click('#bk');
 // on a phone the map choices and the round buttons are behind one button
 if(/^(#z[a-z]|#ns|#sw .*|\[data-v=\w+\])$/.test(s)&&!await p.locator(s).first().isVisible()&&await p.locator('#opt').isVisible())await click('#opt');
 return click(s.startsWith('[data-t=')||s.startsWith('[data-v=')?s+' >> nth=0':s,o)};
 // the part of the map that can be seen: a phone has a sheet over the rest
 p.seen=()=>p.evaluate(()=>{const m=document.getElementById('map').getBoundingClientRect(),q=document.getElementById('panel').getBoundingClientRect();return{x:m.x,y:m.y,width:m.width,height:innerWidth>760||!q.height?m.height:q.top-m.y}});return p};
