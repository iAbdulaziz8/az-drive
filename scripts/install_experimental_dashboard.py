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
marker = 'id="az-experimental-entry"'
if marker not in html:
    entry = """
<style id="az-experimental-entry-style">
#az-experimental-entry{position:fixed;z-index:99999;left:10px;top:10px;padding:6px 11px;border:1px solid rgba(39,197,255,.65);border-radius:20px;background:rgba(5,22,45,.92);color:#77e2ff;text-decoration:none;font:700 10px system-ui,sans-serif;letter-spacing:.4px;box-shadow:0 0 12px rgba(39,197,255,.16)}
</style>
<a id="az-experimental-entry" href="experimental/index.html">AZ EXPERIMENTAL</a>
"""
    if "</body>" not in html:
        raise SystemExit("Cannot safely locate the main dashboard body end")
    html = html.replace("</body>", entry + "\n</body>", 1)
    main.write_text(html, encoding="utf-8")

if not target.is_file() or target.stat().st_size < 8000:
    raise SystemExit("Experimental dashboard copy is missing or unexpectedly small")
check = main.read_text(encoding="utf-8")
if marker not in check or 'href="experimental/index.html"' not in check:
    raise SystemExit("Experimental entry link was not installed")
print(f"Installed isolated experimental dashboard: {target} ({target.stat().st_size} bytes)")
print("Main dashboard preserved; only a small experimental-entry shortcut was added.")
