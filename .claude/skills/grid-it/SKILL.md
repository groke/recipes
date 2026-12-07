---
name: grid-it
description: Add a recipe to the D:\recipes collection and its local website, with a Cooking for Engineers style grid (tabular recipe). Takes a pasted recipe or a recipe URL, pulls the repo, writes the recipe's .md file with its grid YAML, updates README.md, rebuilds site/, then commits and pushes. Use this whenever the user pastes a recipe, shares a recipe link, or says "grid it", "add this recipe", "save this recipe", or "put this on the recipe site" — even if they don't mention the grid.
---

# grid-it

Turn one recipe into a `.md` file in this repo, with a grid tree, rebuild the site, and push. Run everything from the repo root (`D:\recipes`).

## 1. Pull

Run `git pull` first, so the new recipe lands on top of the latest collection. If the pull fails (conflict, no network, uncommitted changes in the way), tell the user what git said and stop. Don't stash, reset, or force anything.

## 2. Get the recipe

- **Pasted text:** use it as given.
- **URL:** fetch the page and read the recipe from it. Most recipe sites embed a JSON-LD `Recipe` object (`recipeIngredient`, `recipeInstructions`, `recipeYield`, `prepTime`, `cookTime`, `totalTime`, `recipeCuisine`, `image`), which is cleaner than the visible page. Keep the URL for the `**Source:**` line.

If the page has no recipe, or the fetch fails, say so and stop. Don't fill in a recipe from memory.

## 3. Pick the place

- **Category** is one of the existing top-level folders (Appetizers, Bread, Breakfast, Desserts, Drinks, Main Dishes, Marinades and Sauces, Other, Salads, Side Dishes, Soups and Stews). Don't create new folders.
- **Subcategory**: reuse an existing one. List them with `grep -h "^Subcategory" */*.md | sort | uniq -c`.
- **File name** is the recipe title, e.g. `Desserts/Lemon Bars.md`. Leave out characters Windows forbids in file names (`: / \ * ? " < > |`). If a recipe with that name exists, ask the user before changing anything.
- If the category is a toss-up, pick the likeliest and name it in your report, rather than stopping to ask.

## 4. Write the .md file

Match the existing files. `Main Dishes/Chicken Shawarma.md` is a good model. Layout:

````markdown
# Title

![Title](<Title.jpg>)          ← only if a photo is saved (step 6)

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

- `**Cuisine:**` is optional. `**Serves:**`, `**Prep:**`, `**Cook:**`, and `**Total:**` are always there. Use `0 min` when a time is unknown. Rising, chilling, and marinating time counts only toward Total.
- **Wording:** for a URL, write the Directions and the description in your own words, shorter than the source, and keep every step, time, and temperature. A website's recipe text is the author's writing, so don't copy it word for word. Ingredient lists are plain facts: keep them close to the source, only tidying clutter such as doubled brackets. For pasted text, keep the user's own wording.
- **Tags:** pick only from `TAGS` in `build_site.py`, comma-separated, on the line after Subcategory. The build rejects any other tag. Use the tags that apply:
  - main ingredient: `chicken` (any poultry), `beef`, `pork`, `seafood`, or `vegetarian` (no meat or fish)
  - how it's cooked: `instant-pot`, `slow-cooker`, `grill` (smoker too), `oven`, `stovetop`, `fried`, `no-cook`
  - `quick`: ready in about 30 minutes start to finish; chilling, marinating and rising count against it
  - taste: `sweet`, `savory`, `spicy` (only when clearly hot)
  - served: `cold` or `warm`; skip both for spice mixes and sauces
  - `keto` only when the recipe is low-carb by design; `make-ahead` only when it keeps, freezes or is made ahead
- The grid holds the short, cleaned-up version of the steps.
- Never add BigOven links. The user removed them on purpose.

## 5. Write the grid tree

The format is documented at the top of `build_site.py`. Read it, and look at the `## Grid` block in two existing recipes before writing one: `Desserts/Oreo Balls.md` (one part) and `Main Dishes/Coconut Popcorn Chicken with sauces.md` (several parts and setup rows).

How to turn a recipe into a tree:

- **Setup rows:** preheating, greasing or lining a pan, and other things done before cooking go in `setup:`. If the source only gives a baking temperature, add the preheat row anyway.
- **Steps:** each step combines its inputs. Its `with:` list sets the row order, so list inputs in the order they are used. The ingredient rows then come out in use order, whatever order the source listed them in.
- **Step text:** short and imperative, like "Cream together", "Bake 375°F 8 min", or "Toss to coat". Put times and temperatures in the step.
- **Hidden ingredients:** an ingredient that appears only in the directions (a garnish, a sauce item) becomes an ingredient row. Give no amount if the source gives none.
- **Split ingredients:** if one ingredient is used in two places, split it into two rows ("3/4 cup sugar" and "rest of the sugar"). Each row feeds only one step.
- **Tips:** sentences that are tips, serving ideas, or background ("doubled from the original", "serve with naan") go in the grid's `notes:` list, not in a step. Don't remove them from the Directions section.
- **Parts:** separate components (a sauce, a glaze, a filling) get their own part with an `id`. The part that uses them lists that id in a step's `with:`.
- **Width:** a table can have at most 5 step columns, because a 6th runs off a printed page. If a chain of steps is longer, split it at a natural break (dough, filling) into a part with an `id`, and finish in a part that uses it.

## 6. Photo (URLs only)

If the source has a recipe photo, ask the user before downloading it. Say the file name and the site it comes from. With a yes, save it as `<Category>/<Title>.jpg` (convert to JPEG with Pillow if needed) and add the image line to the `.md`. Save the original size; the build makes its own resized copy.

## 7. README and build

1. In `README.md`, add `- [Title](<Category/Title.md>)` under the category's heading, in alphabetical order, and increase the count in the `N recipes.` line by one.
2. Run `python build_site.py`. It must end with `0 failed the check`. If the new recipe fails, read the reported problems, fix the tree, and run it again.

## 8. Commit and push

Commit only the files this recipe added or changed: its `.md`, its `.jpg` if any, and `README.md`. Never `git add -A`, and never commit `site/`, which is generated. Use a one-line message in the repo's style:

```
git add "Desserts/Lemon Bars.md" README.md
git commit -m "Add Lemon Bars"
git push
```

No message body and no trailers. If the push is rejected, run `git pull` once and push again. If it still fails, tell the user what git said and stop.

## 9. Report

Tell the user, briefly:

- the file path and its page: `site/<Category>/<Title>.html`
- the category, subcategory and tags you chose
- every judgment call: ingredients you added or split, lines moved to notes, parts split for width, and wording you made up because the source gave none
- the commit that was pushed
