from pathlib import Path
p=Path('az_drive/app/src/main/assets/index.html')
s=p.read_text(encoding='utf-8')
css='''
/* AZ Drive approved visual correction */
#bgi{z-index:0!important;pointer-events:none}#app>.card,#app>.rail,#app>.dock{position:relative;z-index:1}#app{--op:.36;isolation:isolate}
.card,.rail,.dock{background:linear-gradient(145deg,rgba(var(--gc),calc(var(--op) + .06)),rgba(var(--gc),calc(var(--op) - .10)))!important;backdrop-filter:blur(5px)!important;-webkit-backdrop-filter:blur(5px)!important;box-shadow:inset 0 1px 0 rgba(210,240,255,.16),0 .45rem 1.2rem rgba(0,0,0,.18)!important}
.clock{display:grid!important;grid-template-columns:minmax(0,1fr) auto!important;grid-template-rows:minmax(0,1fr) auto!important;align-items:center!important;justify-items:center!important;gap:.35rem .8rem!important;direction:ltr!important;padding:1rem 1.15rem!important}
.clock #dig{grid-column:1!important;grid-row:1!important;justify-self:center!important;align-self:end!important;text-align:center!important;font-size:clamp(2.8rem,5.2vw,5.2rem)!important;white-space:nowrap}
.clock .date{grid-column:1!important;grid-row:2!important;flex:none!important;width:100%!important;text-align:center!important;align-self:start!important;direction:rtl!important;line-height:1.35!important}
.clock #ana{grid-column:2!important;grid-row:1/3!important;width:clamp(6.5rem,11vw,10.2rem)!important;height:auto!important;max-width:100%;align-self:center!important}
.prayer{display:grid!important;grid-template-columns:1fr;grid-template-rows:auto auto auto minmax(0,1fr)!important;gap:.35rem!important;padding:.65rem .8rem!important;overflow:hidden!important}
.prayer h3{grid-row:1!important;min-height:3.6rem;display:flex;align-items:flex-start;justify-content:space-between;gap:.4rem;padding:.2rem .35rem .5rem;border-bottom:1px solid rgba(90,190,255,.28);background:linear-gradient(110deg,rgba(8,22,48,.08),rgba(20,80,130,.18)),radial-gradient(ellipse at 50% 100%,rgba(255,178,74,.22),transparent 62%);position:relative}
.prayer h3 .ph-title{display:flex;flex-direction:column;gap:.1rem;z-index:1}.prayer h3 .ph-city{font-size:.75rem;color:var(--mu);font-weight:500}
.prayer .cd{grid-row:2!important;display:flex!important;flex-direction:row!important;align-items:center!important;justify-content:space-between!important;gap:.5rem;padding:.25rem .55rem!important;border-radius:.65rem!important;background:rgba(39,182,255,.10);border:1px solid rgba(39,182,255,.32);text-align:right!important;flex:none!important}
#pday{grid-row:3;height:.36rem;border-radius:1rem;background:rgba(100,175,225,.22);overflow:hidden;margin:.1rem .25rem .25rem}#pday i{display:block;height:100%;width:0;background:linear-gradient(90deg,#16d8e8,#27b6ff);border-radius:inherit}
#pl{grid-row:4!important;display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:repeat(2,minmax(0,1fr));gap:.25rem!important;min-height:0;flex:none!important}
.pr{min-height:0!important;display:grid!important;grid-template-columns:auto 1fr!important;grid-template-rows:auto auto!important;justify-items:center!important;align-content:center!important;gap:.08rem .2rem!important;padding:.15rem!important;border-radius:.55rem!important;font-size:clamp(.7rem,.95vw,.9rem)!important;background:rgba(var(--gc),.25)!important;border:1px solid rgba(100,180,255,.22)!important}
.pr svg,.pr b,.pr span{grid-column:1/3!important}.pr svg{width:1rem!important;height:1rem!important}.pr b{margin:0!important}.pr span{font-size:clamp(.8rem,1.15vw,1rem)!important;font-weight:700}
.pr.nx{background:linear-gradient(120deg,rgba(39,182,255,.92),rgba(0,205,220,.82))!important;border-color:rgba(130,245,255,.9)!important}
.media{display:grid!important;grid-template-columns:clamp(5.2rem,8vw,7.3rem) minmax(0,1fr)!important;grid-template-rows:minmax(0,1fr) auto auto!important;gap:.45rem .8rem!important;align-items:center!important;padding:.8rem!important}
.media .mt{grid-column:1!important;grid-row:1/4!important;display:flex!important;flex-direction:column!important;align-items:stretch!important;justify-content:center!important;gap:.4rem!important;min-width:0}.media .art{width:100%!important;height:auto!important;aspect-ratio:1!important}
.media .mi{min-width:0!important;text-align:center!important}.media #mtt{grid-column:2!important;grid-row:1!important;min-width:0!important;max-height:2.8em!important;overflow:hidden!important;font-size:clamp(.95rem,1.4vw,1.3rem)!important;font-weight:700!important;text-align:right!important}
.media #mperm{grid-column:2!important;grid-row:1!important;justify-self:center!important;max-width:100%;font-size:.7rem!important}.media .tm{grid-column:2!important;grid-row:2!important;width:100%!important}.media .ctl{grid-column:2!important;grid-row:3!important;width:100%!important;opacity:1!important;gap:.25rem!important}.media .ctl .p{width:2.6rem!important;height:2.6rem!important;flex:none}
.weather .stats>div{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:.12rem;min-width:0}.weather .stats svg{width:1.45rem;height:1.45rem;stroke-width:2.2}.weather .stats b{font-size:clamp(.85rem,1.15vw,1.05rem)!important}
'''
if '/* AZ Drive approved visual correction */' not in s: s=s.replace('</style>',css+'\\n</style>',1)
old='<section class="card prayer"><h3>مواقيت الصلاة – <span id="pcity">الرياض</span></h3><div id="pl"></div>\\n  <div class="cd"><small><svg class="i" style="width:1.2rem;height:1.2rem;vertical-align:middle;color:var(--a)"><use href="#mosque"/></svg> <span id="cn">الصلاة القادمة</span></small><b id="cc">--:--:--</b></div></section>'
new='<section class="card prayer"><h3><span class="ph-title">مواقيت الصلاة<span class="ph-city" id="pcity">الرياض</span></span><span id="hdp" class="ph-city"></span></h3><div class="cd"><small><svg class="i" style="width:1.1rem;height:1.1rem;vertical-align:middle;color:var(--a)"><use href="#mosque"/></svg> <span id="cn">الصلاة القادمة</span></small><b id="cc">--:--:--</b></div><div id="pday"><i></i></div><div id="pl"></div></section>'
if old in s: s=s.replace(old,new,1)
elif 'id="pday"' not in s: raise SystemExit('Prayer markup did not match')
old_fn="function drawP0(){const L=$('#pl');L.innerHTML='';L.style.cssText='display:flex;flex-direction:column;gap:.25rem;flex:6';"
new_fn="function drawP0(){const L=$('#pl');L.innerHTML='';"
if old_fn in s: s=s.replace(old_fn,new_fn,1)
anchor="document.querySelectorAll('.pr').forEach(r=>{r.classList.toggle('nx',r.dataset.e==PN[w][0]);r.querySelector('use').setAttribute('href',r.classList.contains('nx')?'#bell':r.dataset.ic)});"
progress="const ps0=P.t.Fajr.split(':').map(Number),ps1=P.t.Isha.split(':').map(Number),pstart=ps0[0]*3600+ps0[1]*60,pend=ps1[0]*3600+ps1[1]*60,pbar=$('#pday i');if(pbar)pbar.style.width=(Math.max(0,Math.min(1,(now-pstart)/(pend-pstart||1)))*100)+'%';"
if anchor in s and progress not in s: s=s.replace(anchor,anchor+'\\n '+progress,1)
s=s.replace("const D={mode:'auto',a:'#27b6ff',op:70,gl:50};","const D={mode:'auto',a:'#27b6ff',op:36,gl:28};",1)
p.write_text(s,encoding='utf-8')
print('Applied approved visual corrections')