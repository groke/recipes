---
name: grid-it
description: Add a recipe to this recipe collection and its website, with a Cooking for Engineers style grid (tabular recipe), from a pasted recipe or a recipe URL, and push it. Use this whenever the user pastes a recipe, shares a recipe link, or says "grid it", "add this recipe", "save this recipe", or "put this on the recipe site", even if they don't mention the grid.
---

# grid-it

One recipe becomes one `.md` file in this repo, listed in `README.md`, built into `site/`, and
pushed on top of the latest collection.

## The finished recipe

**Where it goes.** One of the existing top-level folders (Appetizers, Bread, Breakfast, Desserts,
Drinks, Main Dishes, Marinades and Sauces, Other, Salads, Side Dishes, Soups and Stews), never a
new one. The file name is the recipe title without the characters Windows forbids
(`: / \ * ? " < > |`), like `Desserts/Lemon Bars.md`. The subcategory is one the collection
already uses. When the category is a toss-up, pick the likeliest and say so in the report.

**What it looks like.** Like the existing files; `Main Dishes/Chicken Shawarma.md` is a good model:

````markdown
# Title

![Title](<Title.jpg>)          ← only if a photo is saved

Optional one-line description, in your own words (only if the source has one).

**Cuisine:** Thai · **Serves:** 4 · **Prep:** 15 min · **Cook:** 30 min · **Total:** 45 min

**Source:** <https://example.com/recipe>      ← only for URLs

## Ingredients

- one bullet per ingredient, from the source
  (if the source groups them, use `### Dough`, `### Glaze` subheadings)

## Directions

1. numbered steps (see the wording rule below)

## Notes                         ← only if the source has a notes section

## Grid

```yaml
(the grid tree, step 5)
```

---

Subcategory: Cookies and Bars
Tags: vegetarian, oven, sweet, warm
````

- `**Cuisine:**` is optional. `**Serves:**`, `**Prep:**`, `**Cook:**` and `**Total:**` are always
  there, `0 min` when unknown. Rising, chilling and marinating count only toward Total.
- **Wording.** From a URL, the Directions and description are in your own words, shorter than
  the source, keeping every step, time and temperature: a site's recipe text is its author's
  writing. Ingredient lists are plain facts, kept close to the source with clutter tidied. Pasted
  text keeps the user's own wording.
- **Tags** come only from `TAGS` in `build_site.py`, comma-separated, on the line after
  Subcategory. Use the ones that apply:
  - main ingredient: `chicken` (any poultry), `beef`, `pork`, `seafood`, or `vegetarian` (no
    meat or fish)
  - how it's cooked: `instant-pot`, `slow-cooker`, `grill` (smoker too), `oven`, `stovetop`,
    `fried`, `no-cook`
  - `quick`: ready in about 30 minutes start to finish, chilling, marinating and rising included
  - taste: `sweet`, `savory`, `spicy` (only when clearly hot)
  - served: `cold` or `warm`; neither for spice mixes and sauces
  - `keto` only when low-carb by design; `make-ahead` only when it keeps, freezes or is made ahead
- No BigOven links. The user removed them on purpose.

**The grid** holds the short, cleaned-up version of the steps. Its format is documented at the top
of `build_site.py`; `Desserts/Oreo Balls.md` (one part) and `Main Dishes/Coconut Popcorn Chicken
with sauces.md` (several parts and setup rows) show it in use. A good grid:

- puts preheating, greasing or lining a pan and other before-cooking work in `setup:`, with a
  preheat row whenever the source gives a baking temperature;
- lists each step's inputs in the order they're used, so ingredient rows come out in use order;
- uses short imperative step text with times and temperatures in it ("Cream together", "Bake
  375°F 8 min", "Toss to coat");
- turns an ingredient that appears only in the directions (a garnish, a sauce item) into a row,
  with no amount if the source gives none;
- splits an ingredient used in two places into two rows ("3/4 cup sugar", "rest of the sugar"),
  each feeding one step;
- moves tips, serving ideas and background ("doubled from the original", "serve with naan") into
  the grid's `notes:`, leaving them in Directions too;
- gives separate components (a sauce, a glaze, a filling) their own part with an `id`, used by id
  in a later step;
- stays within 5 step columns, a printed page's width, by splitting a long chain at a natural
  break into a part with an `id`.

`python build_site.py` checks the tags and the grid, and the recipe is done when it ends with
`0 failed the check`.

## Rules

- Start from the latest collection. If pulling fails, tell the user what git said and stop; never
  stash, reset or force anything.
- From a URL, the recipe comes from the page; most sites embed a JSON-LD `Recipe` object that is
  cleaner than the visible text. If there is no recipe or the fetch fails, say so and stop. Never
  fill in a recipe from memory.
- If a recipe with that name exists, ask before changing anything.
- Ask before downloading a photo, naming the file and the site. With a yes it is saved as
  `<Category>/<Title>.jpg`, JPEG at the original size; the build makes its own resized copy.
- `README.md` lists the recipe under its category in alphabetical order, and the `N recipes.`
  count goes up by one.
- The commit holds only this recipe's files and `README.md`, never `site/`, which is generated. Its
  message is one line in the repo's style ("Add Lemon Bars"), with no body or trailers. If the push
  is rejected, pull once and push again; if it still fails, report what git said.

## Report

Briefly: the file path and its page (`site/<Category>/<Title>.html`), the category, subcategory
and tags, every judgment call (ingredients added or split, lines moved to notes, parts split for
width, wording invented because the source gave none), and the commit that was pushed.
