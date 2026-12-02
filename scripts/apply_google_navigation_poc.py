from pathlib import Path
root=Path("az_drive")
p=root/"app/src/main/assets/index.html"
s=p.read_text(encoding="utf-8")
def once(a,b,label):
 global s
 if s.count(a)!=1: raise SystemExit(label+" match count "+str(s.count(a)))
 s=s.replace(a,b,1)
once("const MVIEWS=[['','ملاحة AZ (مدمجة)'],['google','Google Maps'],['waze','Waze'],['hudhud','HudHud']];","const MVIEWS=[['','ملاحة AZ (مدمجة)'],['googleNav','Google Maps Navigation (داخل البطاقة)'],['google','Google Maps'],['waze','Waze'],['hudhud','HudHud']];","providers")
once("function startNav(){if(!NAV.dest||!RTS.length)return;","function startNav(){if((S.map||{}).view==='googleNav'){try{AZ.navStart()}catch(e){}return;}if(!NAV.dest||!RTS.length)return;","start")
once("function endNav(){NAV.on=false;","function endNav(){if((S.map||{}).view==='googleNav'){try{AZ.navStop()}catch(e){}$('#mapc').removeAttribute('data-nav');$('#nvg').style.display='none';return;}NAV.on=false;","stop")
once("async function setDest(la,lo,name){const my=++rtk;dest={lat:la,lng:lo,name};NAV.dest=dest;RTS=[];selR=0;","async function setDest(la,lo,name){const my=++rtk;dest={lat:la,lng:lo,name};NAV.dest=dest;if((S.map||{}).view==='googleNav'){RTS=[];selR=0;const B=$('#mrt');B.style.display='flex';B.innerHTML='';const b=document.createElement('b');b.textContent=name+' — جارٍ تجهيز المسار عبر Google Maps';B.append(b);const go=document.createElement('button');go.className='pill go';go.textContent='ابدأ الملاحة الصوتية';go.onclick=()=>{try{AZ.navStart()}catch(e){}};B.append(go);try{AZ.navSetDestination(la,lo,name)}catch(e){}return;}RTS=[];selR=0;","destination")
once("function mapView(){const v=(S.map||{}).view||'',c=$('#mapc');if(!c)return;","function navMapBounds(){const v=(S.map||{}).view==='googleNav',e=$('#mv');if(!e)return;const r=e.getBoundingClientRect();try{AZ.navMapBounds(r.left,r.top,r.width,r.height,!!v)}catch(x){}}\nfunction mapView(){const v=(S.map||{}).view||'',c=$('#mapc');if(!c)return;if(v==='googleNav'){c.removeAttribute('data-ext');c.setAttribute('data-google-nav','1');$('#mxt').textContent='Google Maps Navigation';$('#mxs').textContent='ملاحة Google الأصلية داخل البطاقة';$('#mxf').style.display='none';$('#mxl').style.display='none';try{AZ.navInitialize()}catch(e){}navMapBounds();return}else{c.removeAttribute('data-google-nav');try{AZ.navMapBounds(0,0,0,0,false)}catch(e){}$('#mxf').style.display='';}","map view")
once("window.azNavLaunch=()=>{navAppsUI();mapView()};","window.azNavLaunch=()=>{navAppsUI();mapView()};setTimeout(mapView,250);","restore")
p.write_text(s,encoding="utf-8")
mfile=root/"app/src/main/java/com/azdrive/launcher/MainActivity.java"
m=mfile.read_text(encoding="utf-8")
m=m.replace("import android.app.Activity;","import android.app.Activity;\nimport android.view.ViewGroup;\nimport android.widget.FrameLayout;\nimport androidx.fragment.app.FragmentActivity;")
m=m.replace("public class MainActivity extends Activity {","public class MainActivity extends FragmentActivity {")
m=m.replace("    private WebView web;","    private WebView web;\n    private FrameLayout rootLayout,navHost;\n    private GoogleNavigationOverlay googleNavigation;")
m=m.replace("        setContentView(web);","""        rootLayout=new FrameLayout(this);
        rootLayout.setBackgroundColor(0xFF050B1F);
        rootLayout.addView(web,new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT,ViewGroup.LayoutParams.MATCH_PARENT));
        navHost=new FrameLayout(this);
        rootLayout.addView(navHost,new FrameLayout.LayoutParams(1,1));
        setContentView(rootLayout);
        googleNavigation=new GoogleNavigationOverlay(this,navHost);""")
m=m.replace("        web.destroy();","        if(googleNavigation!=null)googleNavigation.stopGuidance();\n        web.destroy();")
bridge="""        @JavascriptInterface public void navInitialize(){runOnUiThread(()->{if(googleNavigation!=null)googleNavigation.initialize();});}
        @JavascriptInterface public void navSetDestination(double lat,double lng,String title){runOnUiThread(()->{if(googleNavigation!=null)googleNavigation.setDestination(lat,lng,title);});}
        @JavascriptInterface public void navStart(){runOnUiThread(()->{if(googleNavigation!=null)googleNavigation.startGuidance();});}
        @JavascriptInterface public void navStop(){runOnUiThread(()->{if(googleNavigation!=null)googleNavigation.stopGuidance();});}
        @JavascriptInterface public void navMapBounds(float l,float t,float w,float h,boolean visible){runOnUiThread(()->{if(googleNavigation!=null&&web!=null&&rootLayout!=null)googleNavigation.setBounds(l,t,w,h,visible,web,rootLayout);});}
"""
needle="        // ---- maps"
if m.count(needle)!=1: raise SystemExit("bridge insertion point missing")
m=m.replace(needle,bridge+needle,1)
mfile.write_text(m,encoding="utf-8")
java=r'''package com.azdrive.launcher;
import android.graphics.Color;import android.view.View;import android.widget.FrameLayout;import android.widget.Toast;
import androidx.fragment.app.FragmentActivity;import androidx.fragment.app.FragmentManager;
import com.google.android.gms.maps.GoogleMap;import com.google.android.libraries.navigation.*;
final class GoogleNavigationOverlay{
 private static final int ID=0x0A2D1201;private final FragmentActivity a;private final FrameLayout host;private NavigationFragment fragment;private Navigator nav;private boolean keyOK,init,routeOK;private double lat,lng;private String title;
 GoogleNavigationOverlay(FragmentActivity a,FrameLayout h){this.a=a;host=h;h.setId(ID);h.setBackgroundColor(Color.BLACK);h.setVisibility(View.GONE);h.setClickable(true);}
 void initialize(){if(nav!=null||init)return;String k=BuildConfig.MAPS_NAVIGATION_API_KEY;if(k==null||k.trim().isEmpty()){host.setVisibility(View.GONE);toast("أضف مفتاح Google Navigation في إعدادات البناء");return;}keyOK=true;init=true;try{NavigationApi.setApiKey(k.trim());}catch(IllegalStateException ignored){}ensure();NavigationApi.getNavigator(a,new NavigationApi.NavigatorListener(){public void onNavigatorReady(Navigator n){nav=n;if(fragment!=null){fragment.getMapAsync(g->g.followMyLocation(GoogleMap.CameraPerspective.TILTED));fragment.setEtaCardEnabled(true);fragment.setHeaderEnabled(true);fragment.setSpeedometerEnabled(true);fragment.setTrafficPromptsEnabled(true);fragment.setTrafficIncidentCardsEnabled(true);fragment.setRecenterButtonEnabled(true);}if(title!=null)route();}public void onError(int c){init=false;toast("تعذرت تهيئة الملاحة: "+c);}});}
 private void ensure(){if(fragment!=null)return;FragmentManager fm=a.getSupportFragmentManager();fragment=(NavigationFragment)fm.findFragmentByTag("az_nav");if(fragment==null){fragment=NavigationFragment.newInstance();fm.beginTransaction().add(host.getId(),fragment,"az_nav").commitNow();}}
 void setDestination(double x,double y,String t){lat=x;lng=y;title=t==null?"الوجهة":t;if(nav==null){initialize();return;}route();}
 private void route(){try{Waypoint w=Waypoint.builder().setLatLng(lat,lng).setTitle(title).setVehicleStopover(true).build();RoutingOptions o=new RoutingOptions();o.travelMode(RoutingOptions.TravelMode.DRIVING);routeOK=false;ListenableResultFuture<Navigator.RouteStatus> f=nav.setDestination(w,o);f.setOnResultListener(s->{routeOK=s==Navigator.RouteStatus.OK;toast(routeOK?"تم تجهيز المسار":"تعذر إنشاء المسار: "+s);});}catch(Exception e){toast("تعذر تحديد الوجهة: "+e.getMessage());}}
 void startGuidance(){if(nav==null||!routeOK){toast("انتظر اكتمال حساب المسار");return;}try{nav.setAudioGuidanceSettings(AudioGuidanceSettings.builder().setGuidanceMode(AudioGuidanceSettings.GuidanceMode.VOICE_ALERTS_AND_GUIDANCE).build());nav.startGuidance();}catch(Exception e){toast("تعذر بدء التوجيه: "+e.getMessage());}}
 void stopGuidance(){if(nav!=null){try{nav.stopGuidance();nav.clearDestinations();}catch(Exception ignored){}}routeOK=false;}
 void setBounds(float l,float t,float w,float h,boolean show,View web,View root){if(!show||!keyOK||w<20||h<20){host.setVisibility(View.GONE);return;}float d=a.getResources().getDisplayMetrics().density;int[] wp=new int[2],rp=new int[2];web.getLocationOnScreen(wp);root.getLocationOnScreen(rp);int x=wp[0]-rp[0]+Math.round(l*d),y=wp[1]-rp[1]+Math.round(t*d);FrameLayout.LayoutParams p=(FrameLayout.LayoutParams)host.getLayoutParams();if(p==null)p=new FrameLayout.LayoutParams(1,1);p.width=Math.round(w*d);p.height=Math.round(h*d);p.leftMargin=x;p.topMargin=y;host.setLayoutParams(p);host.setVisibility(View.VISIBLE);if(fragment==null)ensure();}
 private void toast(String s){a.runOnUiThread(()->Toast.makeText(a,s,Toast.LENGTH_LONG).show());}
}'''
(root/"app/src/main/java/com/azdrive/launcher/GoogleNavigationOverlay.java").write_text(java,encoding="utf-8")
(root/"app/build.gradle").write_text("""plugins { id 'com.android.application' }
def navApiKey=(project.findProperty('MAPS_NAVIGATION_API_KEY')?:'').toString()
def escapedNavApiKey=navApiKey.replace('\\\\\\\\','\\\\\\\\\\\\\\\\').replace('"','\\\\\\"')
android { namespace 'com.azdrive.launcher'; compileSdk 36; buildFeatures { buildConfig true }
 defaultConfig { applicationId 'com.azdrive.launcher'; minSdk 26; targetSdk 36; versionCode 10; versionName '0.5.4-nav-poc'; buildConfigField 'String','MAPS_NAVIGATION_API_KEY', '\"' + escapedNavApiKey + '\"' }
 compileOptions { sourceCompatibility JavaVersion.VERSION_17; targetCompatibility JavaVersion.VERSION_17; coreLibraryDesugaringEnabled true }
}
dependencies { implementation 'androidx.fragment:fragment:1.8.6'; implementation 'com.google.android.libraries.navigation:navigation:7.9.1'; coreLibraryDesugaring 'com.android.tools:desugar_jdk_libs_nio:2.1.5' }
""",encoding="utf-8")
(root/"build.gradle").write_text("plugins { id 'com.android.application' version '8.13.2' apply false }\n",encoding="utf-8")
(root/"gradle.properties").write_text("org.gradle.jvmargs=-Xmx4g -Dfile.encoding=UTF-8\nandroid.useAndroidX=true\nandroid.nonTransitiveRClass=true\n",encoding="utf-8")
print("Native Google Navigation POC applied")
