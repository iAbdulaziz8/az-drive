from pathlib import Path
import re
p=Path("az_drive/app/src/main/assets/index.html")
s=p.read_text(encoding="utf-8")
a=s.index('<div id="wcmp">');b=s.index('</svg></div>\n  <h3>',a)+len('</svg></div>')
new=r'''<div id="wcmp">
<div id="cmphead"><span id="cmpcity">الرياض</span><small id="cmpupdated">آخر تحديث --:--</small></div><div id="cmt" hidden></div>
<div id="cmpwind" class="cmp-panel"><b>الرياح</b><strong id="cmpwinddir">--</strong><span id="cmpwindspeed">-- كم/س</span><small id="cmpwindgust">الهبات -- كم/س</small></div>
<svg id="cmd" viewBox="-100 -100 200 200" role="img" aria-label="بوصلة اتجاه السيارة والرياح والقبلة"><g id="dial"><circle r="92" fill="rgba(var(--gc),.5)" stroke="var(--bd)" stroke-width="3"/><g id="ticks" stroke="var(--mu)" stroke-width="2"></g><text y="-72" text-anchor="middle" font-size="16" font-weight="700" fill="var(--tx)">N</text><text x="72" y="6" text-anchor="middle" font-size="14" fill="var(--mu)">E</text><text y="84" text-anchor="middle" font-size="14" fill="var(--mu)">S</text><text x="-72" y="6" text-anchor="middle" font-size="14" fill="var(--mu)">W</text></g>
<g id="gq"><path d="M0 -92 L8 -75 L0 -61 L-8 -75z" fill="#2ecc71" stroke="#fff" stroke-width="1.5"/><path d="M0 -61 L0 -18" stroke="#2ecc71" stroke-width="3" stroke-dasharray="4 4"/></g>
<g id="gw"><path d="M0 -42 L10 -64 L3.5 -64 L3.5 -88 L-3.5 -88 L-3.5 -64 L-10 -64z" fill="#ff9f2e" stroke="#fff" stroke-width="1.2"/></g>
<g id="gc"><path d="M-10 30 L-12 16 L-11 -25 Q-10 -39 -5 -43 L5 -43 Q10 -39 11 -25 L12 16 L10 30 L6 35 L-6 35Z" fill="#2f7bff" stroke="#d9f1ff" stroke-width="2.5" stroke-linejoin="round"/><path d="M-8 -18 Q-7 -34 0 -35 Q7 -34 8 -18 L7 7 L-7 7Z" fill="#bfeaff"/><path d="M-8 12 L8 12 L7 27 L-7 27Z" fill="#143c78"/><path d="M-8 -24 L-14 -16 L-12 -7 L-8 -10 M8 -24 L14 -16 L12 -7 L8 -10" fill="#2f7bff" stroke="#d9f1ff" stroke-width="1.5"/></g></svg>
<div id="cmpqibla" class="cmp-panel"><b>القبلة</b><strong id="cmpqibladir">--°</strong><span id="cmpqiblaside">--</span></div>
<div id="cmpfoot"><span><i class="wind-key"></i> سهم الرياح</span><span><i class="car-key"></i> اتجاه السيارة <b id="cmpcarheading">--</b></span><span><i class="qibla-key"></i> سهم القبلة</span></div>
<div id="cmprelative"><span>الرياح بالنسبة للسيارة: <b id="cmpwindrel">--</b></span><span>القبلة بالنسبة للسيارة: <b id="cmpqiblarel">--</b></span></div>
<button id="cmpback" class="wfb cmp-back" aria-label="العودة إلى بطاقة الطقس"><svg viewBox="0 0 24 24" width="22" height="22"><path d="M15 4L7 12l8 8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
</div>'''
s=s[:a]+new+s[b:]
# Keep the weather-card compass toggle (wflip); it opens the compass face.
old='#wcmp{position:absolute;inset:3rem .8rem .6rem;display:none;gap:.6rem;align-items:center;direction:rtl;z-index:3}.weather[data-face=cmp]>*:not(#wcmp):not(#wflip){visibility:hidden}.weather[data-face=cmp] #wcmp{display:flex}\n#cmt{flex:1;min-width:0;font-size:.82rem;line-height:1.35}#cmt div{display:flex;gap:.35rem;margin-bottom:.45rem}#cmt i{flex:none;width:.7rem;height:.7rem;border-radius:50%;margin-top:.3rem}#cmt small{display:block;color:var(--mu);font-size:.72rem}\n#cmd{flex:none;width:12.2rem;height:12.2rem}#dial,#gq,#gw{transition:transform .5s ease-out}'
css='''.weather h3 #wflip{position:static!important;left:auto!important;top:auto!important;transform:none!important;margin:0 .35rem;flex:none;visibility:visible!important;opacity:1!important;z-index:6;width:2.6rem;height:2.6rem;border-radius:50%;border:2px solid #27b6ff;background:rgba(39,182,255,.22);color:#27b6ff;display:grid!important;place-items:center;box-shadow:0 0 10px rgba(39,182,255,.35)}\n#wcmp{position:absolute;inset:.45rem .6rem .5rem;display:none;grid-template-columns:minmax(0,1fr) minmax(0,1.18fr) minmax(0,1fr);grid-template-rows:auto minmax(0,1fr) auto auto;grid-template-areas:"head head head" "wind dial qibla" "foot foot foot" "relative relative relative";gap:.35rem;align-items:center;direction:ltr;z-index:3}.weather[data-face=cmp]>*:not(#wcmp){visibility:hidden}.weather[data-face=cmp] #wcmp{display:grid}
#cmphead{grid-area:head;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:.08rem;direction:rtl;padding:.05rem 2.8rem}#cmpcity{font-size:calc(1.15rem*var(--k,1));font-weight:800;color:var(--tx)}#cmpupdated{font-size:calc(.68rem*var(--k,1));color:var(--mu)}
.cmp-panel{min-width:0;min-height:0;height:100%;border:1px solid var(--bd);border-radius:.85rem;background:rgba(var(--gc),.48);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:.2rem;padding:.35rem .25rem;direction:rtl;text-align:center;overflow:hidden}.cmp-panel b{font-size:calc(.9rem*var(--k,1));color:var(--tx)}.cmp-panel strong{font-size:calc(1rem*var(--k,1));font-weight:800;color:var(--tx);line-height:1.2}.cmp-panel span{font-size:calc(.76rem*var(--k,1));color:var(--mu)}.cmp-panel small{font-size:calc(.66rem*var(--k,1));color:var(--mu)}#cmpwind{grid-area:wind;border-color:rgba(255,159,46,.65)}#cmpqibla{grid-area:qibla;border-color:rgba(46,204,113,.65)}#cmd{grid-area:dial;width:100%;height:auto;max-height:100%;overflow:visible}#dial,#gq,#gw{transition:transform .18s linear}#gc{filter:drop-shadow(0 0 4px rgba(47,123,255,.65))}
#cmpfoot{grid-area:foot;display:flex;align-items:center;justify-content:space-around;gap:.3rem;border:1px solid var(--bd);border-radius:.75rem;padding:.3rem .35rem;direction:rtl;font-size:calc(.68rem*var(--k,1));color:var(--mu);white-space:nowrap}#cmpfoot span{display:flex;align-items:center;gap:.25rem}#cmpfoot i{display:inline-block;width:.55rem;height:.55rem;border-radius:50%}.wind-key{background:#ff9f2e}.car-key{background:#2f7bff}.qibla-key{background:#2ecc71}#cmpcarheading{color:var(--tx)}
#cmprelative{grid-area:relative;display:flex;justify-content:space-around;gap:.4rem;direction:rtl;font-size:calc(.68rem*var(--k,1));color:var(--mu);white-space:nowrap}#cmprelative b{color:var(--tx)}.cmp-back{position:absolute;left:.05rem;top:.05rem;width:2rem;height:2rem;border-radius:50%;border:1px solid var(--bd);background:rgba(var(--gc),.75);color:var(--tx);display:grid;place-items:center;z-index:5;padding:0}'''
if old not in s: raise SystemExit("Compass CSS source changed")
s=s.replace(old,css,1)
oldhd="function hdUpd(l){if((l.spd||0)>=2&&l.brg!=null&&!isNaN(l.brg)){HD=HD==null?((l.brg%360)+360)%360:(((HD+.3*angn(l.brg-HD))%360)+360)%360}}"
newhd="function hdUpd(l){if((l.spd||0)>=0.8&&l.brg!=null&&!isNaN(l.brg)){const b=((l.brg%360)+360)%360;HD=HD==null?b:(((HD+.55*angn(b-HD))%360)+360)%360}}"
if oldhd not in s: raise SystemExit("Vehicle heading function changed")
s=s.replace(oldhd,newhd,1)
start=s.index('function cmpDraw(){');end=s.index("$('#wflip').onclick=",start)
fn='''function cmpRelative(a){const r=angn(a),v=Math.abs(r),side=r>0?'يمين':'يسار';if(v<15)return 'أمام السيارة';if(v>165)return 'خلف السيارة';if(v<60)return 'أمامية '+side;if(v>120)return 'خلفية '+side;return 'جانب '+side}
function cmpDraw(){if($('#wcard').dataset.face!='cmp')return;const hd=HD,hasH=hd!=null,H=hasH?hd:0,w=J('az.w',null),c=w&&w.current,L=LOCV||(WLOC&&WLOC());
 $('#cmpcity').textContent=$('#wcity').textContent||'موقعك الحالي';$('#cmpupdated').textContent=$('#up').textContent||'آخر تحديث --:--';
 $('#dial').style.transform='rotate('+unw('dial',-H)+'deg)';$('#cmpcarheading').textContent=hasH?Math.round(H)+'° '+dn(H):'بانتظار حركة السيارة';
 const wi=c&&c.wind_direction_10m!=null,windOn=cmpOn('wind')&&wi;$('#gw').style.display=windOn?'':'none';
 if(windOn){const from=((c.wind_direction_10m%360)+360)%360,rel=angn(from-H);$('#gw').style.transform='rotate('+unw('gw',from-H)+'deg)';$('#cmpwinddir').textContent='من '+dn(from)+' · '+Math.round(from)+'°';$('#cmpwindspeed').textContent=Math.round(c.wind_speed_10m||0)+' كم/س';$('#cmpwindgust').textContent=c.wind_gusts_10m!=null?'الهبات '+Math.round(c.wind_gusts_10m)+' كم/س':'الهبات غير متاحة';$('#cmpwindrel').textContent=hasH?cmpRelative(rel):'بانتظار اتجاه السيارة'}else{$('#cmpwinddir').textContent='غير متاحة';$('#cmpwindspeed').textContent='-- كم/س';$('#cmpwindgust').textContent='';$('#cmpwindrel').textContent='--'}
 const qOk=cmpOn('qibla')&&L;$('#gq').style.display=qOk?'':'none';if(qOk){const q=qiblaBearing(L.lat,L.lng),rel=angn(q-H);$('#gq').style.transform='rotate('+unw('gq',q-H)+'deg)';$('#cmpqibladir').textContent=Math.round(q)+'° '+dn(q);$('#cmpqiblaside').textContent=hasH?cmpRelative(rel):'بانتظار اتجاه السيارة';$('#cmpqiblarel').textContent=hasH?cmpRelative(rel):'بانتظار اتجاه السيارة';$('#cmt').dataset.q=q.toFixed(1)}else{$('#cmpqibladir').textContent='غير متاحة';$('#cmpqiblaside').textContent='';$('#cmpqiblarel').textContent='--'}
 $('#gc').style.display=cmpOn('car')?'':'none';$('#cmpcarheading').style.opacity=cmpOn('car')?'1':'.45';}
'''
s=s[:start]+fn+s[end:]
# The in-compass back button delegates to the original weather-card toggle.
s=s.replace("$('#wflip').onclick=", "$('#cmpback').onclick=()=>$('#wflip').click();\n$('#wflip').onclick=", 1)
for x in ['.weather h3 #wflip{position:static!important','id="wflip"','id="cmpback"','wind_gusts_10m',"setInterval(()=>{if(!document.hidden)loadW()},12e4)",'function cmpRelative(a)',"$('#gq').style.transform","$('#gw').style.transform",'id="cmpwind"','id="cmpqibla"','id="gc"']:
 if x not in s: raise SystemExit('Validation failed: '+x)
p.write_text(s,encoding='utf-8')
print('Compass layout and live heading patch applied.')
