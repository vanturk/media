"""Turn a design system's tokens.json into one CSS file of custom properties:

    python3 scripts/build-tokens.py <path to tokens.json> tokens/generic.css

tokens.json is the Generic design system's (a private Claude artifact: download project/tokens.json
first). Each typeface named in type.families that fonts/fonts.json lists gets an @import of its
Fontshare or Google link, so linking the CSS file loads the faces too.
"""
import json, pathlib, re, sys, datetime

src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
ROOT = pathlib.Path(__file__).resolve().parent.parent
t = json.loads(src.read_text())
fonts = {f["name"]: f["url"] for f in json.loads((ROOT / "fonts" / "fonts.json").read_text())["fonts"]}

def value(v):
    if isinstance(v, dict):                      # per theme: the first theme is the default
        v = v[t["color"]["themes"][0]["id"]]
    m = re.fullmatch(r"\{(.+)\}", v)             # an alias of another token
    return f"var(--{m.group(1)})" if m else v

families = t["type"]["families"]
imports = []
for stack in families.values():
    first = stack.split(",")[0].strip().strip('"')
    if first in fonts and fonts[first] not in imports:
        imports.append(fonts[first])

lines = [f"/* {t.get('name', 'Design system')} tokens, generated from its tokens.json on {datetime.date.today()}"
         " by scripts/build-tokens.py. Edit the design system, then regenerate; don't edit this file. */"]
lines += [f'@import url("{u}");' for u in imports]
lines += ["", ":root {", "  /* Type */"]
lines += [f"  --font-{k}: {v};" for k, v in families.items()]
for key, title in [("fontSize", "Font sizes"), ("spacing", "Spacing"), ("radius", "Radius"), ("layout", "Layout")]:
    if key in t:
        lines += ["", f"  /* {title} */"] + [f"  --{x['name']}: {x['value']};" for x in t[key]["tokens"]]
lines += ["", "  /* Colour */"] + [f"  --{x['name']}: {value(x['value'])};" for x in t["color"]["tokens"]]
lines += ["}", ""]
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text("\n".join(lines))
print(out, len(t["color"]["tokens"]), "colours,", len(imports), "font links")
