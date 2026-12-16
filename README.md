# The Dragon Mist Cookbook

Source repository for [The Dragon Mist Cookbook](https://dragonmistforge.com/recipes/), a collection of 187 family recipes originally exported from BigOven. Each recipe is a Markdown file with a Cooking for Engineers–style YAML `## Grid` and a `Tags:` line. `build_site.py` validates every recipe and compiles the collection into a searchable, printable static HTML/CSS site.

## How it is put together

- **11 category folders** (`Appetizers`, `Bread`, `Breakfast`, `Desserts`, `Drinks`, `Main Dishes`, `Marinades and Sauces`, `Other`, `Salads`, `Side Dishes`, `Soups and Stews`) hold 187 `.md` recipes and 117 companion `<Title>.jpg` photos.
- **`build_site.py`** reads every `<Category>/*.md` file and builds `site/`:
  - Validates each recipe's `## Grid` YAML: single root part, ordered step and part references, every ingredient/step/sub-part used once, and at most 5 step columns so tables fit a printed letter page.
  - Validates `Tags:` against its 20-tag vocabulary (`TAGS`).
  - Resizes companion `.jpg` photos to 800px wide into `site/img/<Category>/`.
  - Renders `site/style.css`, printable per-recipe HTML pages (hiding the original `## Directions` prose inside `<details>` when a grid is present), and `site/index.html` with live title/tag search, category tabs, tag filter chips, and `#tag=` links.
- **`.claude/skills/grid-it/SKILL.md`** defines the `/grid-it` Claude Code skill for adding a new recipe from pasted text or a URL, writing the Markdown and YAML grid, updating this `README.md`, checking the build, and pushing without committing `site/`.

```mermaid
flowchart LR
  src["Category/Title.md + .jpg (manual or /grid-it)"]
  build["python3 build_site.py (validate, resize, render site/)"]
  sub["dragonmistforge/dragonmistforge.com (recipes-src/ submodule + build.sh)"]
  cf["Cloudflare (dragonmistforge.com/recipes/)"]
  src --> build --> sub --> cf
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

- **With Claude Code:** run `/grid-it` and paste the recipe text or a recipe URL.
- **Manually:** add `<Category>/<Title>.md` (and an optional `<Title>.jpg`) inside one of the 11 existing category folders, add the link in alphabetical order under its category below, bump the `N recipes.` count, and run `python3 build_site.py` until it reports `0 failed the check`.

Never commit `site/`. It is gitignored and rebuilt during deploy.

### Publishing

Push changes to this repo, then update the `recipes-src` submodule pointer in `dragonmistforge/dragonmistforge.com` and push that repo to trigger a deploy.

## Interactions with other repos

`dragonmistforge/dragonmistforge.com` includes this repository as a git submodule at `recipes-src/`. On Cloudflare, its `build.sh` (wired through `wrangler.toml`) runs `build_site.py` and serves the generated files at `https://dragonmistforge.com/recipes/`. The generated cookbook header links back to `https://dragonmistforge.com`.

---

187 recipes.

## Appetizers

- [Crispy Chicken Egg Rolls Recipe](<Appetizers/Crispy Chicken Egg Rolls Recipe.md>)
- [Crostini with Thyme-Roasted Tomatoes](<Appetizers/Crostini with Thyme-Roasted Tomatoes.md>)
- [Crushed Potatoes & Salmon](<Appetizers/Crushed Potatoes & Salmon.md>)
- [MaLynda's Cheeseball](<Appetizers/MaLynda's Cheeseball.md>)
- [Mini Club Tea Sandwiches](<Appetizers/Mini Club Tea Sandwiches.md>)
- [Vince's Ham-and-Cheese Croquettes](<Appetizers/Vince's Ham-and-Cheese Croquettes.md>)

## Bread

- [Chocolate Chip Pumpkin Bread](<Bread/Chocolate Chip Pumpkin Bread.md>)
- [Chocolate Chocolate Chip Muffins](<Bread/Chocolate Chocolate Chip Muffins.md>)
- [Deanna's Rolls](<Bread/Deanna's Rolls.md>)
- [Deanna's Zucchini Bread](<Bread/Deanna's Zucchini Bread.md>)
- [English Scones](<Bread/English Scones.md>)
- [Monkey Bread](<Bread/Monkey Bread.md>)
- [Orange Zucchini Bread](<Bread/Orange Zucchini Bread.md>)
- [Quick and Easy Breadsticks](<Bread/Quick and Easy Breadsticks.md>)
- [Theresa's Zucchini Bread](<Bread/Theresa's Zucchini Bread.md>)

## Breakfast

- [Baked Bacon](<Breakfast/Baked Bacon.md>)
- [Breakfast Fried Rice](<Breakfast/Breakfast Fried Rice.md>)
- [Cinnabon (Copycat)](<Breakfast/Cinnabon (Copycat).md>)
- [Crepes](<Breakfast/Crepes.md>)
- [English Muffins Breakfast Pizza](<Breakfast/English Muffins Breakfast Pizza.md>)
- [Fluffy Pancakes](<Breakfast/Fluffy Pancakes.md>)
- [German Pancakes](<Breakfast/German Pancakes.md>)
- [Keto Breakfast Bombs](<Breakfast/Keto Breakfast Bombs.md>)
- [PB Protein Cups](<Breakfast/PB Protein Cups.md>)
- [Powerhouse](<Breakfast/Powerhouse.md>)
- [Simple Corn Bread](<Breakfast/Simple Corn Bread.md>)
- [Streusel Cake](<Breakfast/Streusel Cake.md>)
- [Waffles](<Breakfast/Waffles.md>)

## Desserts

- [Almond Biscotti](<Desserts/Almond Biscotti.md>)
- [Apple Crisp](<Desserts/Apple Crisp.md>)
- [Bakery Soft Sugar Cookies](<Desserts/Bakery Soft Sugar Cookies.md>)
- [Blanch Cookies](<Desserts/Blanch Cookies.md>)
- [Blondies](<Desserts/Blondies.md>)
- [Browned Butter Pecan Pie](<Desserts/Browned Butter Pecan Pie.md>)
- [Caramel Gold](<Desserts/Caramel Gold.md>)
- [Chewy Oatmeal Cookies](<Desserts/Chewy Oatmeal Cookies.md>)
- [Chocolate Chip Cookies](<Desserts/Chocolate Chip Cookies.md>)
- [Chocolate Frosting](<Desserts/Chocolate Frosting.md>)
- [Chocolate Fudge Icing](<Desserts/Chocolate Fudge Icing.md>)
- [Chocolate S’mores Cheeseball](<Desserts/Chocolate S’mores Cheeseball.md>)
- [Cream Cheese Icing](<Desserts/Cream Cheese Icing.md>)
- [Decorator Frosting I](<Desserts/Decorator Frosting I.md>)
- [Dole Whip](<Desserts/Dole Whip.md>)
- [Donut Muffins](<Desserts/Donut Muffins.md>)
- [Fast Chocolate Fudge](<Desserts/Fast Chocolate Fudge.md>)
- [Frozen Coconut Limeade](<Desserts/Frozen Coconut Limeade.md>)
- [Gold Cake](<Desserts/Gold Cake.md>)
- [Homemade Caramels](<Desserts/Homemade Caramels.md>)
- [Lemon Bars](<Desserts/Lemon Bars.md>)
- [Lemon Cake](<Desserts/Lemon Cake.md>)
- [Lemon Cheesecake](<Desserts/Lemon Cheesecake.md>)
- [Libby's Famous Pumpkin Pie](<Desserts/Libby's Famous Pumpkin Pie.md>)
- [Molten Chocolate Cake](<Desserts/Molten Chocolate Cake.md>)
- [No Bake Cheesecake](<Desserts/No Bake Cheesecake.md>)
- [No Bake Chocolate Lasagna](<Desserts/No Bake Chocolate Lasagna.md>)
- [No Bake Cookies](<Desserts/No Bake Cookies.md>)
- [Orange Creamsicles](<Desserts/Orange Creamsicles.md>)
- [Oreo Balls](<Desserts/Oreo Balls.md>)
- [Oreo Cupcakes](<Desserts/Oreo Cupcakes.md>)
- [Peanut Butter Balls](<Desserts/Peanut Butter Balls.md>)
- [Peanut Butter Cookies](<Desserts/Peanut Butter Cookies.md>)
- [Peanut Butter Rice Crispy Bars](<Desserts/Peanut Butter Rice Crispy Bars.md>)
- [Peppermint Bark](<Desserts/Peppermint Bark.md>)
- [Pudding Filled Chocolate Cupcakes with Ganache](<Desserts/Pudding Filled Chocolate Cupcakes with Ganache.md>)
- [Samoa Cookies (Girl Scout's Copycat)](<Desserts/Samoa Cookies (Girl Scout's Copycat).md>)
- [Standard Pie Crust](<Desserts/Standard Pie Crust.md>)
- [Two-Crust Standard Pie Crust](<Desserts/Two-Crust Standard Pie Crust.md>)
- [Watermelon Slushie](<Desserts/Watermelon Slushie.md>)
- [White Chocolate Chip Macadamia Nut Cookies](<Desserts/White Chocolate Chip Macadamia Nut Cookies.md>)
- [White Chocolate Dipped Peppermint Sugar Cookies](<Desserts/White Chocolate Dipped Peppermint Sugar Cookies.md>)

## Drinks

- [Bright Red Smoothie](<Drinks/Bright Red Smoothie.md>)
- [Harry Potter Butterbeer](<Drinks/Harry Potter Butterbeer.md>)
- [Harry Potter Love Potion - Amortentia](<Drinks/Harry Potter Love Potion - Amortentia.md>)
- [Orange Julius](<Drinks/Orange Julius.md>)
- [Strawberry Dole Whip](<Drinks/Strawberry Dole Whip.md>)

## Main Dishes

- [Alfredo Pasta and Chicken](<Main Dishes/Alfredo Pasta and Chicken.md>)
- [Apricot Chicken](<Main Dishes/Apricot Chicken.md>)
- [Argentine Meat Empanadas Recipe](<Main Dishes/Argentine Meat Empanadas Recipe.md>)
- [Baked Spaghetti](<Main Dishes/Baked Spaghetti.md>)
- [Baked Sweet & Sour Chicken](<Main Dishes/Baked Sweet & Sour Chicken.md>)
- [Balsamic Thyme Chicken](<Main Dishes/Balsamic Thyme Chicken.md>)
- [Bang Bang Chicken](<Main Dishes/Bang Bang Chicken.md>)
- [Butter Chicken](<Main Dishes/Butter Chicken.md>)
- [Cafe Rio Chicken](<Main Dishes/Cafe Rio Chicken.md>)
- [Carne Asada](<Main Dishes/Carne Asada.md>)
- [Chicken Parmigiana](<Main Dishes/Chicken Parmigiana.md>)
- [Chicken Quesadillas](<Main Dishes/Chicken Quesadillas.md>)
- [Chicken Scampi and Garlic Parmesan Rice](<Main Dishes/Chicken Scampi and Garlic Parmesan Rice.md>)
- [Chicken Shawarma](<Main Dishes/Chicken Shawarma.md>)
- [Chicken Stir Fry with Rice Noodles](<Main Dishes/Chicken Stir Fry with Rice Noodles.md>)
- [Chicken with Creamy Sundried Tomato Basil Pesto Sauce (Speckle Sauce)](<Main Dishes/Chicken with Creamy Sundried Tomato Basil Pesto Sauce (Speckle Sauce).md>)
- [Chili Con Carne](<Main Dishes/Chili Con Carne.md>)
- [Chinese Fried Rice](<Main Dishes/Chinese Fried Rice.md>)
- [Church Supper Hot Dish Recipe (Black Potato Casserole)](<Main Dishes/Church Supper Hot Dish Recipe (Black Potato Casserole).md>)
- [Coconut Popcorn Chicken with sauces](<Main Dishes/Coconut Popcorn Chicken with sauces.md>)
- [Copycat Cafe Rio Sweet Pork](<Main Dishes/Copycat Cafe Rio Sweet Pork.md>)
- [Country-Fried Steak](<Main Dishes/Country-Fried Steak.md>)
- [Creamy Tuscan Garlic Chicken](<Main Dishes/Creamy Tuscan Garlic Chicken.md>)
- [Curried Coconut Chicken Recipe](<Main Dishes/Curried Coconut Chicken Recipe.md>)
- [Easy Slow Cooker French Dip](<Main Dishes/Easy Slow Cooker French Dip.md>)
- [Enchilada Casserole](<Main Dishes/Enchilada Casserole.md>)
- [English Muffin Pizzas](<Main Dishes/English Muffin Pizzas.md>)
- [Fantastic Taco Casserole](<Main Dishes/Fantastic Taco Casserole.md>)
- [Fried Chicken and Gravy](<Main Dishes/Fried Chicken and Gravy.md>)
- [Garlic Chicken Pizza](<Main Dishes/Garlic Chicken Pizza.md>)
- [Grandma Deanna's Sloppy Joes](<Main Dishes/Grandma Deanna's Sloppy Joes.md>)
- [Grape Jelly Meatballs](<Main Dishes/Grape Jelly Meatballs.md>)
- [Green Chile Chicken Enchiladas](<Main Dishes/Green Chile Chicken Enchiladas.md>)
- [Hawaiian BBQ Chicken Wraps](<Main Dishes/Hawaiian BBQ Chicken Wraps.md>)
- [Hawaiian Haystacks](<Main Dishes/Hawaiian Haystacks.md>)
- [Herb Roasted Chicken](<Main Dishes/Herb Roasted Chicken.md>)
- [Instant Pot Chicken and Rice](<Main Dishes/Instant Pot Chicken and Rice.md>)
- [Instant Pot Chicken Parmesan Pasta](<Main Dishes/Instant Pot Chicken Parmesan Pasta.md>)
- [Instant Pot Spaghetti in Red Sauce](<Main Dishes/Instant Pot Spaghetti in Red Sauce.md>)
- [Italian Chicken](<Main Dishes/Italian Chicken.md>)
- [Keto Cheesesteak Pepper Boats](<Main Dishes/Keto Cheesesteak Pepper Boats.md>)
- [Lil Smokies with BBQ Sauce](<Main Dishes/Lil Smokies with BBQ Sauce.md>)
- [Meatloaf](<Main Dishes/Meatloaf.md>)
- [Meg's Lasagna](<Main Dishes/Meg's Lasagna.md>)
- [Natalyn Calzone Dough](<Main Dishes/Natalyn Calzone Dough.md>)
- [Navajo tacos](<Main Dishes/Navajo tacos.md>)
- [Oven BBQ Meat](<Main Dishes/Oven BBQ Meat.md>)
- [Pan Pizza Dough](<Main Dishes/Pan Pizza Dough.md>)
- [Perfect Pot Roast](<Main Dishes/Perfect Pot Roast.md>)
- [Pizza Hut Pizza Sauce - ( Copycat)](<Main Dishes/Pizza Hut Pizza Sauce - ( Copycat).md>)
- [Pork Mornay](<Main Dishes/Pork Mornay.md>)
- [Restaurant Style Beef Shawarma (Pressure Cooker)](<Main Dishes/Restaurant Style Beef Shawarma (Pressure Cooker).md>)
- [Restaurant Style Pizza Crust](<Main Dishes/Restaurant Style Pizza Crust.md>)
- [Roasted Santa Maria Tri-Tip](<Main Dishes/Roasted Santa Maria Tri-Tip.md>)
- [Salisbury Steak](<Main Dishes/Salisbury Steak.md>)
- [Shepherd's Pie](<Main Dishes/Shepherd's Pie.md>)
- [Shish Kabobs](<Main Dishes/Shish Kabobs.md>)
- [Skinny Chicken and Broccoli Alfredo](<Main Dishes/Skinny Chicken and Broccoli Alfredo.md>)
- [Skinny Chicken Cordon Bleu Bake](<Main Dishes/Skinny Chicken Cordon Bleu Bake.md>)
- [Slow Cooker Carnitas](<Main Dishes/Slow Cooker Carnitas.md>)
- [Slow Cooker Mongolian Beef](<Main Dishes/Slow Cooker Mongolian Beef.md>)
- [Smothered Chicken Breasts](<Main Dishes/Smothered Chicken Breasts.md>)
- [Spicy Peanut Stir Fry](<Main Dishes/Spicy Peanut Stir Fry.md>)
- [Stuffed Bell Peppers](<Main Dishes/Stuffed Bell Peppers.md>)
- [Tater Tot Casserole](<Main Dishes/Tater Tot Casserole.md>)
- [Thai Peanut Chicken Noodles](<Main Dishes/Thai Peanut Chicken Noodles.md>)
- [Walking Tacos](<Main Dishes/Walking Tacos.md>)
- [Yaki Udon Noodles Stir Fry](<Main Dishes/Yaki Udon Noodles Stir Fry.md>)

## Marinades and Sauces

- [Chick-fil-A Sauce Copycat](<Marinades and Sauces/Chick-fil-A Sauce Copycat.md>)
- [Homemade Fry Sauce](<Marinades and Sauces/Homemade Fry Sauce.md>)
- [Honey Mustard Sauce](<Marinades and Sauces/Honey Mustard Sauce.md>)
- [Tartar Sauce](<Marinades and Sauces/Tartar Sauce.md>)

## Other

- [Easy Mayo](<Other/Easy Mayo.md>)
- [Easy Salsa](<Other/Easy Salsa.md>)
- [Homemade Clotted Cream](<Other/Homemade Clotted Cream.md>)
- [Homemade Shawarma Seasoning](<Other/Homemade Shawarma Seasoning.md>)
- [Pico De Gallo](<Other/Pico De Gallo.md>)
- [Taco Seasoning](<Other/Taco Seasoning.md>)
- [Vinaigrette Salad Dressing](<Other/Vinaigrette Salad Dressing.md>)

## Salads

- [Cafe Rio Sweet Pork Salad Assembly](<Salads/Cafe Rio Sweet Pork Salad Assembly.md>)
- [Cilantro Ranch Dressing](<Salads/Cilantro Ranch Dressing.md>)
- [Cucumber Tomato Salad](<Salads/Cucumber Tomato Salad.md>)
- [Keto Broccoli Salad](<Salads/Keto Broccoli Salad.md>)
- [Macaroni and Cheese Salad Recipe](<Salads/Macaroni and Cheese Salad Recipe.md>)
- [Mandarin Salad](<Salads/Mandarin Salad.md>)
- [Panzanella (Bread Salad with Summer Vegetables)](<Salads/Panzanella (Bread Salad with Summer Vegetables).md>)
- [Simple Cole Slaw Dressing](<Salads/Simple Cole Slaw Dressing.md>)
- [Sweet Onion Salad](<Salads/Sweet Onion Salad.md>)

## Side Dishes

- [Au Gratin Potatoes](<Side Dishes/Au Gratin Potatoes.md>)
- [Healthier Baked Potato Wedges](<Side Dishes/Healthier Baked Potato Wedges.md>)
- [Instant Pot Twice Baked Potato Casserole Recipe](<Side Dishes/Instant Pot Twice Baked Potato Casserole Recipe.md>)
- [Mashed Potatoes](<Side Dishes/Mashed Potatoes.md>)
- [Mashed Potatoes (Instant Pot)](<Side Dishes/Mashed Potatoes (Instant Pot).md>)
- [Mexican Rice](<Side Dishes/Mexican Rice.md>)
- [Prince Funeral Potatoes](<Side Dishes/Prince Funeral Potatoes.md>)
- [Roasted Vegetables](<Side Dishes/Roasted Vegetables.md>)
- [Slow Cooker Cheesy Bacon Ranch Potatoes](<Side Dishes/Slow Cooker Cheesy Bacon Ranch Potatoes.md>)
- [Twice Baked Potatoes](<Side Dishes/Twice Baked Potatoes.md>)
- [White Rice](<Side Dishes/White Rice.md>)

## Soups and Stews

- [Black Bean Soup](<Soups and Stews/Black Bean Soup.md>)
- [Creamy Herbed Chicken Stew](<Soups and Stews/Creamy Herbed Chicken Stew.md>)
- [Crock Pot Corn Chowder](<Soups and Stews/Crock Pot Corn Chowder.md>)
- [Instant Pot Crustless Chicken Pot Pie](<Soups and Stews/Instant Pot Crustless Chicken Pot Pie.md>)
- [Keto Creamy Chicken Soup](<Soups and Stews/Keto Creamy Chicken Soup.md>)
- [Life Changing Instant Pot Beef Stew](<Soups and Stews/Life Changing Instant Pot Beef Stew.md>)
- [Mediterranean Kale, Cannellini and Farro Stew](<Soups and Stews/Mediterranean Kale, Cannellini and Farro Stew.md>)
- [Potato Cream Soup](<Soups and Stews/Potato Cream Soup.md>)
- [Salsa Chili](<Soups and Stews/Salsa Chili.md>)
- [Sauced Pork and Beans](<Soups and Stews/Sauced Pork and Beans.md>)
- [Sheet Pan Chicken Pot Pie](<Soups and Stews/Sheet Pan Chicken Pot Pie.md>)
- [Taco Soup](<Soups and Stews/Taco Soup.md>)
- [Theresa's Hamburger Soup](<Soups and Stews/Theresa's Hamburger Soup.md>)
