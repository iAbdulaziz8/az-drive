from pathlib import Path
import re

html = Path("az_drive/app/src/main/assets/index.html")
s = html.read_text(encoding="utf-8")

# Dust concentration is an air-quality measurement, not proof of a dust storm.
# Never infer a dust-storm condition from an arbitrary PM/dust threshold.
s = re.sub(
    r"function wxSpec\(k,dust,gust\)\{.*?return sp\}",
    "function wxSpec(k,dust,gust){return {...(WX[k]||{t:'حالة غير معروفة',c:'cloudG'})}}",
    s,
    count=1,
    flags=re.S,
)
# Keep gusts out of the weather model request until a validated gust source is selected.
s = s.replace("wind_direction_10m,wind_gusts_10m,weather_code", "wind_direction_10m,weather_code")
# Do not display gusts in the compass from the unvalidated model field.
s = re.sub(r"\+\(c\.wind_gusts_10m!=null\?\x60[^\x60]*\x60:'\)", "", s)
# Explicitly identify the model source and its update time.
s = s.replace(
    "'آخر تحديث '+new Date(w.at).toLocaleTimeString",
    "'Open-Meteo · آخر تحديث '+new Date(w.at).toLocaleTimeString",
)
html.write_text(s, encoding="utf-8")

# Guardrails: fail the build if the dust-storm heuristic or gust display survives.
check = html.read_text(encoding="utf-8")
if "dust>=500" in check or "هبّات " in check or "wind_gusts_10m" in check:
    raise SystemExit("Weather validation failed: dust/gust heuristic remains")
if "function wxSpec(k,dust,gust){return" not in check:
    raise SystemExit("Weather validation failed: wxSpec patch not applied")
print("Weather patch applied: WMO condition mapping only; unverified dust-storm and gust labels removed.")
