"""Maths remaster palette (light, StudyZen-inspired).

The engine's stylesheets and views were written for a dark navy theme with a gold accent and bright
Tailwind-400 colours. Rather than edit ~120 files by hand, every .css/.js/.html file the build writes is
passed through remap(), which turns that dark palette into a light lavender one with a purple accent.
Layout and type changes live in shell-app/remaster.css, which loads last.
"""
import re

ACCENT = "#6c5ce7"
INK = "#1f1b3a"

HEX = {
    # accent (was gold), its hover, and dark text that sat on gold
    "f5c542": "6c5ce7", "f8d572": "8273ee", "1b1405": "ffffff",
    # bright accents -> deeper versions that read on white
    "2dd4bf": "0f9f8f", "22d3ee": "0ea5c6", "67e8f9": "0891b2", "60a5fa": "3b82f6", "93c5fd": "2563eb",
    "4ade80": "16a34a", "34d399": "10b981", "44cf6e": "16a34a", "a78bfa": "7c5cf0", "f472b6": "db2777",
    "fb923c": "ea7a1e", "fb7185": "e5484d", "ff6b78": "e5484d", "fb464c": "e5484d", "e0245e": "d1365a",
    "f87171": "e5484d", "fbbf24": "d97706", "facc15": "ca8a04", "38bdf8": "0284c7", "c084fc": "9333ea",
    "e0de71": "a16207", "53dfdd": "0e9f9d", "a882ff": "7c5cf0", "fa99cd": "db2777", "e9973f": "ea7a1e",
    "027aff": "3b82f6",
    # text (light -> ink)
    "e6e8ee": "1f1b3a", "f8fafc": "1f1b3a", "e8ebf2": "1f1b3a", "dadada": "1f1b3a", "e2e8f0": "2a2650",
    "cbd5e1": "3d3960", "c9ced8": "3d3960", "d1d5db": "3d3960", "b3b3b3": "5f5b7a",
    "a3abb9": "6b6785", "9aa3b2": "6b6785", "94a3b8": "77738f", "8b93a7": "77738f",
    "6b7386": "9a96b0", "666666": "9a96b0", "64748b": "8f8ba6", "475569": "b5b1c8",
    # surfaces (navy -> lavender / white)
    "0b0d14": "f4f2fb", "0c0e13": "f4f2fb", "0e1117": "f6f4fc", "0f1117": "f4f2fb", "1e1e1e": "f4f2fb",
    "12151c": "ffffff", "14171f": "ffffff", "151922": "ffffff", "161a23": "ffffff", "242424": "ffffff",
    "262626": "ffffff", "1b2030": "f3f0fc", "1c2029": "f3f0fc", "222733": "ebe7f8", "2a2a2a": "f1eefa",
    "303030": "e9e5f8", "2d3340": "ddd8f0", "363636": "e3dff2", "3a4252": "c9c3e3", "474747": "d3cdea",
    "5a5a5a": "b9b2dc",
}
RGB = {
    "245,197,66": "108,92,231", "45,212,191": "15,159,143", "251,113,133": "229,72,77",
    "34,211,238": "14,165,198", "52,211,153": "16,185,129", "96,165,250": "59,130,246",
    "224,36,94": "209,54,90", "167,139,250": "124,92,240", "148,163,184": "119,115,143",
    "251,146,60": "234,122,30", "244,114,182": "219,39,119", "74,222,128": "22,163,74",
    "251,70,76": "229,72,77", "68,207,110": "22,163,74", "248,113,113": "229,72,77",
    "251,191,36": "217,119,6", "2,122,255": "59,130,246", "168,130,255": "124,92,240",
    "15,17,23": "255,255,255", "10,12,18": "244,242,251", "18,21,28": "255,255,255", "20,23,31": "255,255,255",
    "255,255,255": "60,45,150",
}
_hex = re.compile(r"#(" + "|".join(HEX) + r")\b", re.I)
_rgb = re.compile(r"(\d{1,3}),\s*(\d{1,3}),\s*(\d{1,3})")
_black = re.compile(r"rgba\(\s*0\s*,\s*0\s*,\s*0\s*,\s*([0-9.]+)\s*\)")
_ontext = re.compile(r"(color\s*:\s*|--text-on-accent\s*:\s*)#(111|111111|000)\b", re.I)
_white_text = re.compile(r"((?<![-\w])color\s*:\s*)#(fff|ffffff)\b", re.I)


def _r(m):
    k = f"{m.group(1)},{m.group(2)},{m.group(3)}"
    if k not in RGB:
        return m.group(0)
    sep = ", " if ", " in m.group(0) else ","
    return sep.join(RGB[k].split(","))


_anyhex = re.compile(r"#([0-9a-fA-F]{6})\b")


def _invert(h):
    """Low-saturation colours from the dark theme: flip lightness, tint lavender."""
    import colorsys
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hh, l, sat = colorsys.rgb_to_hls(r, g, b)
    if sat > 0.28 and 0.15 < l < 0.85:
        return None
    if h.lower() in ("ffffff", "000000"):
        return None
    if l < 0.3:
        nl, ns = 1 - l * 0.25, 0.5
    elif l > 0.7:
        nl, ns = 0.12 + (1 - l) * 0.6, 0.3
    else:
        nl, ns = 1 - l * 0.85, 0.15
    r2, g2, b2 = colorsys.hls_to_rgb(250 / 360, nl, ns)
    return "%02x%02x%02x" % tuple(round(v * 255) for v in (r2, g2, b2))


def remap(text):
    text = _white_text.sub(lambda m: m.group(1) + "#__INK__", text)     # white text on dark -> ink
    text = _ontext.sub(lambda m: m.group(1) + "#fff", text)             # dark text on gold -> white on purple
    text = text.replace("#__INK__", INK)
    text = _black.sub(lambda m: f"rgba(45, 35, 110, {round(float(m.group(1)) * 0.35, 3)})", text)
    def hx(m):
        k = m.group(1).lower()
        if k in HEX:
            return "#" + HEX[k]
        inv = _invert(k)
        return "#" + inv if inv else m.group(0)
    text = _anyhex.sub(hx, text)
    return _rgb.sub(_r, text)


# ---- CSS: surfaces and text become variables, so dark mode only has to change the variables
VAR = {}
for k in ("0b0d14", "0c0e13", "0e1117", "0f1117", "1e1e1e"): VAR[k] = "var(--z-bg)"
for k in ("12151c", "14171f", "151922", "161a23", "242424", "262626"): VAR[k] = "var(--z-card)"
for k in ("1b2030", "1c2029", "222733", "2a2a2a", "303030"): VAR[k] = "var(--z-card2)"
for k in ("2d3340", "363636", "3a4252", "474747", "5a5a5a"): VAR[k] = "var(--z-line2)"
for k in ("e6e8ee", "f8fafc", "e8ebf2", "dadada", "e2e8f0", "cbd5e1", "c9ced8", "d1d5db"): VAR[k] = "var(--z-ink)"
for k in ("b3b3b3", "a3abb9", "9aa3b2", "94a3b8", "8b93a7"): VAR[k] = "var(--z-muted)"
for k in ("6b7386", "666666", "64748b", "475569"): VAR[k] = "var(--z-faint)"
VRGB = {"255,255,255": "var(--z-ov)", "15,17,23": "var(--z-card-rgb)", "18,21,28": "var(--z-card-rgb)", "20,23,31": "var(--z-card-rgb)", "10,12,18": "var(--z-bg-rgb)"}
_url = re.compile(r"url\([^)]*\)")


def _bucket(h):
    import colorsys
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    _, l, sat = colorsys.rgb_to_hls(r, g, b)
    if (sat > 0.28 and 0.15 < l < 0.85) or h in ("ffffff", "000000"):
        return None
    return "var(--z-card2)" if l < 0.3 else "var(--z-ink)" if l > 0.7 else "var(--z-muted)"


def remap_css(text):
    out, last = [], 0
    for m in _url.finditer(text):
        out.append(_remap_css_part(text[last:m.start()])); out.append(m.group(0)); last = m.end()
    out.append(_remap_css_part(text[last:]))
    return "".join(out)


def _remap_css_part(text):
    text = _white_text.sub(lambda m: m.group(1) + "var(--z-ink)", text)
    text = _ontext.sub(lambda m: m.group(1) + "#fff", text)
    text = _black.sub(lambda m: f"rgba(var(--z-shadow-rgb), {round(float(m.group(1)) * 0.35, 3)})", text)

    def hx(m):
        k = m.group(1).lower()
        if k in VAR:
            return VAR[k]
        if k in HEX:
            return "#" + HEX[k]
        b = _bucket(k)
        return b or m.group(0)
    text = _anyhex.sub(hx, text)

    def rg(m):
        k = f"{m.group(1)},{m.group(2)},{m.group(3)}"
        if k in VRGB:
            return VRGB[k]
        return _r(m)
    return _rgb.sub(rg, text)


def remap_bytes(rel, data):
    if not rel.endswith((".css", ".js")) or "/vendor/" in rel or rel.endswith(("remaster.css", "remaster.js")) or re.search(r"_Scripts/z[a-z]+/", rel) or "model3d" in rel or "mol3d" in rel:
        return data
    if rel.endswith(".css"):
        return remap_css(data.decode("utf-8")).encode("utf-8")
    return remap(data.decode("utf-8")).encode("utf-8")
