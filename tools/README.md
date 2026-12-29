# Adding a talk

Everything on the front page that changes from talk to talk is built from `talks.json` by `tools/gen.py`: the poster, the tickets, the section headers, the tech strips, the list of talks and the photo strip. The prose is written by hand and the generator leaves it alone.

## The three steps

1. Add an entry to the `talks` list in `talks.json`. Copy an existing one and change it.
2. Put a photo from the night in `assets/photos/` and point `photo` at it. A talk with no photo still gets a ticket, with its number where the photo would be.
3. Run the generator from anywhere in the repo:

```bash
python3 tools/gen.py
```

The first run for a new talk also creates `talks/<folder>/README.md` with the ticket at the top and a few empty sections. Fill those in, and run the command again whenever you add a `## Heading` so it gets its header image.

## What goes in an entry

| Field | Needed | What it is |
|---|:-:|---|
| `id` | yes | Short name used for the artwork files, such as `sentivest` |
| `folder` | yes | Folder name under `talks/` |
| `title` | yes | The talk title |
| `tagline` | yes | One sentence for the ticket |
| `date` | yes | `YYYY-MM-DD`. Talks are numbered in date order |
| `event` | yes | The meetup or conference |
| `venue` | no | Where it was held, shown after the event |
| `host` | no | Short name for the photo caption, such as `Investec` |
| `subtitle` | no | The bold line under the ticket on the talk page |
| `weekday` | no | `true` to show the day of the week |
| `photo`, `photo_alt` | no | Path to the photo and its description |
| `crop` | no | `[x, y, width, height]` in photo pixels. Without it the middle of the photo is used |
| `gamma` | no | Above 1 brightens a dark photo, for example `1.35` |
| `motif` | no | `graph`, `fan` or `chain`. Anything else gets the microphone |
| `colour` | no | A hex colour. Without it the talk takes the next colour in the palette |
| `title_lines` | no | Two strings, if the automatic line break on the ticket is not the one you want |
| `links` | no | Pairs of label and URL for the list on the front page |
| `stack` | no | Pairs of label and value for the tech strip |

## What the front page does as the list grows

- The poster shows the latest three talks and counts the rest in its footer.
- The front page shows a full ticket for the latest three. Every talk stays in the list underneath, and years before the latest one fold away.
- The photo strip shows the latest three talks that have a photo.

These limits are `HERO_ROWS` and `HUB_TICKETS` at the top of `gen.py`, next to the colour palette.

## Things to know

- The generator needs macOS with the Swift compiler (it comes with the Xcode command line tools) and Python 3. Nothing else is installed.
- It rewrites only what sits between the `<!-- gen:...:start -->` and `<!-- gen:...:end -->` comments, plus the heading lines. Do not edit inside those comments, change `talks.json` instead.
- Artwork that no talk or heading uses any more is deleted from `assets/tickets`, `assets/headers` and `assets/stacks`.
- A new motif is one function in `gen.py` that draws inside a 200 by 130 box, added to `MOTIFS`.
