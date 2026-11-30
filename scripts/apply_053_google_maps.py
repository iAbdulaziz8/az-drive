from pathlib import Path

root = Path("az_drive")
html = root / "app/src/main/assets/index.html"
s = html.read_text(encoding="utf-8")

def once(old, new, label):
    global s
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"{label}: expected one match, found {n}")
    s = s.replace(old, new, 1)

once('<div id="mv"><div id="mr"><div id="tl"></div><svg id="ov"></svg></div></div>',
     '<div id="mv"><div id="gmap"></div><div id="mr"><div id="tl"></div><svg id="ov"></svg></div></div>', "map container")
once('<h4>التطبيقات المثبّتة</h4><div id="mpv"></div>',
     '<h4>خريطة Google داخل البطاقة</h4><label class="fl">مفتاح Google Maps JavaScript API<input id="gmkey" type="password" autocomplete="off" placeholder="أدخل API key"></label><div class="row"><button class="rs" id="gmSave">حفظ المفتاح</button><button class="rs" id="gmClear">حذف</button></div><p class="note">يتطلب تفعيل Maps JavaScript API ومفتاحًا مقيّدًا بالمُحيل https://appassets.androidplatform.net/* . يبقى محرك خريطة AZ متاحًا عند عدم إدخال المفتاح.</p><h4>التطبيقات المثبّتة</h4><div id="mpv"></div>', "map settings")
once('#mv{position:absolute;inset:0;touch-action:none;overflow:hidden;background:#cfd8e3;direction:ltr}',
     '#mv{position:absolute;inset:0;touch-action:none;overflow:hidden;background:#cfd8e3;direction:ltr}#gmap{position:absolute;inset:0;display:none;z-index:1}#mapc[data-gmap] #gmap{display:block}#mapc[data-gmap] #mr{display:none}#mapc[data-gmap] #mat{display:none}', "map styles")
once("const MVIEWS=[['','ملاحة AZ (مدمجة)'],['google','Google Maps'],['waze','Waze'],['hudhud','HudHud']];",
     "const MVIEWS=[['','ملاحة AZ (مدمجة)'],['gmaps','Google Maps داخل البطاقة'],['google','Google Maps (تطبيق خارجي)'],['waze','Waze'],['hudhud','HudHud']];", "map providers")

code = r'''// Google Maps JavaScript backend inside the existing map card
let GMap=null,GMarker=null,GDest=null,GPolyline=null,GScriptLoading=false;
function gmKey(){return (LS.getItem('az.gmaps.key')||'').trim()}
function gmSave(){const k=$('#gmkey').value.trim();if(k){PUT('az.gmaps.key',k);msg('تم حفظ مفتاح Google Maps');loadGoogleMap()}else msg('أدخل مفتاح API أولاً')}
$('#gmSave').onclick=gmSave;
$('#gmClear').onclick=()=>{$('#gmkey').value='';LS.removeItem('az.gmaps.key');try{AZ.put('az.gmaps.key','')}catch(e){};if((S.map||{}).view=='gmaps'){(S.map=S.map||{}).view='';save()}msg('تم حذف المفتاح')};
try{const savedGM=AZ.get('az.gmaps.key');if(savedGM){LS.setItem('az.gmaps.key',savedGM);$('#gmkey').value=savedGM}else $('#gmkey').value=gmKey()}catch(e){$('#gmkey').value=gmKey()}
function loadGoogleMap(){const key=gmKey();if(!key){msg('أضف مفتاح Google Maps من الإعدادات ← الخريطة');return}
 if(window.google&&google.maps){initGoogleMap();return}if(GScriptLoading)return;GScriptLoading=true;
 window.azGoogleReady=()=>{GScriptLoading=false;initGoogleMap()};
 const sc=document.createElement('script');sc.src='https://maps.googleapis.com/maps/api/js?key='+encodeURIComponent(key)+'&callback=azGoogleReady&v=weekly';sc.async=true;sc.defer=true;
 sc.onerror=()=>{GScriptLoading=false;msg('تعذّر تحميل Google Maps — تحقق من المفتاح وتفعيل Maps JavaScript API')};document.head.appendChild(sc)}
function initGoogleMap(){const el=$('#gmap');if(!el||!window.google||!google.maps)return;const center=meT?{lat:meT.lat,lng:meT.lng}:{lat:24.7136,lng:46.6753};
 if(!GMap){GMap=new google.maps.Map(el,{center,zoom:15,disableDefaultUI:true,gestureHandling:'greedy',mapTypeControl:false,streetViewControl:false,fullscreenControl:false,clickableIcons:false});
 GMarker=new google.maps.Marker({map:GMap,position:center,title:'موقع السيارة'});GDest=new google.maps.Marker({map:null,title:'الوجهة'});GPolyline=new google.maps.Polyline({map:GMap,strokeColor:'#27b6ff',strokeOpacity:.95,strokeWeight:5});
 }else google.maps.event.trigger(GMap,'resize');
 if(meT)GMarker.setPosition(center);if(NAV.dest){GDest.setMap(GMap);GDest.setPosition({lat:NAV.dest.lat,lng:NAV.dest.lng})}}
function gmSyncLocation(l){if(!GMap||!GMarker)return;const p={lat:l.lat,lng:l.lng};GMarker.setPosition(p);if(NAV.follow)GMap.panTo(p)}
function gmShowRoute(route){if(!GMap||!GPolyline||!route||!route.geometry)return;const pts=route.geometry.coordinates.map(c=>({lat:c[1],lng:c[0]}));GPolyline.setPath(pts);const b=new google.maps.LatLngBounds();pts.forEach(p=>b.extend(p));GMap.fitBounds(b)}
function gmSelect(){const c=$('#mapc');if((S.map||{}).view==='gmaps'){c.setAttribute('data-gmap','1');c.removeAttribute('data-ext');loadGoogleMap();setTimeout(()=>{if(GMap)google.maps.event.trigger(GMap,'resize')},100)}else c.removeAttribute('data-gmap')}
'''
once("function fillPanes(){", code + "\nfunction fillPanes(){", "Google Maps functions")
once("function mapView(){const v=(S.map||{}).view||'',c=$('#mapc');if(!c)return;if(!v||!PROV[v]){c.removeAttribute('data-ext');return}c.setAttribute('data-ext',v);",
     "function mapView(){const v=(S.map||{}).view||'',c=$('#mapc');if(!c)return;if(v==='gmaps'){gmSelect();return}else c.removeAttribute('data-gmap');if(!v||!PROV[v]){c.removeAttribute('data-ext');return}c.setAttribute('data-ext',v);", "map view")
once("window.azLoc=l=>{locNote(l);meT=l;",
     "window.azLoc=l=>{locNote(l);meT=l;gmSyncLocation(l);", "GPS sync")
once("$('#mz1').onclick=()=>zoom(1);$('#mz0').onclick=()=>zoom(-1);",
     "$('#mz1').onclick=()=>{if((S.map||{}).view==='gmaps'&&GMap)GMap.setZoom(GMap.getZoom()+1);else zoom(1)};$('#mz0').onclick=()=>{if((S.map||{}).view==='gmaps'&&GMap)GMap.setZoom(GMap.getZoom()-1);else zoom(-1)};", "zoom controls")
once("$('#mme').onclick=()=>{if(me){MV.lat=me.lat;MV.lng=me.lng;MV.z=Math.max(MV.z,15);mdraw();return}",
     "$('#mme').onclick=()=>{if(me){if((S.map||{}).view==='gmaps'&&GMap){GMap.panTo({lat:me.lat,lng:me.lng});GMap.setZoom(Math.max(GMap.getZoom(),15));NAV.follow=true;return}MV.lat=me.lat;MV.lng=me.lng;MV.z=Math.max(MV.z,15);mdraw();return}", "recenter")
once("async function setDest(la,lo,name){const my=++rtk;dest={lat:la,lng:lo,name};NAV.dest=dest;RTS=[];",
     "async function setDest(la,lo,name){const my=++rtk;dest={lat:la,lng:lo,name};NAV.dest=dest;if(GMap&&GDest){GDest.setMap(GMap);GDest.setPosition({lat:la,lng:lo});GMap.panTo({lat:la,lng:lo})}RTS=[];", "destination marker")
once("RTS=R;selR=0;routeBar();fit(R[0].geometry.coordinates)",
     "RTS=R;selR=0;routeBar();fit(R[0].geometry.coordinates);gmShowRoute(R[0])", "route overlay")
once("const go=document.createElement('button');go.className='pill go';",
     "if(GMap&&RTS[selR])gmShowRoute(RTS[selR]);const go=document.createElement('button');go.className='pill go';", "route choice")
html.write_text(s, encoding="utf-8")

main = root / "app/src/main/java/com/azdrive/launcher/MainActivity.java"
m = main.read_text(encoding="utf-8")
m = m.replace("import android.webkit.WebViewClient;", "import android.webkit.WebViewClient;\nimport androidx.webkit.WebViewAssetLoader;")
m = m.replace("    private WebView web;", "    private WebView web;\n    private WebViewAssetLoader assetLoader;")
m = m.replace("        web = new WebView(this);", "        web = new WebView(this);\n        assetLoader = new WebViewAssetLoader.Builder().addPathHandler(\"/assets/\", new WebViewAssetLoader.AssetsPathHandler(this)).build();")
old = '''        web.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) { return true; }
        });'''
new = '''        web.setWebViewClient(new WebViewClient() {
            @Override public android.webkit.WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
                return assetLoader.shouldInterceptRequest(r.getUrl());
            }
            @Override public android.webkit.WebResourceResponse shouldInterceptRequest(WebView v, String u) {
                return assetLoader.shouldInterceptRequest(Uri.parse(u));
            }
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
                return !\"appassets.androidplatform.net\".equals(r.getUrl().getHost());
            }
        });'''
if old not in m: raise SystemExit("WebViewClient block not found")
m = m.replace(old, new, 1)
m = m.replace('web.loadUrl("file:///android_asset/index.html");', 'web.loadUrl("https://appassets.androidplatform.net/assets/index.html");')
main.write_text(m, encoding="utf-8")

gradle = root / "app/build.gradle"
g = gradle.read_text(encoding="utf-8")
if "androidx.webkit:webkit" not in g:
    g += "\n\ndependencies {\n    implementation 'androidx.webkit:webkit:1.12.1'\n}\n"
gradle.write_text(g, encoding="utf-8")
print("Applied Google Maps in-card backend, secure local HTTPS asset origin, and WebViewAssetLoader dependency.")
