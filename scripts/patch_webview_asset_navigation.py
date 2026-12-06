from pathlib import Path

root = Path("az_drive/app/src/main/java")
matches = list(root.rglob("MainActivity.java"))
if len(matches) != 1:
    raise SystemExit(f"Expected exactly one MainActivity.java, found {len(matches)}")
p = matches[0]
s = p.read_text(encoding="utf-8")
old = "@Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) { return true; }"
new = """@Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
                String target = r.getUrl().toString();
                // Permit only app-bundled dashboard pages; keep all external navigation blocked.
                return !target.startsWith("file:///android_asset/");
            }"""
if old not in s:
    raise SystemExit("Expected WebView navigation guard not found; refusing to patch an unknown implementation")
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
check = p.read_text(encoding="utf-8")
if new not in check:
    raise SystemExit("Internal dashboard navigation patch verification failed")
print(f"Patched {p}: allow bundled asset-to-asset navigation only; external URLs remain blocked.")
