import csv,json,os
MISSION={"Funding & Grants":"Fuel","Accelerators & Communities":"Crew","Investors":"Mission Control","Fundraising & SAFEs":"Launch Docs","Cap Table & Valuation":"Trajectory","Pitch Decks":"Briefing","GTM & Sales Metrics":"Telemetry","Lead Gen & ICP":"Target Lock"}
cats={}
for r in csv.DictReader(open("resources.csv",encoding="utf-8")):
    c=cats.setdefault(r["category"],[])
    n=r["notes"]
    fl=[f for f in ("vendor page","email required") if f in n]
    c.append({"name":r["name"],"desc":n,"url":r["url"],"star":r["status"]=="featured","flags":fl})
data=[{"id":i+1,"title":t,"mission":MISSION.get(t,t),"items":it} for i,(t,it) in enumerate(cats.items())]
total=sum(len(c["items"]) for c in data)
os.makedirs("site",exist_ok=True)
open("site/resources.js","w",encoding="utf-8").write("const RESOURCES = "+json.dumps(data,indent=1,ensure_ascii=False)+";\n")
html=r"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Mission Kit — SaaS Founder Resource Hub</title>
<style>
:root{--bg:#070b16;--ink:#ece8df;--mute:#8d93a6;--acc:#f0a35e;--line:#1f2740}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(1200px 700px at 50% -10%,#14203f 0,var(--bg) 60%);color:var(--ink);font:16px/1.5 ui-sans-serif,system-ui,sans-serif;min-height:100vh;overflow-x:hidden}
#stars{position:fixed;inset:0;z-index:0;pointer-events:none}
main{position:relative;z-index:1;max-width:1000px;margin:0 auto;padding:56px 20px 80px}
.mono{font-family:ui-monospace,Menlo,monospace;letter-spacing:.22em;text-transform:uppercase;font-size:11px;color:var(--mute)}
h1{font-weight:300;font-size:clamp(32px,6vw,56px);margin:10px 0 6px;letter-spacing:.02em}
.sub{color:var(--mute);max-width:520px}
.ring{display:flex;align-items:center;gap:14px;margin:28px 0 36px}
.ring svg{width:54px;height:54px;transform:rotate(-90deg)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:20px}
.cap{position:relative;aspect-ratio:3/4;border:1px solid var(--line);border-radius:110px 110px 18px 18px;background:linear-gradient(160deg,#121a33,#0a0f20);cursor:pointer;padding:96px 18px 18px;text-align:center;transition:transform .6s cubic-bezier(.2,.7,.2,1),border-color .6s;display:flex;flex-direction:column;align-items:center;justify-content:flex-start}
.cap:hover,.cap:focus-visible{transform:translateY(-8px);border-color:var(--acc);outline:none}
.cap .win{position:absolute;top:26px;width:54px;height:54px;border-radius:50%;border:1px solid var(--acc);box-shadow:inset 0 0 18px #f0a35e33}
.cap h3{font-weight:400;margin:6px 0 4px;font-size:20px}.cap p{margin:0;color:var(--mute);font-size:13px}
.cap .prog{margin-top:auto;width:60%;height:2px;background:var(--line)}.cap .prog i{display:block;height:100%;background:var(--acc);width:0;transition:width 1s}
#ov{position:fixed;inset:0;z-index:5;background:#050810ee;backdrop-filter:blur(6px);display:none;overflow:auto;padding:30px 20px 80px}
#ov.on{display:block}
.close{position:fixed;top:16px;right:20px;background:none;border:1px solid var(--line);color:var(--ink);border-radius:20px;padding:6px 14px;cursor:pointer}
.wrap{max-width:760px;margin:40px auto}
.seal{position:relative;height:64px;border:1px solid var(--acc);border-radius:32px;overflow:hidden;touch-action:none;cursor:grab;background:#0d1530;user-select:none}
.seal .fill{position:absolute;inset:0;width:0;background:linear-gradient(90deg,#f0a35e44,#f0a35e11)}
.seal .knob{position:absolute;top:8px;left:8px;width:48px;height:48px;border-radius:50%;background:var(--acc);display:grid;place-items:center;color:#07101f;font-size:20px}
.seal span{position:absolute;inset:0;display:grid;place-items:center;color:var(--mute);font-size:12px;letter-spacing:.2em;text-transform:uppercase;pointer-events:none}
.list{display:none;margin-top:26px;gap:12px;flex-direction:column}.list.on{display:flex}
.card{border:1px solid var(--line);border-radius:14px;padding:14px 18px;background:#0c1226;opacity:0;transform:translateY(18px);animation:in .7s cubic-bezier(.2,.7,.2,1) forwards;display:block;color:inherit;text-decoration:none}
a.card:hover{border-color:var(--acc)}
.card b{font-weight:500}.card small{display:block;color:var(--mute)}
.tag{display:inline-block;font-size:10px;letter-spacing:.14em;text-transform:uppercase;border:1px solid var(--line);color:var(--mute);border-radius:10px;padding:1px 8px;margin:6px 6px 0 0}
.star{color:var(--acc)}
@keyframes in{to{opacity:1;transform:none}}
@media(prefers-reduced-motion:reduce){*{animation-duration:.01s!important;transition:none!important}}
footer{margin-top:60px;text-align:center}
.starline{margin-top:10px;padding:18px;border:1px dashed var(--acc);border-radius:14px;text-align:center;opacity:0;animation:in .7s forwards}
.starbtn{display:inline-block;margin-top:10px;background:var(--acc);color:#07101f;padding:8px 18px;border-radius:20px;text-decoration:none;font-weight:600;font-size:14px}
.starbtn:hover{filter:brightness(1.1)}
#toast{position:fixed;left:50%;bottom:24px;transform:translate(-50%,30px);opacity:0;z-index:9;background:#0d1530;border:1px solid var(--acc);border-radius:16px;padding:14px 18px;max-width:92vw;text-align:center;transition:.6s;pointer-events:none}
#toast.on{opacity:1;transform:translate(-50%,0);pointer-events:auto}
#toast button{background:none;border:0;color:var(--mute);cursor:pointer;margin-left:8px;font-size:13px}
</style></head><body><canvas id="stars"></canvas>
<main>
<div class="mono">Mission Kit · __TOTAL__ free resources</div>
<h1>SaaS Founder &amp; Sales Leader<br>Resource Hub</h1>
<p class="sub">Eight sealed capsules. Breathe. Open one at a time.</p>
<div class="ring"><svg viewBox="0 0 54 54"><circle cx="27" cy="27" r="22" fill="none" stroke="#1f2740" stroke-width="2"/><circle id="rc" cx="27" cy="27" r="22" fill="none" stroke="#f0a35e" stroke-width="2" stroke-dasharray="138.2" stroke-dashoffset="138.2" stroke-linecap="round" style="transition:stroke-dashoffset 1s"/></svg><div><div class="mono">Flight log</div><div id="rt">0 of __TOTAL__ collected</div></div></div>
<div class="grid" id="grid"></div>
<footer><div class="mono">Keep going. One capsule at a time.</div><a class="starbtn" href="https://github.com/TheGTMLab/saas-founder-resources" target="_blank" rel="noopener">★ Star this repo on GitHub</a></footer>
</main>
<div id="ov"><button class="close" id="cl">Close</button><div class="wrap"><div class="mono" id="ovk"></div><h1 id="ovt" style="font-size:36px"></h1>
<div class="seal" id="seal"><div class="fill"></div><div class="knob">›</div><span>Drag to break the seal</span></div><div class="list" id="list"></div></div></div>
<div id="toast"></div>
<script src="resources.js"></script>
<script>
const TOTAL=RESOURCES.reduce((a,c)=>a+c.items.length,0);
let opened=JSON.parse(localStorage.getItem('mk_opened')||'[]');
const $=id=>document.getElementById(id);
function refresh(){let n=0;RESOURCES.forEach(c=>{if(opened.includes(c.id))n+=c.items.length;const p=document.querySelector('[data-p="'+c.id+'"]');if(p)p.style.width=opened.includes(c.id)?'100%':'0'});
$('rt').textContent=n+' of '+TOTAL+' collected';$('rc').style.strokeDashoffset=138.2*(1-n/TOTAL)}
RESOURCES.forEach(c=>{const d=document.createElement('div');d.className='cap';d.tabIndex=0;d.setAttribute('role','button');
d.innerHTML='<div class="win"></div><div class="mono">Capsule '+String(c.id).padStart(2,'0')+'</div><h3>'+c.mission+'</h3><p>'+c.title+'<br>'+c.items.length+' resources</p><div class="prog"><i data-p="'+c.id+'"></i></div>';
d.onclick=()=>openCap(c);d.onkeydown=e=>{if(e.key==='Enter'||e.key===' ')openCap(c)};$('grid').appendChild(d)});
const esc=s=>s.replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]));
const REPO='https://github.com/TheGTMLab/saas-founder-resources';
function starLine(){const d=document.createElement('div');d.className='starline';d.style.animationDelay='0.2s';
d.innerHTML='Found this useful? A star helps other founders find it.<br><a class="starbtn" href="'+REPO+'" target="_blank" rel="noopener">★ Star on GitHub</a>';return d}
function toast(){if(localStorage.getItem('mk_starprompt'))return;localStorage.setItem('mk_starprompt','1');const t=$('toast');
t.innerHTML='You have opened '+opened.length+' capsules. If this is helping, <a class="starbtn" style="margin:0 0 0 8px" href="'+REPO+'" target="_blank" rel="noopener">★ Star the repo</a><button id="tx">Dismiss</button>';
setTimeout(()=>t.classList.add('on'),1500);$('tx').onclick=()=>t.classList.remove('on');setTimeout(()=>t.classList.remove('on'),15000)}
function reveal(c){$('seal').style.display='none';const l=$('list');l.innerHTML='';l.classList.add('on');
c.items.forEach((it,i)=>{const e=document.createElement(it.url?'a':'div');e.className='card';if(it.url){e.href=it.url;e.target='_blank';e.rel='noopener'}
e.style.animationDelay=(i*90)+'ms';e.innerHTML='<b>'+(it.star?'<span class="star">★ </span>':'')+esc(it.name)+'</b><small>'+esc(it.desc)+'</small>'+it.flags.map(f=>'<span class="tag">'+f+'</span>').join('');l.appendChild(e)});l.appendChild(starLine());
if(!opened.includes(c.id)){opened.push(c.id);localStorage.setItem('mk_opened',JSON.stringify(opened));refresh();if(opened.length>=3)toast()}}
function openCap(c){$('ov').classList.add('on');$('ovk').textContent='Capsule '+String(c.id).padStart(2,'0')+' · '+c.title;$('ovt').textContent=c.mission;
const s=$('seal'),k=s.querySelector('.knob'),f=s.querySelector('.fill'),l=$('list');l.classList.remove('on');l.innerHTML='';
if(opened.includes(c.id)){reveal(c);return}
s.style.display='block';k.style.left='8px';f.style.width='0';let drag=false,x0=0;
const max=()=>s.clientWidth-56;
k.onpointerdown=e=>{drag=true;x0=e.clientX;k.setPointerCapture(e.pointerId)};
k.onpointermove=e=>{if(!drag)return;const x=Math.max(0,Math.min(max(),e.clientX-x0));k.style.left=(8+x)+'px';f.style.width=(x+56)+'px'};
k.onpointerup=e=>{drag=false;if(parseFloat(k.style.left)-8>max()*.85)reveal(c);else{k.style.left='8px';f.style.width='0'}};
s.onclick=e=>{if(e.target===s||e.target===f)reveal(c)}}
$('cl').onclick=()=>$('ov').classList.remove('on');document.onkeydown=e=>{if(e.key==='Escape')$('ov').classList.remove('on')};
refresh();
const cv=$('stars'),g=cv.getContext('2d');let S=[];
function rs(){cv.width=innerWidth;cv.height=innerHeight;S=Array.from({length:90},()=>({x:Math.random()*cv.width,y:Math.random()*cv.height,r:Math.random()*1.2+.2,v:Math.random()*.08+.02}))}
rs();addEventListener('resize',rs);
(function t(){g.clearRect(0,0,cv.width,cv.height);g.fillStyle='#ece8df88';S.forEach(s=>{s.y=(s.y+s.v)%cv.height;g.beginPath();g.arc(s.x,s.y,s.r,0,7);g.fill()});if(!matchMedia('(prefers-reduced-motion:reduce)').matches)requestAnimationFrame(t)})();
</script></body></html>"""
html=html.replace("__TOTAL__",str(total))
open("site/index.html","w",encoding="utf-8").write(html)
print("capsules:",len(data),"resources:",total)
