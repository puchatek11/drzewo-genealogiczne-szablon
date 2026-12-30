<p align="center">
  <img src="podglad/en/baner.jpg" alt="A family tree in the browser: a fan chart of five generations of ancestors" width="100%">
</p>

<p align="center"><b>English</b> · <a href="README.pl.md">Polski</a></p>

<p align="center">
  <img src="https://img.shields.io/badge/version-1.9-a8ccf0" alt="version 1.9">
  <img src="https://img.shields.io/badge/licence-MIT-2f8f74" alt="MIT licence">
  <img src="https://img.shields.io/badge/works-offline-d9a05b" alt="works offline">
</p>

<p align="center">
  <b><a href="https://puchatek11.github.io/drzewo-genealogiczne-szablon/Drzewo.html?lang=en">▶ Live demo</a></b>
  &nbsp;·&nbsp; <b><a href="https://github.com/puchatek11/drzewo-genealogiczne-szablon/archive/refs/heads/main.zip">⬇ Download the template (ZIP)</a></b>
</p>

**A family tree you build together with AI, without taking the AI at its word.** Facts have sources, doubts stay visible, and whatever the agents find waits for your approval.

> **Language:** the page works in English and Polish. The sample family's notes and records, the table headers and the AI instructions are in Polish, and the source list covers mostly Poland. You can talk to your AI in English.

You tell the AI what you know and give it scans. It fills in the tables, and a script turns them into a single page: a tree, a migration map, a timeline and a document archive. The files stay on your computer and the finished page works offline.

**Try it now:** [open the demo in your browser](https://puchatek11.github.io/drzewo-genealogiczne-szablon/Drzewo.html?lang=en), or download the ZIP, unpack it, open `Drzewo.html` and choose English in Settings (⚙). You will see the Brzozowski family: 140 people, 8 generations, 25 places. All of them are fictional.

## What it looks like

### A map where the borders change

![Map with borders from 1800 to 2020 and the family's places](podglad/en/mapa.gif)

The family's journeys against the borders of each period since 1770, including the partitions of Poland and the occupation. Three styles: political, physical and military. A fourth one shows scans of period maps, which you download for your own area. The map covers Central Europe; places further away go on an "off the map" list.

### River of generations

![Each ancestor's life as a ribbon on a timeline](podglad/en/rzeka.jpg)

Who was alive at the same time, and how old they were.

### Scans with transcriptions

![A marriage record with the entry highlighted and its reading alongside](podglad/en/skan.jpg)

The highlighted entry, its transcription, and what the record says next to what the tree says.

### And more

| 3D constellation | Classic view |
|---|---|
| ![Everyone as a star: the lower, the earlier born](podglad/en/gwiazdozbior.jpg) | ![A classic tree with portraits](podglad/en/klasyczne.jpg) |
| **Family chronicle** | **Person card** |
| ![Documents arranged year by year](podglad/en/kronika.jpg) | ![One person's family, life timeline and sources](podglad/en/osoba.jpg) |
| **Archive** | **Statistics** |
| ![Scans and photos arranged by period](podglad/en/archiwum.jpg) | ![How many people of each family were alive in a given year](podglad/en/statystyki.jpg) |

## How it works

AI writes fluently even when it is wrong. So this template is more than a page: it comes with instructions and a team of agents in which some search and others check.

```mermaid
flowchart TB
    A["Agents search<br>and read scans"] --> B["Waiting room"]
    B --> C["Manager and critic<br>check"]
    C --> D{"Your approval"}
    D -->|yes| E["CSV tables"]
    D -->|no| F["Lead for later"]
    E --> G["Page"]
```

| Typical AI mistake | What is there to catch it |
|---|---|
| Attaches a genuine record to the wrong person | the **critic** tries to disprove the relationship. It gets the evidence without our reasoning, and it cannot change anything |
| Reads what it expects to see | for key records a fresh **reader** makes a second transcription without seeing the first |
| Guesses when it does not know | empty fields stay empty, and conclusions are labelled as conclusions |
| Searches to confirm a theory | it asks "who was Jakub's father?", not "find Wojciech, Jakub's father" |
| Says "no record" without having checked | the **research log** separates "not found" from "not checked", and keeps empty results too |
| Changes the data on its own | agents write only to a waiting room. In Claude Code a small hook also enforces this |

The hook blocks ordinary writes to the tables, not every possible route. It is a safeguard, not a guarantee, so look at the important records yourself.

- **Agents** (`.claude`, for Claude Code): three searchers (archives, press, wartime sources), a reader, a critic, and a manager who assigns the work and asks for your approval.
- **AI instructions** (`INSTRUKCJA_DLA_AI.md`): based on the Genealogical Proof Standard. They cover how much each kind of evidence is worth, where to search and how to import GEDCOM. They can be used with other AI tools too.
- **Architecture:** plain CSV tables are the only database, and one script builds the page from them. You can switch AI or redesign the page without losing data.

## What we run it on, and what came out

The template grew out of a real, private family tree. We work on it in Claude Code on a Max subscription, mostly with Opus 5.6. The cheaper Sonnet does most of the searching in indexes and newspapers.

| 22 to 30 December 2026 | |
|---|---|
| New tokens | about 344 million, including building the page and the tools |
| AI working time | about 94 hours on the clock |
| People in the tree | 493 → 1,482 |
| Full birth dates | 188 → 613 |
| Status of people | 578 confirmed, 672 probable, 232 unconfirmed |
| Research log entries | 4,930, of which 1,152 "found" and 1,370 "not found" |

An ordinary tree does not need that much. Start with a conversation and the critic.

**Going deeper is not always the goal.** One more generation back is often the most expensive and the least certain. These often give more:

- **Reviewing what you already have.** For us, 42 records from our own archive gave 132 new citations for about 250,000 tokens, while two batches of an old court book cost about 470,000 and gave nothing.
- **Going sideways:** siblings, witnesses and godparents often lead to the missing record.
- **One person's story** instead of ten new names.

## Getting started

1. Download and unpack the whole folder.
2. Give it to your AI, ideally one that works on files on your computer, such as Claude Code.
3. Paste this:

> Read INSTRUKCJA_DLA_AI.md and turn this template into my family tree. Talk to me in English. Start by asking me questions. Do not make anything up: leave unknown things empty.

To build the page yourself you need [Python](https://www.python.org/downloads/): run `python -m pip install pillow` once, then `python buduj.py` after every change. `python dawne_mapy.py` downloads scans of old maps around your family's places (between 14–24.4°E and 49–55°N).

## Privacy

`Drzewo.html` contains all the data, including living people, so do not put it online. If you keep your tree on GitHub, use a **private** repository, and download the ZIP instead of forking, because a fork of a public repository is always public. A cloud AI sees whatever you give it.

## Licence

MIT, except the map and the font. Map data: © OpenStreetMap (ODbL), OpenHistoricalMap, Natural Earth and Mapzen Terrain Tiles. Font: Hanken Grotesk (SIL OFL 1.1). Old maps downloaded by `dawne_mapy.py` come from "Mapy z przeszłości", Institute of History, Polish Academy of Sciences, under CC BY-NC 4.0 (non-commercial use only).
