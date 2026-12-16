# The Dragon Mist Cookbook

Source repository for [The Dragon Mist Cookbook](https://dragonmistforge.com/recipes/), a family recipe collection originally exported from BigOven. Each recipe is a Markdown file with a Cooking for Engineers–style YAML `## Grid` and a `Tags:` line. `build_site.py` validates every recipe and compiles the collection into a searchable, printable static HTML/CSS site.

## How it is put together

- **11 category folders** (`Appetizers`, `Bread`, `Breakfast`, `Desserts`, `Drinks`, `Main Dishes`, `Marinades and Sauces`, `Other`, `Salads`, `Side Dishes`, `Soups and Stews`) hold `.md` recipes and optional companion `<Title>.jpg` photos.
- **`build_site.py`** reads every `<Category>/*.md` file and builds `site/`:
  - Validates each recipe's `## Grid` YAML: single root part, ordered step and part references, every ingredient/step/sub-part used once, and at most 5 step columns so tables fit a printed letter page.
  - Validates `Tags:` against its 20-tag vocabulary (`TAGS`).
  - Resizes companion `.jpg` photos to 800px wide into `site/img/<Category>/`.
  - Renders `site/style.css`, printable per-recipe HTML pages (hiding the original `## Directions` prose inside `<details>` when a grid is present), `site/index.html` with live title/tag search, category tabs, tag filter chips, `#tag=` links, and a `+ Add recipe` link, and `site/add.html` with the live categories, subcategories, and tags injected.
- **`add.html`** is the family web form for submitting new recipes from a URL or pasted text. It talks to the `/api/recipes/*` Cloudflare Worker endpoints in `dragonmistforge/dragonmistforge.com` (passcode-gated, powered by Anthropic Claude Sonnet, validated against the same grid/tag rules, and committed straight to `main`).
- **`.claude/skills/grid-it/SKILL.md`** defines the `/grid-it` Claude Code skill for adding a new recipe from pasted text or a URL, writing the Markdown and YAML grid, checking the build, and pushing without committing `site/`. The Worker also bundles this file at build time so the web importer follows the same rules.

```mermaid
flowchart LR
  web["Web form (dragonmistforge.com/recipes/add)"]
  worker["Cloudflare Worker (/api/recipes/* + Anthropic Sonnet)"]
  src["groke/recipes (Category/Title.md + .jpg)"]
  build["dragonmistforge.com build.sh (--remote submodule + build_site.py)"]
  cf["Cloudflare (dragonmistforge.com/recipes/)"]
  web --> worker --> src
  worker -. "Deploy Hook" .-> build
  src --> build --> cf
```

## Setup and usage

Requires Python 3 and three packages:

```bash
pip install markdown pillow pyyaml
```

Build the static site and validate all grids and tags:

```bash
python3 build_site.py
```

The script exits non-zero if any recipe fails validation. Preview the built site locally:

```bash
python3 -m http.server -d site 8000
```

### Adding a recipe

- **On the website:** open `https://dragonmistforge.com/recipes/add`, enter the family passcode, paste a recipe URL or text (with an optional photo), review the generated grid, and save. The Worker commits `<Category>/<Title>.md` (and optional `<Title>.jpg`) directly to `main` and triggers a Cloudflare rebuild.
- **With Claude Code:** run `/grid-it` and paste the recipe text or a recipe URL.
- **Manually:** add `<Category>/<Title>.md` (and an optional `<Title>.jpg`) inside one of the 11 existing category folders and run `python3 build_site.py` until it reports `0 failed the check`.

Never commit `site/`. It is gitignored and rebuilt during deploy.

### Publishing

`dragonmistforge/dragonmistforge.com` builds with `git submodule update --remote recipes-src`, pulling the latest `main` of this repo on every Cloudflare deploy. Saving a recipe from the web UI automatically triggers the Cloudflare Deploy Hook (`DEPLOY_HOOK_URL`). After pushing changes manually or with `/grid-it`, trigger a Cloudflare build (or POST to the Deploy Hook) to publish them.

## Interactions with other repos

`dragonmistforge/dragonmistforge.com` includes this repository as a git submodule at `recipes-src/` tracking `main`. On Cloudflare, its `build.sh` (wired through `wrangler.toml`) runs `build_site.py`, generates `src/generated-meta.js` from `recipes-src/` (`TAGS`, categories, subcategories, and `SKILL.md`), serves the static site at `https://dragonmistforge.com/recipes/`, and runs the Worker API at `/api/recipes/*` (configured with Worker secrets `FAMILY_PASSCODE`, `ANTHROPIC_API_KEY`, `GITHUB_TOKEN`, and `DEPLOY_HOOK_URL`). The generated cookbook header links back to `https://dragonmistforge.com`.
