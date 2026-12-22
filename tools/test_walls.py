"""Drives nose first into both walls at several angles, holds the throttle and times each recovery.

python tools/test_walls.py
"""
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright
PAGE=Path(__file__).resolve().parent.parent/'index.html'
HOOK="window.G=G;window.dbg={T:()=>T,tick,place};"
async def go():
    s=PAGE.read_text(encoding='utf-8');k="size();G.track=";s=s.replace(k,HOOK+k)
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=["--use-angle=d3d11","--enable-gpu","--ignore-gpu-blocklist"]);p=await b.new_page(viewport={'width':640,'height':360})
        async def fx(r):await r.fulfill(body=s,content_type='text/html')
        await p.route('http://game.test/**',fx);await p.goto('http://game.test/');R="document.getElementById('wait').classList.contains('off')";await p.wait_for_function("window.G&&"+R);await p.click('#m-time');await p.wait_for_function(R);await p.click('#start')
        print('wall recovery',await p.evaluate('''()=>{window.requestAnimationFrame=()=>0;const T=dbg.T(),me=G.me,q={};while(G.cd>0)dbg.tick(1/90);dispatchEvent(new KeyboardEvent('keydown',{code:'ArrowUp'}));const out=[];
         for(const s of[300,620,1000])for(const a of[-3.1,-2.2,-1.57,-.8,.8,1.57,2.2,3.1])for(const u of[-7,7]){dbg.place(me,s,u);me.h+=a;me.v=30;let n=0,ok=0;while(n<90*15){dbg.tick(1/90);n++;T.at(me.s,0,q);const r=Math.abs(Math.atan2(Math.sin(me.h-q.h),Math.cos(me.h-q.h)));ok=(r<.6&&me.v>15)?ok+1:0;if(ok>20)break}out.push(+(n/90).toFixed(1))}return {runs:out.length,slowest:Math.max(...out),average:+(out.reduce((a,b)=>a+b)/out.length).toFixed(1)}}'''));await b.close()
asyncio.run(go())
