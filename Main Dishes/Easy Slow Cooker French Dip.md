# Easy Slow Cooker French Dip

![Easy Slow Cooker French Dip](<Easy Slow Cooker French Dip.jpg>)

**Serves:** 8 · **Prep:** 10 min · **Cook:** 7 hr · **Total:** 7 hr 10 min

**Source:** <http://allrecipes.com/recipe/16239/easy-slow-cooker-french-dip/>

## Ingredients

- 4 pounds rump roast
- 1 (10.5 ounce) can beef broth
- 1 (10.5 ounce) can condensed French onion soup
- 1 (12 fluid ounce) can bottle beer
- 8 French rolls
- 2 tablespoons butter

## Directions

1. Trim excess fat from the rump roast, and place in a slow cooker. Add the beef broth, onion soup and beer. Cook on Low setting for 7 hours.
2. Preheat oven to 350 degrees F (175 degrees C).
3. Split French rolls, and spread with butter. Bake 10 minutes, or until heated through.
4. Slice the meat on the diagonal, and place on the rolls. Serve the sauce for dipping.

## Grid

```yaml
notes:
  - Preheat the oven to 350°F near the end of the 7 hours, for the rolls.
parts:
  - ingredients:
      - roast: 4 lbs rump roast
      - broth: 1 (10.5 oz) can beef broth
      - soup: 1 (10.5 oz) can condensed French onion soup
      - beer: 1 (12 fl oz) can or bottle beer
      - rolls: 8 French rolls
      - butter: 2 Tbsp butter
    steps:
      - id: trim
        do: Trim excess fat; place in a slow cooker
        with: [roast]
      - id: slow
        do: Add; cook on Low 7 hr
        with: [trim, broth, soup, beer]
      - id: toast
        do: Split rolls; spread with butter; bake 350°F 10 min until heated through
        with: [rolls, butter]
      - do: Slice meat on the diagonal; place on rolls; serve the sauce for dipping
        with: [slow, toast]
```

---

Subcategory: Slow Cooker
Tags: beef, slow-cooker, oven, savory, warm
