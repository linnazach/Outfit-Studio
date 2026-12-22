# Outfit Studio

A rule-based outfit recommender built with Python. Pick one or two pieces from a digital wardrobe and get up to three styled looks, ranked by how well the pieces work together.

**Live demo:** https://linnazach.github.io/outfit-studio/
**Portfolio:** https://linnazach.github.io/projects.html

Part of my Computer Science × Fashion Tech portfolio.

## How it works

Every look is made of five slots: top, bottom, shoes, outerwear and bag. When you choose a piece, it is locked into its slot and the app generates every possible combination for the remaining slots (`itertools.product`). Each combination is then scored by a set of rules that I wrote after styling real outfits by hand.

| Rule | What it checks | Points |
|---|---|---|
| Colour | Number of accent (non-neutral) colours | 0–1 accents: +3, 2: +1, 3 or more: −3 |
| Style | Gap between casual, formal and evening pieces | same level: +3, one step: +1, two steps: −3 |
| Pattern | Number of bold patterns (checked, embellished) | none: +3, one: +1, two or more: −3 |
| Clashes | Colour pairs I would never wear together | −10 (grey + brown, red + green) |

The maximum score is 9, and only looks scoring above 5 are shown. The top three are chosen so that no two looks share the same top, bottom or shoes. Outerwear and bags may repeat.

If nothing passes the threshold, the app says so instead of showing a weak match.

## Tech

- **Python** for the data model (`dataclass`), scoring and recommendation logic
- **PyScript** to run the Python directly in the browser, so the project is fully static and needs no server
- **HTML and CSS**, styled to match the rest of my portfolio

## Run it locally

PyScript needs the files to be served over HTTP, so opening `index.html` by double-clicking will not work.

```bash
git clone https://github.com/linnazach/outfit-studio.git
cd outfit-studio
python3 -m http.server
```

Then open http://localhost:8000.

## Project structure

```
wardrobe.html     page structure
wardrobe.css   styling
wardrobe.py    wardrobe data, scoring rules, recommendations, UI wiring
wardrobe/      product images (PNG with transparent background)
```

## Design decisions

- **Rules instead of machine learning.** With a small wardrobe and no training data, explicit rules are easier to explain, test and adjust. Each rule came from an outfit I would or would not wear.
- **Scoring the whole outfit, not pairs.** Rules such as "only one bold pattern" only make sense across the full look.
- **Hard filter on top of scoring.** Low-scoring looks are removed rather than ranked last, which keeps the results confident.

## Limitations and next steps

- The rules only know colour, style level and pattern, so they cannot judge silhouette, proportions or fabric.
- The wardrobe is hard-coded. Next: let users upload their own pieces and tag them automatically from the photo.
- Add weather and occasion filters.
- Collect ratings from friends to tune the scores.

## Development notes

I designed the rules and wrote the scoring logic myself. AI assistance (Claude, Copilot) was used for explanations, code review and the first version of the page layout.

