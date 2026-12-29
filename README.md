# <img src='https://raw.githubusercontent.com/emkay-voice/design/main/icons/profiles.png' card_color='#000000' width='50' height='50' style='vertical-align:bottom'/> Emkay profiles

Ready-made Emkays, each set up for something: a demo for the family, the teachers as a six-year-old
meets them, a kiosk for a reception. One link starts one, in its own storage, so **your own Emkay
isn't touched**. The gallery with all of them, in 14 languages and with QR codes, is
**[emkay.ai/profiles](https://emkay.ai/profiles/)**. Made for [Emkay](https://emkay.ai).

## The profiles

<!-- profiles: made by tools/build.py -->

### Demos

The fun things, chosen by age – because what is fun at 6 isn't at 40.

| | Profile | What it is | Good to know | |
|---|---|---|---|---|
| 🎉 | [The whole family](profiles/demo-family.json) | Karaoke, the jam band, fairy tales, Yatzy, drawing and a space adventure. |  | [Start](https://app.emkay.ai/?setup=demo-family) |
| 🧸 | [For kids](profiles/demo-kids.json) | Ludo, snakes and ladders, Pixman, drawing and maths practice. | age 8 | [Start](https://app.emkay.ai/?setup=demo-kids) |
| ♟️ | [For grown-ups](profiles/demo-grown-ups.json) | Chess, backgammon, the calendar and lists, recipes and the exercise coach. |  | [Start](https://app.emkay.ai/?setup=demo-grown-ups) |
| 🧭 | [The tour, with a house](profiles/tour.json) | The tour from the film, to do yourself: a guide in the terminal takes you through it, one stop at a time. In English. | terminal, always in English | [Start](https://app.emkay.ai/?setup=tour) |

### School – the teachers at each level

Three made-up learners. Emkay already knows who is there, so the teachers start at the right level. Teachers a parent has to turn on are not in these.

| | Profile | What it is | Good to know | |
|---|---|---|---|---|
| 🌱 | [Sofie, 6](profiles/school-sofie-6.json) | Reading, counting and the tooth teacher at the first level. | age 6 | [Start](https://app.emkay.ai/?setup=school-sofie-6) |
| 📐 | [Mads, 12](profiles/school-mads-12.json) | Maths, languages, science and code at the middle levels. | age 12 | [Start](https://app.emkay.ai/?setup=school-mads-12) |
| 🎓 | [Holger, 20](profiles/school-holger-20.json) | How AI works, copyright and licences, space and harder maths. | age 20 | [Start](https://app.emkay.ai/?setup=school-holger-20) |

### For testers and reviewers

With the terminal beside Emkay and scripts that show what happened with each sentence – `sh ~/scripts/routing.sh`. Something wrong? `emkay debug --xray | issue`.

| | Profile | What it is | Good to know | |
|---|---|---|---|---|
| 🔍 | [Everything](profiles/review-everything.json) | Emkay with its default skills, the terminal and three scripts. | terminal | [Start](https://app.emkay.ai/?setup=review-everything) |
| 🧪 | [The children's skills](profiles/review-kids.json) | The games and teachers at age 10, with the terminal and a routing script. | age 10, terminal | [Start](https://app.emkay.ai/?setup=review-kids) |
| 🧰 | [Test – the screen and what's new](profiles/test-screen.json) | For testing Emkay's screen and the newest things: the terminal beside it, and scripts that say on the screen what is tested and what should happen – pages, faces, buttons, jokes, the jam band, stop, the sad face. | age 10, terminal, always in Danish | [Start](https://app.emkay.ai/?setup=test-screen) |
| 🧱 | [Test – Bricks](profiles/test-bricks.json) | For testing Bricks: find LEGO bricks by voice, pictures to choose from, the brick list and the order slip, and "what can I build?" – the terminal beside Emkay, and scripts that say what is tested and what should happen. Starts fresh every time. | fresh for each person, terminal, always in English | [Start](https://app.emkay.ai/?setup=test-bricks) |

### Kiosks for a public place

Fresh for each new person, settings locked, nothing kept. Put a small sign next to the screen saying what happens with what is said.

| | Profile | What it is | Good to know | |
|---|---|---|---|---|
| 🛎️ | [A reception](profiles/kiosk-reception.json) | Answers questions, the time and the weather – fresh for each person. | Emkay Light, fresh for each person | [Start](https://app.emkay.ai/?setup=kiosk-reception) |
| 📚 | [A library](profiles/kiosk-library.json) | Fairy tales, facts and quizzes – fresh for each person. | Emkay Light, fresh for each person | [Start](https://app.emkay.ai/?setup=kiosk-library) |

### Small and old devices

Emkay Light with a few everyday skills.

| | Profile | What it is | Good to know | |
|---|---|---|---|---|
| 📱 | [An old tablet or phone](profiles/small-device.json) | Emkay Light with a handful of everyday skills. | Emkay Light | [Start](https://app.emkay.ai/?setup=small-device) |

<!-- /profiles -->

## Make your own

A profile is a small JSON file: the skills, who it is for, and whether it is kept or starts over every
time. This one is a whole profile:

```json
{
 "id": "demo-space",
 "group": "demo",
 "icon": "🚀",
 "name": "Demo – space",
 "description": "The space teacher and a space adventure.",
 "age": 10,
 "skills": {
  "add": ["ovos-skill-space-teacher", "ovos-adventure-plugin-emkay-in-space"]
 }
}
```

You don't need this repo for it. Put the file anywhere on the web that lets others read it, and open
`app.emkay.ai/?setup=<its address>`. Emkay says what it will do, and asks first.
[The manual's chapter on profiles](https://emkay.ai/manual/16-profiles.html) has every field.

## Add one here

The profiles here start without asking, because Emkay trusts this repo. That is why each one is read
before it gets in.

1. Put it in `profiles/<id>.json`. The groups are `demo`, `school`, `review`, `kiosk` and `small`.
2. Open a pull request. It is checked by Emkay's own rules, and every skill is looked up on PyPI.
3. When it is merged, it is out a few minutes later: `app.emkay.ai/?setup=<id>` works, the gallery
   shows it, and the list above is written again. Emkay itself doesn't have to be built.

`order.json` says which comes first. A profile's name and description in other languages are
`p_<id>_n` and `p_<id>_d` in [texts/](texts), with `_` for `-` in the id. Without them the
profile's own English is used.

## How it works

| | |
|---|---|
| `profiles/` | the profiles |
| `texts/` | what the gallery says, one file for each language |
| `site/` | the gallery |
| `tools/check.mjs` | the check: Emkay's `web/setup.js`, and PyPI |
| `tools/build.py` | makes the list above, the gallery, `index.json` and the QR codes |

To see the gallery on your own computer:

```sh
pip install segno
python tools/build.py site
python -m http.server -d _site
```

The check also runs every night, so a skill that disappears from PyPI is noticed.

## Questions and ideas

Ask, share an idea or show what you made in [Show and tell](https://github.com/orgs/emkay-voice/discussions/categories/show-and-tell) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/profiles/issues).

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.
