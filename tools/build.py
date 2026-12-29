"""Makes everything that is made from the profiles.

    python tools/build.py readme     the list in README.md
    python tools/build.py site       _site/ – what emkay.ai/profiles/ serves (needs segno for the QR codes)

The profiles are profiles/<id>.json, in the order of order.json (one that isn't there comes last in its
group). What the gallery says is texts/<language>.json; p_<id>_n and p_<id>_d there are a profile's name
and description in that language. Without them the profile's own English is used.
"""
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP = "https://app.emkay.ai/"
LANGUAGES = {"en-US": "English", "da-DK": "Danish"}      # those a profile is tied to
START, END = "<!-- profiles: made by tools/build.py -->", "<!-- /profiles -->"


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def profiles():
    """Every profile, group by group."""
    order = read("order.json")
    found = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "profiles").glob("*.json"))]
    place = {i: n for n, i in enumerate(order["order"])}
    found.sort(key=lambda p: (order["groups"].index(p["group"]), place.get(p["id"], 999)))
    return order["groups"], found


def skills(p):
    s = p.get("skills") or {}
    return [*s.get("only", []), *s.get("add", [])]


def index():
    """What the gallery and Emkay read: every profile, without what only a start needs."""
    groups, found = profiles()
    return {"groups": groups, "setups": [
        {"id": p["id"], "group": p["group"], "icon": p.get("icon"), "name": p["name"],
         "description": p["description"], "base": p.get("base", "full"), "persist": p.get("persist", "once"),
         "age": p.get("age"), "terminal": bool(p.get("terminal")), "skills": skills(p)} for p in found]}


def plain(html):
    """A text of the gallery as Markdown."""
    html = re.sub(r"</?code>", "`", html)
    html = re.sub(r"</?b>", "**", html)
    return re.sub(r"<[^>]+>", "", html).replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")


def table():
    en = read("texts/en.json")
    groups, found = profiles()
    out = []
    for g in groups:
        mine = [p for p in found if p["group"] == g]
        if not mine:
            continue
        out += [f"### {plain(en[f'g_{g}'])}", "", plain(en[f"g_{g}_p"]), "",
                "| | Profile | What it is | Good to know | |", "|---|---|---|---|---|"]
        for p in mine:
            k = p["id"].replace("-", "_")
            name, what = en.get(f"p_{k}_n") or p["name"], en.get(f"p_{k}_d") or p["description"]
            facts = [f"age {p['age']}" if p.get("age") else "", "Emkay Light" if p.get("base") == "light" else "",
                     "fresh for each person" if p.get("persist") == "never" else "", "terminal" if p.get("terminal") else "",
                     f"always in {LANGUAGES.get(p['lang'], p['lang'])}" if p.get("lang") else "", f"runs in Emkay {p['emkay']}" if p.get("emkay") else ""]
            cells = [p.get("icon", ""), f"[{name}](profiles/{p['id']}.json)", plain(what),
                     ", ".join(f for f in facts if f), f"[Start]({APP}?setup={p['id']})"]
            out.append("| " + " | ".join(c.replace("|", "\\|") for c in cells) + " |")
        out.append("")
    return "\n".join(out)


def readme():
    f = ROOT / "README.md"
    text = f.read_text(encoding="utf-8")
    a, b = text.index(START) + len(START), text.index(END)
    f.write_text(f"{text[:a]}\n\n{table()}\n{text[b:]}", encoding="utf-8")


def site():
    import segno
    out = ROOT / "_site"
    shutil.rmtree(out, ignore_errors=True)
    (out / "qr").mkdir(parents=True)
    shutil.copy(ROOT / "site" / "index.html", out)
    texts = {l: read(f"texts/{l}.json") for l in read("texts/languages.json")}
    (out / "texts.js").write_text(f"const TEXTS = {json.dumps(texts, ensure_ascii=False)};\n", encoding="utf-8")
    (out / "index.json").write_text(json.dumps(index(), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for p in profiles()[1]:
        shutil.copy(ROOT / "profiles" / f"{p['id']}.json", out)
        # no language in it: the device it is scanned on uses its own
        segno.make(f"{APP}?setup={p['id']}", error="m").save(
            str(out / "qr" / f"{p['id']}.svg"), scale=4, border=2, xmldecl=False, svgns=True)


if __name__ == "__main__":
    {"readme": readme, "site": site}[sys.argv[1]]()
