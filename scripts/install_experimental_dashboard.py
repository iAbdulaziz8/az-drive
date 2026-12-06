from pathlib import Path
import shutil

source = Path("experimental/dashboard.html")
assets = Path("az_drive/app/src/main/assets")
target_dir = assets / "experimental"
target = target_dir / "index.html"
main = assets / "index.html"

if not source.is_file():
    raise SystemExit("Experimental dashboard source is missing")
if not main.is_file():
    raise SystemExit("Main dashboard asset is missing")

target_dir.mkdir(parents=True, exist_ok=True)
shutil.copyfile(source, target)

html = main.read_text(encoding="utf-8")
start = "<!-- AZ-EXPERIMENTAL-ENTRY-START -->"
end = "<!-- AZ-EXPERIMENTAL-ENTRY-END -->"
if start in html and end in html:
    before, rest = html.split(start, 1)
    _, after = rest.split(end, 1)
    html = before + after

entry = """
<!-- AZ-EXPERIMENTAL-ENTRY-START -->
<style id="az-experimental-entry-style">
#az-experimental-entry{position:fixed;z-index:99999;left:10px;top:10px;padding:8px 13px;border:1px solid rgba(39,197,255,.75);border-radius:22px;background:rgba(5,22,45,.96);color:#77e2ff;font:800 11px system-ui,sans-serif;letter-spacing:.4px;box-shadow:0 0 14px rgba(39,197,255,.25);cursor:pointer}
#az-experimental-overlay{display:none;position:fixed;inset:0;z-index:1000000;background:#06152c}
#az-experimental-overlay iframe{display:block;width:100%;height:100%;border:0;background:#06152c}
#az-experimental-close{position:absolute;z-index:2;top:8px;left:8px;border:1px solid #27c5ff;background:#06152c;color:#fff;border-radius:20px;padding:7px 13px;font:700 12px system-ui,sans-serif}
</style>
<button id="az-experimental-entry" type="button" onclick="azOpenExperimental()">AZ EXPERIMENTAL</button>
<div id="az-experimental-overlay" aria-hidden="true">
  <button id="az-experimental-close" type="button" onclick="azCloseExperimental()">✕ العودة للواجهة الحالية</button>
  <iframe id="az-experimental-frame" src="experimental/index.html" title="AZ Drive Experimental"></iframe>
</div>
<script id="az-experimental-entry-script">
function azOpenExperimental(){
  var overlay=document.getElementById('az-experimental-overlay');
  if(!overlay)return;
  overlay.style.display='block';
  overlay.setAttribute('aria-hidden','false');
}
function azCloseExperimental(){
  var overlay=document.getElementById('az-experimental-overlay');
  if(!overlay)return;
  overlay.style.display='none';
  overlay.setAttribute('aria-hidden','true');
}
window.addEventListener('message',function(event){
  if(event.data==='az-close-experimental')azCloseExperimental();
});
</script>
<!-- AZ-EXPERIMENTAL-ENTRY-END -->
"""
if "</body>" not in html:
    raise SystemExit("Cannot safely locate the main dashboard body end")
html = html.replace("</body>", entry + "\n</body>", 1)
main.write_text(html, encoding="utf-8")

check = main.read_text(encoding="utf-8")
required = [
    'id="az-experimental-entry"',
    'onclick="azOpenExperimental()"',
    'id="az-experimental-overlay"',
    'src="experimental/index.html"',
    'function azOpenExperimental()',
]
for token in required:
    if token not in check:
        raise SystemExit("Experimental launcher wiring missing: " + token)
if not target.is_file() or target.stat().st_size < 8000:
    raise SystemExit("Experimental dashboard copy is missing or unexpectedly small")
print("Installed click-wired experimental overlay with embedded local dashboard.")
print("Original dashboard remains underneath and can be restored with the close button.")
