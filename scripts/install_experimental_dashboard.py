from pathlib import Path
import shutil

source = Path("experimental/dashboard.html")
mosque_source = Path("experimental/prayer-mosque.jpg")
assets = Path("az_drive/app/src/main/assets")
target_dir = assets / "experimental"
target = target_dir / "index.html"
main = assets / "index.html"

if not source.is_file() or not mosque_source.is_file() or not main.is_file():
    raise SystemExit("Experimental HTML, mosque artwork, or main dashboard asset is missing")

target_dir.mkdir(parents=True, exist_ok=True)
shutil.copyfile(source, target)
shutil.copyfile(mosque_source, target_dir / "prayer-mosque.jpg")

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
</style>
<button id="az-experimental-entry" type="button" onclick="window.location.href='experimental/index.html'">AZ EXPERIMENTAL</button>
<!-- AZ-EXPERIMENTAL-ENTRY-END -->
"""
if "</body>" not in html:
    raise SystemExit("Cannot safely locate the main dashboard body end")
html = html.replace("</body>", entry + "\\n</body>", 1)
main.write_text(html, encoding="utf-8")

check = main.read_text(encoding="utf-8")
for token in ['id="az-experimental-entry"', "window.location.href='experimental/index.html'"]:
    if token not in check:
        raise SystemExit("Experimental navigation wiring missing: " + token)
if not target.is_file() or target.stat().st_size < 8000:
    raise SystemExit("Experimental dashboard copy is missing or unexpectedly small")
if not (target_dir / "prayer-mosque.jpg").is_file():
    raise SystemExit("Approved mosque background was not copied into Android assets")
print("Installed standalone experimental dashboard and approved local mosque artwork.")
