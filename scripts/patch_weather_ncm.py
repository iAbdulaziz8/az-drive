from pathlib import Path
import re

root = Path("az_drive")
java = root / "app/src/main/java/com/azdrive/launcher/MainActivity.java"
html = root / "app/src/main/assets/index.html"

s = java.read_text()
anchor_import = "import java.io.InputStream;\n"
extra_imports = "import java.io.BufferedReader;\nimport java.io.InputStreamReader;\nimport java.net.HttpURLConnection;\nimport java.net.URL;\n"
if "import java.net.HttpURLConnection;" not in s:
    assert anchor_import in s
    s = s.replace(anchor_import, anchor_import + extra_imports, 1)

anchor = "        // ---- maps\n"
method = """        // ---- Saudi NCM station observations for current conditions
        @JavascriptInterface public void ncmWeather() {
            new Thread(() -> {
                HttpURLConnection c = null;
                try {
                    URL u = new URL("https://api.ncm.gov.sa/api/weather/getweatherinfo");
                    c = (HttpURLConnection) u.openConnection();
                    c.setRequestMethod("GET");
                    c.setConnectTimeout(7000);
                    c.setReadTimeout(7000);
                    c.setRequestProperty("Accept", "application/json");
                    c.setRequestProperty("User-Agent", "AZ-Drive/0.6");
                    int code = c.getResponseCode();
                    InputStream in = code >= 200 && code < 300 ? c.getInputStream() : c.getErrorStream();
                    if (in == null) throw new IllegalStateException("HTTP " + code);
                    BufferedReader br = new BufferedReader(new InputStreamReader(in, java.nio.charset.StandardCharsets.UTF_8));
                    StringBuilder body = new StringBuilder(); String line;
                    while ((line = br.readLine()) != null && body.length() < 2000000) body.append(line);
                    br.close();
                    final String payload = body.toString();
                    ui.post(() -> js("window.azNcmWeather&&window.azNcmWeather(" + JSONObject.quote(payload) + ")"));
                } catch (Exception e) {
                    final String err = String.valueOf(e.getMessage());
                    ui.post(() -> js("window.azNcmWeather&&window.azNcmWeather(null," + JSONObject.quote(err) + ")"));
                } finally { if (c != null) c.disconnect(); }
            }, "AZ-NCM-weather").start();
        }
"""
if "public void ncmWeather()" not in s:
    assert anchor in s
    s = s.replace(anchor, method + anchor, 1)
java.write_text(s)

s = html.read_text()
a = s.index("function drawW(w){")
b = s.index("// ---- location: vehicle GPS", a)
weather_block = """function drawW(w){if(!w||!w.current)return;const c=w.current,d=w.daily,k=c.weather_code,day=isDayNow(w),sp=wxSpec(k,DUST,null);
 $('#tmp').firstChild.textContent=Math.round(c.temperature_2m)+'°';$('#wd').textContent=w.ncm&&w.ncm.CurrentWeather_PhenomenonAr?w.ncm.CurrentWeather_PhenomenonAr:sp.t;$('#rp').textContent='احتمال المطر '+(d.precipitation_probability_max[0]??'--')+'%';$('#wi').innerHTML=wxSvg(sp,day);
 $('#wl').textContent='كم/س · '+DIRS[Math.round(c.wind_direction_10m/45)%8].replace(' ','.');
 $('#hi').textContent='↑ '+Math.round(d.temperature_2m_max[0])+'°';$('#lo').textContent='↓ '+Math.round(d.temperature_2m_min[0])+'°';
 $('#wn').textContent=Math.round(c.wind_speed_10m);$('#hu').textContent=Math.round(c.relative_humidity_2m)+'%';$('#fl').textContent=Math.round(c.apparent_temperature)+'°';
 $('#uvi').textContent=Math.round(d.uv_index_max[0]);cmpDraw();
 const stamp=w.ncm&&w.ncm.CurrentDate?new Date(w.ncm.CurrentDate):new Date(w.at);
 $('#up').textContent=(w.ncm?'المركز الوطني للأرصاد · ':'بيانات نموذجية · ')+stamp.toLocaleTimeString('en-GB',{timeZone:'Asia/Riyadh',hour:'2-digit',minute:'2-digit'})}
let NCM=null,NCMERR='',NCMResolve=null,NCMRequest=null;
window.azNcmWeather=(raw,err)=>{try{if(!raw)throw new Error(err||'NCM unavailable');const root=JSON.parse(raw);let rows=Array.isArray(root)?root:(root.data||root.Data||root.result||root.Result||[]);if(!Array.isArray(rows))rows=[rows];NCM=rows.find(x=>/الرياض|riyadh/i.test(String(x.City_Ar||'')+' '+String(x.City_En||'')))||null;if(!NCM)throw new Error('Riyadh station not found');NCMERR=''}catch(e){NCM=null;NCMERR=String(e.message||e)}if(NCMResolve){const done=NCMResolve;NCMResolve=null;done(NCM)}};
function ncmCurrent(){if(NCMRequest)return NCMRequest;NCMRequest=new Promise(resolve=>{NCMResolve=resolve;try{AZ.ncmWeather()}catch(e){NCMResolve=null;resolve(null)}setTimeout(()=>{if(NCMResolve){NCMResolve=null;resolve(NCM)}},8500)}).finally(()=>{NCMRequest=null});return NCMRequest}
"""
s = s[:a] + weather_block + s[b:]

a = s.index("async function loadW(){")
b = s.index("// ---------- editor v2", a)
load_block = """async function loadW(){drawW(J('az.w',null));const L=WLOC();
 try{const url='https://api.open-meteo.com/v1/forecast?latitude='+L.lat.toFixed(3)+'&longitude='+L.lng.toFixed(3)+'&current=temperature_2m,apparent_temperature,relative_humidity_2m,wind_speed_10m,wind_direction_10m,weather_code,is_day&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max,uv_index_max,sunrise,sunset&timezone=auto&forecast_days=1';
 const pair=await Promise.all([fetch(url),ncmCurrent()]);const w=await pair[0].json(),ncm=pair[1];if(!w.current)throw 0;
 if(ncm){const num=v=>{const x=Number(v);return Number.isFinite(x)&&x>-100?x:null};const t=num(ncm.CurrentTemperature),ws=num(ncm.Windspeed),hu=num(ncm.CurrentHumidity);if(t!=null)w.current.temperature_2m=t;if(ws!=null)w.current.wind_speed_10m=ws;if(hu!=null)w.current.relative_humidity_2m=hu;w.current.wind_gusts_10m=null;w.ncm=ncm;}
 else {w.current.wind_gusts_10m=null;w.sourceFallback=true;}
 w.at=Date.now();LS.setItem('az.w',JSON.stringify(w));WLAST={lat:L.lat,lng:L.lng,t:Date.now()};LS.setItem('az.wl',JSON.stringify(WLAST));LS.setItem('az.ss',JSON.stringify([w.daily.sunrise[0],w.daily.sunset[0]]));drawW(w);theme();cityTxt()}
 catch(e){if(!J('az.w',null))$('#up').textContent='الطقس غير متاح – تحقق من الاتصال'}}
"""
s = s[:a] + load_block + s[b:]
s = s.replace("wind_speed_10m,wind_direction_10m,wind_gusts_10m,weather_code", "wind_speed_10m,wind_direction_10m,weather_code")
s = re.sub(r"\+\(c\.wind_gusts_10m!=null\?\x60[^\x60]*\x60:'\)", "", s)
html.write_text(s)
