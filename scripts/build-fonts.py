"""Rebuild fonts/fonts.json, the list behind the gallery's Fonts view:

    python3 scripts/build-fonts.py

No font files live in this repo. Every Fontshare font loads from Fontshare's API; the few extras
(EXTRA below) load from Google Fonts. Needs curl.
"""
import json, pathlib, re, subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://api.fontshare.com/v2"
LICENSE = {"itf_ffl": "ITF Free Font License", "sil_ofl": "SIL Open Font License"}

# Fontshare fonts left out on purpose (removed from Kayhan's library on 2026-12-12)
SKIP = {"fira-sans"}

# Fonts that aren't on Fontshare
EXTRA = [{"name": "Mona Sans", "slug": "mona-sans", "category": "Sans", "source": "Google Fonts",
          "url": "https://fonts.googleapis.com/css2?family=Mona+Sans:wdth,wght@75..125,200..900&display=swap",
          "weights": "200–900", "italic": False, "variable": True, "license": "SIL Open Font License"}]

def get(url):
    return subprocess.run(["curl", "-sSL", "--fail", "--max-time", "60", url],
                          check=True, capture_output=True).stdout

def category(f):
    if "mono" in f["name"].lower():
        return "Mono"
    first = f["category"].split(",")[0].strip()
    return {"Handwritten": "Script"}.get(first, first)

def clean_url(slug, name, codes):
    """Fontshare's CDN has stale copies of some exact URLs that also carry an unrelated family.
    The same request with the styles in another order is fine, so try orders until one loads only
    this family. No &display=swap: it is Fontshare's default, and URLs with it were the stale ones."""
    tries = [sorted(codes), sorted(codes, reverse=True)] + [codes[i:] + codes[:i] for i in range(1, len(codes))]
    for order in tries:
        url = f"{API}/css?f[]={slug}@{','.join(str(c) for c in order)}"
        css = get(url).decode()
        if set(re.findall(r"font-family:\s*'([^']+)'", css)) == {name}:
            return url
    print("warning: every Fontshare URL for", name, "also loads another family")
    return f"{API}/css?f[]={slug}@{','.join(str(c) for c in sorted(codes))}"

fonts = []
for f in json.loads(get(f"{API}/fonts?offset=0&limit=500"))["fonts"]:
    if f["slug"] in SKIP:
        continue
    styles = f["styles"]
    var = [s for s in styles if s["is_variable"]]
    codes = [s["weight"]["number"] for s in (var or styles)]   # variable files cover every weight
    nums = sorted({s["weight"]["weight"] for s in styles if not s["is_variable"]})
    fonts.append({"name": f["name"], "slug": f["slug"], "category": category(f), "source": "Fontshare",
                  "url": clean_url(f["slug"], f["name"], codes),
                  "weights": f"{nums[0]}–{nums[-1]}" if len(nums) > 1 else str(nums[0]),
                  "italic": any(s["is_italic"] for s in styles), "variable": bool(var),
                  "license": LICENSE.get(f["license_type"], f["license_type"])})

fonts += EXTRA
fonts.sort(key=lambda x: x["name"].lower())
out = ROOT / "fonts" / "fonts.json"
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps({
    "note": "No font files are hosted here: each url loads the font from Fontshare's or Google's servers. "
            "ITF Free Font License fonts are for your own sites only; a client needs their own copy from fontshare.com.",
    "fonts": fonts}, indent=1, ensure_ascii=False) + "\n")
print(len(fonts), "fonts:", sum(f["source"] == "Fontshare" for f in fonts), "from Fontshare,",
      sum(f["source"] != "Fontshare" for f in fonts), "other")
