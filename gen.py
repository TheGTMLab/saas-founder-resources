import csv,json
REPO="https://github.com/TheGTMLab/saas-founder-resources"
R=[l.split("|") for l in """Funding & Grants|America's Seed Fund (SBIR/STTR)|www.sbir.gov|Federal non-dilutive grants; Phase I up to ~$275K|
Funding & Grants|Non-Dilutive Funding Sources (Finta)|finta.ai/blog/non-dilutive-funding-sources-for-startups|Program comparison table|
Funding & Grants|80+ Non-Dilutive Funding Sources|www.thesuperconnector.club/blog/80-non-dilutive-funding-sources-for-startups-2026-complete-guide/|SBIR/STTR by agency and more|
Funding & Grants|TheIncubatorPro - US grants & fellowships|theincubatorpro.com/grants/united-states/|25 US programmes|
Funding & Grants|BusinessChain - Grants for startups|businesschain.us/funds/type/grant|114 programmes, open/closed status|
Accelerators & Communities|Y Combinator|www.ycombinator.com|3-month program, twice a year|
Accelerators & Communities|Techstars|www.techstars.com|Pre-seed investment + mentorship|
Accelerators & Communities|Top 78 SaaS Accelerators & Incubators|www.failory.com/startups/saas-accelerators-incubators|SaaS-specific list|
Accelerators & Communities|Top 30 US Accelerators (Appwrite)|appwrite.io/blog/post/top-startup-accelerators-usa|Includes Forum Ventures (B2B SaaS only)|
Accelerators & Communities|SaaStr|www.saastr.com|SaaS community, events, playbooks|
Accelerators & Communities|Indie Hackers|www.indiehackers.com|Founder community|
Investors|OpenVC|www.openvc.app|Free; 20,000+ investors, filter by stage/sector|
Investors|OpenVC early-stage investor lists|www.openvc.app/investor-lists/early-stage|Curated early-stage lists|
Investors|Startup Project Investor Database|startupproject.org/resources/investor-database/|445 active investors, free CSV|
Investors|Colaeb Investor List|collaborateandelevate.com/investors|3,400+ firms/angel networks, free|
Investors|StartupDB|startupdb.com/|Free investor/startup database|
Investors|Ramp Pre-Seed VC & Angel list|ramp.com/vc-database/preseed-vc-angel-list|Free downloadable list|
Investors|Angel Club resources|www.angelclub.com/resources|18,874 entries, 80+ countries|
Investors|Free investor databases roundup|privateequitylist.com/intelligence/free-investor-database|Compares OpenVC, Visible, vcsheet, Signal|
Investors|Best investor databases for seed (Zalarma)|www.zalarma.com/guides/best-investor-databases-seed-round/|Signal by NFX, OpenVC, Foundersuite compared|
Fundraising & SAFEs|YC SAFE (official forms)|www.ycombinator.com/safe|Post-money SAFE variants and user guide|
Fundraising & SAFEs|YC Documents|www.ycombinator.com/documents|Source of official forms|
Fundraising & SAFEs|OpenAgreements - YC Post-Money SAFE|openagreements.org/templates/yc-safe-valuation-cap|Free DOCX template|
Fundraising & SAFEs|NVCA Model Legal Documents|nvca.org/model-legal-documents/|Term sheet & financing docs|
Fundraising & SAFEs|Cooley GO|www.cooleygo.com|Free startup legal/fundraising guides|
Fundraising & SAFEs|Foundersuite|www.foundersuite.com|Investor CRM and fundraising tools|
Cap Table & Valuation|Founderpath SaaS Valuation Calculator|founderpath.com/free-tools/saas-valuation-calculator|ARR, growth, NRR, gross margin|
Cap Table & Valuation|Founderpath Free Tools (43 calculators)|founderpath.com/free-tools|Equity dilution, runway, CAC, NRR, salaries|
Cap Table & Valuation|RevenueBug tools|revenuebug.com/tools|Valuation range, MRR/ARR, runway|
Cap Table & Valuation|foundercalc.app|foundercalc.app/|48 free calculators|
Cap Table & Valuation|FounderCalc (foundercalc.dev)|foundercalc.dev/tools/|105 tools incl. burn by department|
Cap Table & Valuation|Carta (cap tables)|carta.com|Cap table management|
Cap Table & Valuation|Pulley (cap tables)|pulley.com|Cap table management|
Pitch Decks|Pitches AI - 20 real startup decks|pitches.ai/templates|Dropbox, Buffer, Intercom, Mixpanel, Front, Moz|
Pitch Decks|SendVC free templates|www.sendvc.app/pitch-deck-templates|Pre-seed, seed B2B SaaS (email required)|
Pitch Decks|SeedAngels filled-in SaaS example|seedangels.ai/pitch-deck-templates/saas-startup|Full SaaS example, free PDF|
Pitch Decks|JustHunt templates|justhunt.co/pitch-deck-templates|Pre-seed, seed, SaaS|
Pitch Decks|Workspace Templates SaaS deck|workspacetemplates.com/templates/saas-pitch-deck-slides/|12 slides, Google Slides|
Pitch Decks|Apollo's Templates|www.apollostemplates.com/presentations/pitch-deck/|10-slide B2B SaaS deck|
GTM & Sales Metrics|STAOS free sales tools (24)|www.scalewithstaos.com/tools|Velocity, win rate, CAC, LTV, ramp, capacity|
GTM & Sales Metrics|Airspeed free revenue-team tools|www.goairspeed.com/academy/tools|Capacity planner, rep ramp calculator|
GTM & Sales Metrics|LemCoach sales tools|lemcoach.com/tools|Commission, quota, capacity, CAC|
GTM & Sales Metrics|Anvil CRM free tools|anvilcrm.com/tools|Quota, capacity, ramp, CAC payback, LTV|
GTM & Sales Metrics|Optimetrics Hub|optimetricshub.com/|LTV:CAC, quick ratio, MRR/ARR, runway|
GTM & Sales Metrics|Lenny's Newsletter|www.lennysnewsletter.com|Growth/GTM essays|
Lead Gen & ICP|Customer Blueprint (Secora)|secora.gumroad.com/l/jqyocy|Top 5 customer profiles, buying triggers, deal size, outreach checkup|F
Lead Gen & ICP|ICP for B2B SaaS: 6-step guide|piquiyo.com/blog/ideal-customer-profile-b2b-saas/|ICP vs persona, 3 examples|
Lead Gen & ICP|5 steps to building a SaaS ICP|www.marketinggraham.com/5-steps-saas-icp/|Inclusion/exclusion criteria, TAM check|
Lead Gen & ICP|How to build an ICP (Surfe)|www.surfe.com/blog/ideal-customer-profile|Turn ICP into a live target list|
Lead Gen & ICP|Complete ICP guide (Revenue Thesis)|therevenuethesis.com/guides/ideal-customer-profile|Retained/expanding customers, scoring tiers|
Lead Gen & ICP|ICP from customer behavior (Common Room)|www.commonroom.io/blog/how-to-build-an-ideal-customer-profile-from-your-best-customers-behavior/|Behavioral + firmographic signals|
Lead Gen & ICP|ICP template for B2B SaaS (Only-B2B)|www.only-b2b.com/blog/ideal-customer-profile-template-b2b-saas/|Structured template|
Lead Gen & ICP|Free sales prospecting tools (Prospeo)|prospeo.io/s/free-sales-prospecting-tools|$0 stack: Prospeo + Apollo + HubSpot CRM (vendor page)|
Lead Gen & ICP|15 free prospecting tools (Evaboot)|evaboot.com/blog/free-sales-prospecting-tools|Apollo, Hunter, LeadIQ, Lemlist (vendor page)|
Lead Gen & ICP|Build a B2B lead list for free|marketbetter.ai/blog/how-to-build-b2b-lead-list-free/|Free-tier limits for Apollo, Hunter, Clay|
Lead Gen & ICP|Free B2B contact databases (Prospeo)|prospeo.io/s/b2b-contact-database-free|8 free tiers compared (vendor page)|
Lead Gen & ICP|Free lead gen tools for bootstrappers (Kondo)|www.trykondo.com/blog/b2b-lead-generation-tools-startups|Sheets + LinkedIn manual stack|
Lead Gen & ICP|B2B lead scoring guide (Enginy)|www.enginy.ai/blog/b2b-lead-scoring|7-step model build|
Lead Gen & ICP|What is lead scoring (Ortto)|ortto.com/learn/what-is-lead-scoring/|Fit vs intent, decay, handoff|
Lead Gen & ICP|Lead scoring for B2B SaaS|saas-marketing.net/guides/lead-scoring-model-saas/|Weights from win rates, backtesting|
Lead Gen & ICP|Lead scoring in HubSpot (RevPartners)|blog.revpartners.io/en/revops-articles/saas-lead-scoring|HubSpot setup|""".strip().split("\n")]
D=[dict(category=a,name=b,url="https://"+c,notes=d,status={"F":"featured"}.get(e,"verified")) for a,b,c,d,e in R]
w=csv.DictWriter(open("resources.csv","w",newline=""),list(D[0]));w.writeheader();w.writerows(D)
m=["# SaaS Founder & Sales Leader Resource Hub\n[Download CSV](resources.csv)\n","> ⭐ If this saved you time, [star the repo](%s)!\n"%REPO];g=""
for x in D:
    if x["category"]!=g:g=x["category"];m.append("\n## "+g+"\n")
    m.append("- "+("⭐ **[%s](%s)**"%(x["name"],x["url"]) if x["status"]=="featured" else "[%s](%s)"%(x["name"],x["url"]))+" - "+x["notes"])
m.append("\n---\nFound this useful? [⭐ Star the repo](%s) so other founders can find it."%REPO)
open("README.md","w").write("\n".join(m))
H=r"""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>SaaS Resource Hub</title>
<style>body{font-family:system-ui;max-width:860px;margin:2rem auto;padding:0 1rem}input{width:100%;padding:.6rem}a.b{background:#111;color:#fff;padding:.5rem 1rem;border-radius:6px;text-decoration:none}li{margin:.4rem 0}li.f{background:#fff8d6;border:2px solid #f5b800;border-radius:8px;padding:.5rem;list-style:none}
.sl{margin:1rem 0;padding:.8rem;border:1px dashed #f5b800;border-radius:8px;text-align:center}.sb{display:inline-block;background:#f5b800;color:#111;padding:.4rem 1rem;border-radius:20px;text-decoration:none;font-weight:600;margin-left:.5rem}
#t{position:fixed;left:50%;bottom:20px;transform:translateX(-50%);background:#111;color:#fff;padding:.8rem 1rem;border-radius:12px;display:none;max-width:92vw}#t button{background:none;border:0;color:#aaa;cursor:pointer;margin-left:.5rem}</style>
<h1>SaaS Founder & Sales Leader Resource Hub</h1>
<a class=b href=resources.csv download>Download CSV</a>
<a class=b href="__REPO__" target=_blank>⭐ Star the repo</a>
<p>If this saved you time, star the repo.</p>
<input id=q placeholder=Search>
<div id=o></div>
<div id=t></div>
<script>
const D=__DATA__;
const REPO="__REPO__";
const SL='<div class=sl>Found this useful? A star helps other founders '
  +'find it.<a class=sb href="'+REPO+'" target=_blank rel=noopener>'
  +'⭐ Star on GitHub</a></div>';
function row(x){
  const f=x.status=="featured";
  return "<li class='"+(f?"f":"")+"'>"+(f?"⭐ ":"")
    +"<a href='"+x.url+"' target=_blank>"+x.name+"</a> - "
    +x.notes+"</li>";
}
function r(f){
  let g={};
  D.filter(x=>(x.name+x.notes+x.category).toLowerCase().includes(f))
   .forEach(x=>(g[x.category]=g[x.category]||[]).push(x));
  o.innerHTML=Object.entries(g).map(([c,a])=>
    "<h2>"+c+"</h2><ul>"+a.map(row).join("")+"</ul>"+SL).join("");
}
q.oninput=e=>r(e.target.value.toLowerCase());
r("");
function prompt2(){
  t.innerHTML='Finding this helpful? <a class=sb href="'+REPO
    +'" target=_blank rel=noopener>⭐ Star the repo</a>'
    +'<button id=x>Dismiss</button>';
  t.style.display="block";
  x.onclick=()=>{t.style.display="none"};
  setTimeout(()=>{t.style.display="none"},15000);
}
o.addEventListener("click",e=>{
  const a=e.target.closest("li a");
  if(!a)return;
  let n=+(localStorage.getItem("clicks")||0)+1;
  localStorage.setItem("clicks",n);
  if(n>=3&&!localStorage.getItem("starprompt")){
    localStorage.setItem("starprompt","1");
    prompt2();
  }
});
</script>"""
H=H.replace("__DATA__",json.dumps(D))
H=H.replace("__REPO__",REPO)
open("index.html","w").write(H)
