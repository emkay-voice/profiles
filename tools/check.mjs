// Are the profiles right?
//
//   node tools/check.mjs <Emkay's web/setup.js>
//
// Every profile goes through Emkay's own check, so what passes here starts there. Emkay leaves
// out what it doesn't understand; here that is an error, since somebody meant something by it.
// Then each skill is looked up on PyPI (or GitHub), where Emkay will fetch it from.
import { readFileSync, readdirSync } from "node:fs";
import { pathToFileURL } from "node:url";
import { resolve } from "node:path";

const { check, GITHUB } = await import(pathToFileURL(resolve(process.argv[2])));
const root = new URL("..", import.meta.url);
const read = (f) => JSON.parse(readFileSync(new URL(f, root), "utf8"));
const wrong = [];
const wanted = new Map();        // a skill -> the profiles that ask for it
const { groups, order } = read("order.json");
const files = readdirSync(new URL("profiles/", root)).filter((f) => f.endsWith(".json"));
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);

for (const f of files) {
  const say = (what) => wrong.push(`${f}: ${what}`);
  let raw;
  try { raw = read(`profiles/${f}`); } catch (e) { say(`not JSON – ${e.message}`); continue; }
  if (raw.id !== f.slice(0, -5)) say(`its id is "${raw.id}", not the file's name`);
  if (raw.id === "index") say("index is the list's own name");
  for (const k of ["name", "description", "icon"]) if (!raw[k]) say(`no ${k}`);
  if (!groups.includes(raw.group)) say(`the group is "${raw.group}"; it is one of ${groups.join(", ")}`);
  try {
    const got = check(raw, true);
    for (const [k, v] of Object.entries(raw)) if (!same(got[k], v)) say(`Emkay doesn't take "${k}" as it is written`);
    for (const p of [...(raw.skills?.only || []), ...(raw.skills?.add || [])]) wanted.set(p, [...(wanted.get(p) || []), f]);
  } catch (e) { say(`Emkay says no: ${e.message}`); }
}
for (const id of order) if (!files.includes(`${id}.json`)) wrong.push(`order.json: there is no ${id}`);

const en = Object.keys(read("texts/en.json"));
for (const l of read("texts/languages.json")) {
  const missing = en.filter((k) => !k.startsWith("p_") && !(k in read(`texts/${l}.json`)));
  if (missing.length) wrong.push(`texts/${l}.json: missing ${missing.join(", ")}`);
}

async function there(url) {
  for (let i = 0; ; i++) {
    const r = await fetch(url).catch(() => null);
    if (r?.ok || r?.status === 404 || i === 3) return r?.ok ? r : r?.status === 404 ? null : { unsure: true };
    await new Promise((ok) => setTimeout(ok, 2000 * (i + 1)));
  }
}
for (const [spec, by] of wanted) {
  const gh = GITHUB.exec(spec);
  const [, name, exact] = /^([A-Za-z0-9._-]+)(?:==(.+))?/.exec(spec) || [];
  const url = gh ? `https://github.com/${gh[1]}/${gh[2]}` : `https://pypi.org/pypi/${name}/${exact ? `${exact}/` : ""}json`;
  const r = await there(url);
  if (!r) wrong.push(`${by.join(", ")}: there is no ${spec}`);
  else if (r.unsure) console.log(`couldn't look up ${spec}`);
}

if (wrong.length) { console.error(wrong.map((w) => `✗ ${w}`).join("\n")); process.exit(1); }
console.log(`${files.length} profiles, ${wanted.size} skills and plugins: all right`);
