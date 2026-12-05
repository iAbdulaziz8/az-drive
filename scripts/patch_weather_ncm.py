from pathlib import Path
import re

html = Path("az_drive/app/src/main/assets/index.html")
s = html.read_text(encoding="utf-8")

# Preserve the verified weather correction: classify conditions by WMO code only.
s, n = re.subn(
    r"function wxSpec\\(k,dust,gust\\)\\{.*?return sp\\}",
    "function wxSpec(k,dust,gust){return {...(WX[k]||{t:'حالة غير معروفة',c:'cloudG'})}}",
    s, count=1, flags=re.S
)
if n != 1:
    raise SystemExit("Could not safely locate wxSpec")

# Put the update time on its own line below the city and center the compass.
old_css = ".weather h3{grid-column:1/4;direction:rtl;display:flex;justify-content:space-between}"
new_css = ".weather h3{grid-column:1/4;direction:rtl;display:flex;justify-content:space-between;align-items:center;position:relative;min-height:2.8rem}.weather h3>span:first-child{display:flex;flex-direction:column;align-items:flex-start;gap:.12rem;min-width:0}.weather h3 .upd{display:block;font-size:calc(.68rem*var(--k,1));line-height:1.2}.weather h3 #wflip{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);margin:0}.weather h3 #rp{margin-right:auto}#wcity{cursor:pointer;user-select:none}#wcity:active{opacity:.7}"
if old_css not in s:
    raise SystemExit("Weather header CSS anchor not found")
s = s.replace(old_css, new_css, 1)

# Remove provider branding from the timestamp; keep its Riyadh-local time.
s = s.replace("'Open-Meteo · آخر تحديث '+new Date(w.at).toLocaleTimeString", "'آخر تحديث '+new Date(w.at).toLocaleTimeString")

# Tap/click on the city name for an immediate refresh; keyboard activation too.
anchor = "$('#wflip').onclick=()=>{const c=$('#wcard'),on=c.dataset.face!='cmp';"
handler = "$('#wcity').title='اضغط لتحديث الطقس';$('#wcity').setAttribute('role','button');$('#wcity').setAttribute('tabindex','0');$('#wcity').onclick=()=>loadW();$('#wcity').onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();loadW()}};\\n"
if anchor not in s:
    raise SystemExit("Weather compass handler anchor not found")
s = s.replace(anchor, handler + anchor, 1)

wx = s[s.find("function wxSpec"):s.find("function wxSvg")]
if 'dust>=' in wx or 'gust>=' in wx or 'عاصفة ترابية' in wx:
    raise SystemExit("Dust/gust heuristics remain in weather condition mapping")
if 'wind_gusts_10m' not in s:
    raise SystemExit("Measured wind gust field was removed")
if "setInterval(()=>{if(!document.hidden)loadW()},12e4)" not in s:
    raise SystemExit("Existing automatic weather refresh interval changed")
if "$('#wcity').onclick=()=>loadW()" not in s:
    raise SystemExit("Manual city refresh handler missing")
if 'Open-Meteo · آخر تحديث' in s:
    raise SystemExit("Provider label remains in weather timestamp")

html.write_text(s, encoding="utf-8")
print("Weather UI updated; WMO-only mapping, measured gusts, GPS and automatic refresh preserved.")
