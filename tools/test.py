"""Drives the game in a real browser, saves screenshots and prints what it finds.

python tools/test.py <folder for screenshots> [checks]

checks: title race0 race1 race2 cup trial phone extra crash fps sim<track>,<level>,<car>
        for example sim0,1,2 races Brute on Harbour Loop at Medium with a rough key-pressing driver
"""
import sys,asyncio
from pathlib import Path
from playwright.async_api import async_playwright
PAGE=Path(__file__).resolve().parent.parent/'index.html'
if len(sys.argv)<2:sys.exit(__doc__)
O=sys.argv[1];WHAT=sys.argv[2:] or ['title','cup','trial','phone','crash','fps'];Path(O).mkdir(parents=True,exist_ok=True)
HOOK="window.G=G;window.dbg={T:()=>T,tick,CARS,TRACKS,SAVE,R,U,drive,results,place,grid,cam,boxes};"
async def main():
    src=PAGE.read_text(encoding='utf-8');k="size();G.track=";assert src.count(k)==1;src=src.replace(k,HOOK+k)
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=["--use-angle=d3d11","--enable-gpu","--ignore-gpu-blocklist"])
        async def page(w=1280,h=720,**kw):
            c=await b.new_context(viewport={'width':w,'height':h},**kw);p=await c.new_page()
            p.on('pageerror',lambda e:print('PAGEERR',str(e)[:500].encode('ascii','replace').decode()));p.on('console',lambda m:print('ERR',m.text[:900].encode('ascii','replace').decode()) if m.type=='error' else None)
            async def fx(r):await r.fulfill(body=src,content_type='text/html')
            await p.route('http://game.test/**',fx);await p.goto('http://game.test/');await p.wait_for_function("window.G&&document.getElementById('wait').classList.contains('off')",timeout=14000);return p
        for w in WHAT:
            if w=='title':
                p=await page();await p.wait_for_timeout(2500);await p.screenshot(path=O+'/title.png');await p.click('#m-quick');await p.wait_for_timeout(1500);await p.screenshot(path=O+'/setup.png');await p.close()
            if w.startswith('race'):
                t=int(w[4]);p=await page();await p.click('#m-quick');await p.click(f'#k-{["harbour","lemon","light"][t]}');await p.wait_for_function("document.getElementById('wait').classList.contains('off')");await p.wait_for_timeout(300);await p.click('#start');await p.evaluate('G.auto=true');await p.wait_for_timeout(2500);await p.screenshot(path=f'{O}/r{t}a.png');await p.wait_for_timeout(7000);await p.screenshot(path=f'{O}/r{t}b.png');await p.wait_for_timeout(6000);await p.screenshot(path=f'{O}/r{t}c.png');await p.close()
            if w.startswith('sim'):
                p=await page(640,360);t,d,car=[int(x) for x in w[3:].split(',')]
                r=await p.evaluate('''async([t,d,car])=>{const D=dbg;D.SAVE.diff=d;D.SAVE.car=car;D.SAVE.cup=true;document.getElementById('m-quick').click();document.getElementById('k-'+D.TRACKS[t].id).click();const ok=()=>document.getElementById('wait').classList.contains('off');await new Promise(r=>setTimeout(r,200));while(!ok())await new Promise(r=>setTimeout(r,60));
                 document.getElementById('start').click();const T=D.T(),me=G.me,I=me.inp;const hist=[];let slowT=0,slowMax=0,wall=0,maxu=0,air=0,dr=0,stuck=0,pos=[];const real=window.requestAnimationFrame;window.requestAnimationFrame=()=>0;
                 // a rough human: keys only, 0.18 s late, brakes a bit early, drifts in real corners
                 const wr=a=>Math.atan2(Math.sin(a),Math.cos(a));let lw=0;
                 const set=(k,v)=>dispatchEvent(new KeyboardEvent(v?'keydown':'keyup',{code:k,bubbles:true}));
                 const st={};const K=(k,v)=>{if(!!st[k]!==!!v){st[k]=v;set(k,v)}};
                 for(let n=0;n<90*260&&!me.fin;n++){const la=Math.round((8+me.v*.5)/T.ds),a=T.I(me.i+la),e=-wr(Math.atan2(T.X[a]-T.TZ[a]*T.LN[a]*.6-me.x,T.Z[a]+T.TX[a]*T.LN[a]*.6-me.z)-me.h);hist.push(e);const q=hist[Math.max(0,hist.length-17)];const kk=Math.abs(T.KN[T.I(me.i+6)]);
                  K('ArrowLeft',q<-.055);K('ArrowRight',q>.055);const vm=T.VM[T.I(me.i+7)]*.97;K('ArrowUp',me.v<vm);K('ArrowDown',me.v>vm+3);K('Space',kk>.016&&Math.abs(q)>.1&&me.v>18);K('ShiftLeft',kk<.006&&me.tank>.3);
                  const v0=me.v;D.tick(1/90);if(Math.abs(me.u)>10.5)wall++;maxu=Math.max(maxu,Math.abs(me.u));if(me.air)air++;if(me.dr)dr++;slowT=me.v<6&&n>600?slowT+1:0;slowMax=Math.max(slowMax,slowT);if(slowT===270&&!window.dump){const q=D.place&&T.at(me.s,0,{});window.dump={v:+me.v.toFixed(2),u:+me.u.toFixed(2),rel:+wr(me.h-q.h).toFixed(2),w:+me.w.toFixed(2),push:[+me.px.toFixed(2),+me.pz.toFixed(2)],inp:JSON.stringify(me.inp),ast:me.ast,air:me.air,dr:me.dr,s:Math.round(me.s),st:JSON.stringify(st),e:+e.toFixed(2),near:G.cars.filter(c=>c!==me).map(c=>+Math.hypot(c.x-me.x,c.z-me.z).toFixed(1)),props:T.dyn.filter(b=>Math.hypot(b.x-me.x,b.z-me.z)<4).map(b=>[b.k,b.on])}}}
                 const rk=[...G.cars].sort((a,b)=>(a.fin&&b.fin)?a.fin-b.fin:a.fin?-1:b.fin?1:b.dist-a.dist);
                 return {dump:window.dump,longestStop:+(slowMax/90).toFixed(1),hurt:Math.round(me.hurt),track:D.TRACKS[t].id,diff:d,pos:rk.indexOf(me)+1,laps:me.laps.map(x=>+x.toFixed(1)),wallSec:+(wall/90).toFixed(1),airSec:+(air/90).toFixed(1),driftSec:+(dr/90).toFixed(1),rivals:rk.filter(c=>!c.me).map(c=>c.name+' '+(c.laps.map(x=>x.toFixed(1)).join('/'))+' gap '+(c.dist-me.dist).toFixed(0))}}''',[t,d,car])
                print(r);await p.close()
            READY="document.getElementById('wait').classList.contains('off')"
            FF='''()=>{G.auto=true;let n=0;while(G.mode==='race'&&n++<90*260)dbg.tick(1/90);return [G.mode,n]}'''
            if w=='cup':
                p=await page();await p.click('#m-cup');await p.wait_for_function(READY);await p.click('#d-0')
                print('comet locked at start:',await p.evaluate("document.getElementById('c-comet').click(),document.getElementById('start').disabled"));await p.click('#c-vela');await p.click('#p-2');await p.wait_for_timeout(300);await p.screenshot(path=O+'/cupset.png');await p.click('#start')
                for i in range(3):
                    print('race',i+1,await p.evaluate(FF));await p.wait_for_timeout(700)
                    if i==0:await p.screenshot(path=O+'/fin.png')
                    await p.wait_for_function("document.body.dataset.s==='result'",timeout=9000);await p.wait_for_timeout(300);print(await p.inner_text('#rh'),'|',await p.inner_text('#rs'),'|',(await p.inner_text('#rt')).replace(chr(10),' ; ').replace(chr(9),' '));await p.screenshot(path=f'{O}/res{i}.png')
                    if i<2:
                        await p.click('#r-next');await p.wait_for_function(READY+"&&G.mode==='race'",timeout=20000)
                await p.click('#r-menu');await p.wait_for_function(READY);await p.click('#m-quick');await p.wait_for_function(READY);await p.click('#c-comet');print('comet open after cup:',await p.evaluate("!document.getElementById('start').disabled"));await p.wait_for_timeout(400);await p.screenshot(path=O+'/comet.png');await p.reload();await p.wait_for_function("window.G&&"+READY);print('saved after reload:',await p.evaluate("[dbg.SAVE.cup,dbg.SAVE.car,Object.keys(dbg.SAVE.best)]"));await p.close()
            if w=='trial':
                p=await page();await p.click('#m-time');await p.wait_for_function(READY);await p.click('#c-brute');await p.click('#start');print('trial',await p.evaluate(FF));await p.wait_for_function("document.body.dataset.s==='result'",timeout=9000);print(await p.inner_text('#rh'),'|',await p.inner_text('#rs'));await p.click('#r-next')
                await p.evaluate("G.auto=true");await p.wait_for_timeout(8600);print('ghost visible',await p.evaluate("!!G.gh&&G.gh.m.g.visible"));await p.screenshot(path=O+'/ghost.png')
                await p.evaluate("G.auto=false");await p.keyboard.press('Escape');t0=await p.evaluate('G.t');await p.wait_for_timeout(500);print('pause holds',t0==await p.evaluate('G.t'),await p.evaluate('document.body.dataset.s'));await p.screenshot(path=O+'/pause.png');await p.click('#p-go')
                await p.keyboard.down('ArrowUp');await p.wait_for_timeout(1500);v=await p.evaluate('G.me.v');await p.keyboard.down('ArrowDown');await p.wait_for_timeout(700);print('keys: go',round(v,1),'brake',round(await p.evaluate('G.me.v'),1));await p.keyboard.up('ArrowUp');await p.keyboard.up('ArrowDown');await p.keyboard.press('KeyC');await p.keyboard.press('KeyC');await p.wait_for_timeout(200);await p.screenshot(path=O+'/bonnet.png');await p.keyboard.press('Escape');await p.click('#p-quit');await p.wait_for_timeout(500);await p.click('#m-help');await p.wait_for_timeout(200);await p.screenshot(path=O+'/help.png');await p.close()
            if w=='phone':
                for n,(a,h) in {'wide':(844,390),'tall':(390,844)}.items():
                    p=await page(a,h,has_touch=True,is_mobile=True,device_scale_factor=2);await p.wait_for_timeout(800);await p.screenshot(path=f'{O}/{n}1.png');await p.tap('#m-quick');await p.wait_for_function(READY);await p.wait_for_timeout(500);await p.screenshot(path=f'{O}/{n}2.png');await p.tap('#start');await p.wait_for_timeout(6500);await p.screenshot(path=f'{O}/{n}3.png');print(n,'auto throttle speed',round(await p.evaluate('G.me.v'),1),'overflow',await p.evaluate("document.documentElement.scrollWidth>innerWidth"),'panel fits',await p.evaluate("[...document.querySelectorAll('#setup .panel')].every(e=>e.scrollHeight<=e.clientHeight+2)"));await p.close()
            if w.startswith('look'):
                t=int(w[4]);p=await page();await p.click('#m-quick');await p.click(f'#k-{["harbour","lemon","light"][t]}');await p.wait_for_function(READY);await p.click('#c-'+['pip','vela','brute'][t]);await p.wait_for_timeout(400);await p.screenshot(path=f'{O}/g{t}.png');await p.click('#start')
                await p.evaluate("()=>{G.auto=true;while(G.me.dist<dbg.T().hump-45)dbg.tick(1/90)}")
                await p.wait_for_function('G.me.air||G.me.dist>dbg.T().hump+30',timeout=6000);await p.screenshot(path=f'{O}/j{t}.png')
                for k,f in enumerate((.45,.8)):
                    await p.evaluate(f"()=>{{while(G.me.dist<dbg.T().L*{f})dbg.tick(1/90)}}");await p.wait_for_timeout(900);await p.screenshot(path=f'{O}/l{t}{k}.png')
                await p.close()
            if w=='extra':
                p=await page();await p.click('#m-quick');await p.click('#k-light');await p.wait_for_function(READY);await p.click('#start');await p.evaluate("()=>{G.auto=true;while(G.cd>0||G.me.dist<60)dbg.tick(1/90);G.paused=true}")
                await p.evaluate("()=>{const l=dbg.T().lh,c=dbg.cam;c.position.set(l.x+70,l.y-14,l.z+70);c.lookAt(l.x,l.y-10,l.z);c.updateMatrixWorld()}");await p.wait_for_timeout(300);await p.screenshot(path=O+'/beam.png')
                await p.evaluate("()=>{G.paused=false;let n=0;while(G.me.dist<dbg.T().L*3-25&&n++<20000)dbg.tick(1/90)}");await p.wait_for_function("G.mode==='finish'",timeout=8000);await p.wait_for_timeout(250);await p.screenshot(path=O+'/fin.png');await p.close()
            if w=='crash':
                p=await page();await p.click('#m-quick');await p.click('#start');await p.evaluate("()=>{G.auto=true;while(G.cd>0||G.me.dist<150)dbg.tick(1/90);window.shotcam=1}")
                r=await p.evaluate('''()=>{const T=dbg.T(),me=G.me,o=G.cars.find(c=>!c.me),out={};const P=(c,s,u,h,v)=>{dbg.place(c,s,u);c.h+=h;c.v=v};
                 G.cars.forEach((c,i)=>{if(c!==me&&c!==o)P(c,700+i*30,0,0,0)});const inp=me.inp;G.auto=false;
                 const mom=()=>[me,o].reduce((a,c)=>{a[0]+=c.ms*(Math.sin(c.h)*c.v+c.px);a[1]+=c.ms*(Math.cos(c.h)*c.v+c.pz);return a},[0,0]).map(x=>+x.toFixed(2));
                 P(me,200,1.2,0,45);P(o,205.5,0,0,18);me.hurt=o.hurt=0;const m0=mom();window.B=dbg.boxes;let n=0,v0=[me.v,o.v];while(n++<90){me.x+=Math.sin(me.h)*me.v/90;me.z+=Math.cos(me.h)*me.v/90;o.x+=Math.sin(o.h)*o.v/90;o.z+=Math.cos(o.h)*o.v/90;dbg.boxes(me,o);if(me.hurt)break}
                 out.rear={momBefore:m0,momAfter:mom(),v0,v1:[+me.v.toFixed(1),+o.v.toFixed(1)],spin:[+me.w.toFixed(2),+o.w.toFixed(2)]};return out}''')
                print(r)
                # shunt, watched from the side
                async def cam(name,wait,back=5.2,side=4.2,up=2.1,who='me'):
                    await p.wait_for_timeout(wait);await p.evaluate(f"()=>{{G.paused=true;const c={'G.me' if who=='me' else 'G.cars.find(c=>!c.me)'},k=dbg.cam,s=Math.sin(c.h),z=Math.cos(c.h);k.position.set(c.x+s*{back}+z*{side},c.y+{up},c.z+z*{back}-s*{side});k.up.set(0,1,0);k.lookAt(c.x,c.y+.6,c.z);k.fov=46;k.updateProjectionMatrix();k.updateMatrixWorld()}}");await p.wait_for_timeout(200);await p.screenshot(path=f'{O}/{name}.png');await p.evaluate("G.paused=false")
                await p.evaluate("()=>{const o=G.cars.find(c=>!c.me);dbg.place(G.me,215,1.2);G.me.v=48;dbg.place(o,224,.3);o.v=14;for(let n=0;n<200&&G.me.hurt<20;n++)dbg.tick(1/90)}");await cam('c1',60)
                await p.evaluate("()=>{const o=G.cars.find(c=>!c.me);dbg.place(o,900,0);dbg.place(G.me,420,6);G.me.h-=.75;G.me.v=42;for(let n=0;n<90;n++)dbg.tick(1/90)}");await cam('c2',40);await cam('c2b',10,4.4,-3.6,1.8)
                await p.evaluate("()=>{const T=dbg.T(),b=T.dyn.find(b=>b.k==='d_tyre'),a={};dbg.place(G.me,b.i*T.ds-22,Math.sign((b.x-T.X[b.i])*-T.TZ[b.i]+(b.z-T.Z[b.i])*T.TX[b.i])*10.3);G.me.v=40;for(let n=0;n<62;n++)dbg.tick(1/90)}");await cam('c3',30,-7,1.5,3.2)
                await p.evaluate("()=>{const T=dbg.T(),b=T.dyn.find(b=>b.k==='d_crate');dbg.place(G.me,b.i*T.ds-18,Math.sign((b.x-T.X[b.i])*-T.TZ[b.i]+(b.z-T.Z[b.i])*T.TX[b.i])*10.4);G.me.v=36;for(let n=0;n<58;n++)dbg.tick(1/90)}");await cam('c4',30,-7,1.5,3.2)
                await p.evaluate("()=>{for(let n=0;n<900;n++)dbg.tick(1/90)}");print('loose props',await p.evaluate("(()=>{const D=dbg.T().dyn;return [D.length,'moved '+D.filter(b=>b.moved).length,'awake '+D.filter(b=>b.on).length,'bad '+D.filter(b=>!isFinite(b.x+b.y+b.q.x)).length]})()"));await p.close()
            if w=='fps':
                for t in range(3):
                    p=await page(1280,720);await p.click('#m-quick');await p.click(f'#k-{["harbour","lemon","light"][t]}');await p.wait_for_function(READY);await p.click('#start');await p.evaluate('G.auto=true');await p.wait_for_timeout(5000);print('fps',t,await p.evaluate('''async()=>{const a=[];let l=performance.now();for(let i=0;i<300;i++){await new Promise(requestAnimationFrame);const n=performance.now();a.push(n-l);l=n}a.sort((x,y)=>x-y);const I=dbg.R.info.render;return [(1000/(a.reduce((x,y)=>x+y)/300)).toFixed(1),'worst5% '+a[285].toFixed(1)+'ms','calls '+I.calls,'tris '+I.triangles,'px '+dbg.R.getPixelRatio().toFixed(2)]}'''));await p.close()
        await b.close()
asyncio.run(main())
