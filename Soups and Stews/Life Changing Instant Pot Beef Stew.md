# Life Changing Instant Pot Beef Stew

![Life Changing Instant Pot Beef Stew](<Life Changing Instant Pot Beef Stew.jpg>)

Beef Stew made in an Instant Pot!

**Cuisine:** American · **Serves:** 8 · **Prep:** 30 min · **Cook:** 2 hr 30 min · **Total:** 3 hr

**Source:** <http://pinchofyum.com/instant-pot-beef-stew>

## Ingredients

- 2 lbs beef, chuck roast trim fat, cut into 1-2-inch
- 1 medium onion sliced thinly
- 2 stalks Celery sliced into thick pieces
- 6 Carrots sliced into thick pieces
- 2 very large potatoes cut into 1-2 inch pieces
- 1/2 cup tomato juice
- 2 teaspoons Redmond's salt
- 1/3 cup Beef broth
- Roux:
- 1/4 cup Beef broth cold
- 2 Tbsp potato starch

## Directions

1. Place everything in the Instant Pot and select the stew/meat setting (about 35 minutes). After it's done, allow 10 minutes before releasing the steam.
2. Mix potato starch with a little beef broth then pour into stew while still hot to thicken. Heat with Saute function if needed.

## Grid

```yaml
parts:
  - title: Stew
    ingredients:
      - beef: 2 lbs beef chuck roast, fat trimmed, cut into 1–2 inch pieces
      - onion: 1 medium onion, thinly sliced
      - celery: 2 stalks celery, thickly sliced
      - carrots: 6 carrots, thickly sliced
      - potatoes: 2 very large potatoes, cut into 1–2 inch pieces
      - tomato: 1/2 cup tomato juice
      - salt: 2 tsp Redmond's salt
      - broth: 1/3 cup beef broth
    steps:
      - id: pressure
        do: Put everything in the Instant Pot; stew/meat setting (about 35 min); wait 10 min before releasing steam
        with: [beef, onion, celery, carrots, potatoes, tomato, salt, broth]
      - do: Pour into the hot stew to thicken; heat on Sauté if needed
        with: [pressure, roux]
  - title: Roux
    id: roux
    ingredients:
      - cold_broth: 1/4 cup cold beef broth
      - starch: 2 Tbsp potato starch
    steps:
      - do: Mix
        with: [starch, cold_broth]
```

---

Subcategory: Stews
Tags: beef, instant-pot, savory, warm
