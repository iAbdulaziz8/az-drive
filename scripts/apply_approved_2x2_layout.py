#!/usr/bin/env python3
"""Apply the approved AZ Drive four-card 2x2 dashboard layout."""
from pathlib import Path

HTML = Path("az_drive/app/src/main/assets/index.html")
if not HTML.is_file():
    raise SystemExit(f"Dashboard HTML not found: {HTML}")
s = HTML.read_text(encoding="utf-8")


def once(old: str, new: str, label: str) -> None:
    global s
    count = s.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected exactly one match, found {count}")
    s = s.replace(old, new, 1)


once(
    'grid-template-columns:6.4rem .85fr 1fr .8fr;grid-template-rows:1fr 1fr 5.5rem 5.4rem;\n grid-template-areas:"rail map clock prayer" "rail map weather media" "rail . . ." "rail dock dock dock"',
    'grid-template-columns:6.4rem 1fr 1fr;grid-template-rows:1fr 1fr 5.4rem;\n grid-template-areas:"rail clock weather" "rail media prayer" "rail dock dock"',
    "main dashboard grid",
)
once(
    '.map{grid-area:map;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:.5rem;text-align:center;color:var(--mu)}',
    '.map{grid-area:map;display:none!important;flex-direction:column;align-items:center;justify-content:center;gap:.5rem;text-align:center;color:var(--mu)}',
    "hide unused map card",
)
once(
    "const SZ={map:{w:'cw.c1',h:'rw.r1'},clock:{w:'cw.c2',h:'rw.r1'},prayer:{w:'cw.c3',h:'rw.r1'},weather:{w:'cw.c2',h:'rw.r2'},media:{w:'cw.c3',h:'rw.r2'},rail:{w:'cw.rail'},dock:{h:'rw.dock'}};",
    "const SZ={map:{w:'cw.c1',h:'rw.r1'},clock:{w:'cw.c1',h:'rw.r1'},weather:{w:'cw.c1',h:'rw.r1'},media:{w:'cw.c1',h:'rw.r1'},prayer:{w:'cw.c1',h:'rw.r1'},rail:{w:'cw.rail'},dock:{h:'rw.dock'}};",
    "shared card dimensions",
)
once(
    'const AR=\'"rail map clock prayer" "rail map weather media" "rail . . ." "rail dock dock dock"\';\nconst PRE={default:{cols:[\'rail\',\'c1\',\'c2\',\'c3\'],areas:AR},map:{cols:[\'rail\',\'c1\',\'c2\',\'c3\'],areas:AR,cw:{c1:160,c2:90,c3:75}},media:{cols:[\'rail\',\'c1\',\'c2\',\'c3\'],areas:AR,cw:{c1:70,c2:90,c3:120},rw:{r1:80,r2:120}},\n minimal:{cols:[\'rail\',\'c2\',\'c3\'],areas:\'"rail clock prayer" "rail weather media" "rail . ." "rail dock dock"\',hide:[\'map\']}};',
    'const AR=\'"rail clock weather" "rail media prayer" "rail dock dock"\';\nconst PRE={default:{cols:[\'rail\',\'c1\',\'c1\'],areas:AR}};',
    "approved layout preset",
)
once(
    '.mg{flex:1;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr;gap:3px;height:5rem;font-size:.6rem;grid-template-areas:"map clock prayer" "map weather media"}.mg div{',
    '.mg{flex:1;display:grid;grid-template-columns:repeat(2,1fr);grid-template-rows:1fr 1fr;gap:3px;height:5rem;font-size:.6rem;grid-template-areas:"clock weather" "media prayer"}.mg div{',
    "four-card layout preview CSS",
)
once(
    "const SWK=['weather','prayer','map','media','clock'],SWN={weather:'الطقس',prayer:'مواقيت الصلاة',map:'الخريطة',media:'الوسائط',clock:'الساعة والتاريخ'},SLOT={map:'اليسار',clock:'أعلى الوسط',prayer:'أعلى اليمين',weather:'أسفل الوسط',media:'أسفل اليمين'};",
    "const SWK=['clock','weather','media','prayer'],SWN={clock:'الساعة',weather:'الطقس',media:'الوسائط',prayer:'الصلاة'},SLOT={clock:'أعلى اليسار',weather:'أعلى اليمين',media:'أسفل اليسار',prayer:'أسفل اليمين'};",
    "card reorder choices",
)
once(
    "function miniGrid(pos,hl){const d=document.createElement('div');d.className='mg';['map','clock','prayer','weather','media'].forEach(sl=>{const k=SWK.find(c=>((pos[c])||c)==sl),e=document.createElement('div');e.style.gridArea=sl;e.textContent=SWN[k];if(hl&&hl.includes(k))e.className='hl';d.append(e)});return d}",
    "function miniGrid(pos,hl){const d=document.createElement('div');d.className='mg';['clock','weather','media','prayer'].forEach(sl=>{const k=SWK.find(c=>((pos[c])||c)==sl)||sl,e=document.createElement('div');e.style.gridArea=sl;e.textContent=SWN[k];if(hl&&hl.includes(k))e.className='hl';d.append(e)});return d}",
    "four-card layout preview rendering",
)

# Replace the row-track template literal without embedding backticks in this script.
bt = chr(96)
dlr = chr(36)
old_rows = "a.gridTemplateColumns=P.cols.map(k=>k=='rail'?cw.rail/10+'rem':cw[k]/100+'fr').join(' ');a.gridTemplateRows=" + bt + dlr + "{rw.r1/100}fr " + dlr + "{rw.r2/100}fr 5.5rem " + dlr + "{rw.dock/10}rem" + bt + ";a.gridTemplateAreas=P.areas;a.gap=((S.g||{}).gap??9)/10+'rem'"
new_rows = "a.gridTemplateColumns=P.cols.map(k=>k=='rail'?cw.rail/10+'rem':cw[k]/100+'fr').join(' ');a.gridTemplateRows=" + bt + dlr + "{rw.r1/100}fr " + dlr + "{rw.r1/100}fr " + dlr + "{rw.dock/10}rem" + bt + ";a.gridTemplateAreas=P.areas;a.gap=((S.g||{}).gap??9)/10+'rem'"
once(old_rows,new_rows,"equal row heights")

once(
    '<h4>قوالب التخطيط</h4><div class="seg" id="lp" style="grid-template-columns:1fr 1fr"><button data-v="default">افتراضي</button><button data-v="minimal">مبسّط</button><button data-v="map">تركيز الخريطة</button><button data-v="media">تركيز الوسائط</button></div>',
    '<h4>توزيع البطاقات</h4><div class="seg" id="lp"><button data-v="default">التوزيع المعتمد 2×2</button></div>',
    "layout preset controls",
)
once(
    "const D={mode:'auto',a:'#27b6ff',op:70,gl:50};let S={...D,...J('az.s',{})};S.cards=S.cards||{};",
    "const D={mode:'auto',a:'#27b6ff',op:70,gl:50};let S={...D,...J('az.s',{})};S.cards=S.cards||{};\nconst APPROVED_LAYOUT_REV='equal-four-cards-v1';\nif(S.layoutRev!==APPROVED_LAYOUT_REV){\n S.lay='default';S.pos={};S.cw={...(S.cw||{}),c1:100};delete S.cw.c2;delete S.cw.c3;\n S.rw={...(S.rw||{}),r1:100};delete S.rw.r2;delete S.swapLast;\n for(const k of ['clock','weather','media','prayer']){S.cards[k]=S.cards[k]||{};delete S.cards[k].hide}\n S.cards.map={...(S.cards.map||{}),hide:true};S.layoutRev=APPROVED_LAYOUT_REV;PUT('az.s',JSON.stringify(S));\n}",
    "one-time saved-layout migration",
)
once(
    "function setPreset(k){const P=PRE[k];S.lay=k;S.cw={...(P.cw||{})};S.rw={...(P.rw||{})};S.pos={};for(const c in CARDS)if(!/rail|dock/.test(c)){const o=S.cards[c]=S.cards[c]||{};P.hide&&P.hide.includes(c)?o.hide=true:delete o.hide}save()}",
    "function setPreset(k){const P=PRE[k]||PRE.default;S.lay='default';S.cw={...(P.cw||{})};S.rw={...(P.rw||{})};S.pos={};for(const c of ['clock','weather','media','prayer']){const o=S.cards[c]=S.cards[c]||{};delete o.hide}S.cards.map={...(S.cards.map||{}),hide:true};S.layoutRev=APPROVED_LAYOUT_REV;save()}",
    "approved preset behavior",
)

HTML.write_text(s, encoding="utf-8")
print(f"Applied approved four-card 2x2 layout to {HTML}")
