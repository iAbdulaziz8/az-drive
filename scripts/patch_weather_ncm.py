from pathlib import Path
import re

html = Path("az_drive/app/src/main/assets/index.html")
s = html.read_text(encoding="utf-8")

# Dust concentration is an air-quality measurement, not proof of a dust storm.
s, n = re.subn(
    r"function wxSpec\(k,dust,gust\)\{.*?return sp\}",
    "function wxSpec(k,dust,gust){return {...(WX[k]||{t:'حالة غير معروفة',c:'cloudG'})}}",
    s, count=1, flags=re.S
)
if n != 1:
    raise SystemExit("Could not safely locate wxSpec")

# Remove unverified gust value from the compass description.
s, ng = re.subn(
    r"\+\(c\.wind_gusts_10m!=null\?\x60.*?هبّات.*?\x60:''\)",
    "",
    s, count=1, flags=re.S
)
# Older source variants may not have shown gusts; that is acceptable.
s = s.replace("wind_direction_10m,wind_gusts_10m,weather_code", "wind_direction_10m,weather_code")

# Identify the current model source and the app's fetch timestamp.
s = s.replace(
    "'آخر تحديث '+new Date(w.at).toLocaleTimeString",
    "'Open-Meteo · آخر تحديث '+new Date(w.at).toLocaleTimeString",
)

if "dust>=500" in s or "عاصفة ترابية" in s[s.find("function wxSpec"):s.find("function wxSvg")]:
    raise SystemExit("False dust-storm heuristic remains")
if "هبّات " in s:
    raise SystemExit("Unverified gust display remains")

html.write_text(s, encoding="utf-8")
print("Weather fix applied: WMO condition codes only; dust-storm inference and unverified gust display removed.")
