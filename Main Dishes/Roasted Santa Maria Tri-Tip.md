# Roasted Santa Maria Tri-Tip

![Roasted Santa Maria Tri-Tip](<Roasted Santa Maria Tri-Tip.jpg>)

Chef Timothy Hollingsworth's California-style tri-tip: marinated for a day or more, smoked low, then seared hot and served with pico de gallo.

**Cuisine:** Californian · **Serves:** 4–6 · **Prep:** 15 min · **Cook:** 1 hr 50 min · **Total:** 26 hr 5 min

**Source:** <https://www.traeger.com/recipes/santa-maria-tri-tip-hollingsworth>

## Ingredients

### Marinade

- 1 onion, roughly chopped
- 3 Tbsp chopped garlic
- 1 bunch thyme, chopped
- 1/4 cup balsamic vinegar
- 1 Tbsp onion powder
- 1 Tbsp garlic powder
- 1/4 tsp cayenne pepper
- 1/4 tsp red pepper flakes
- 1/2 cup olive oil
- salt and pepper, to taste

### Tri-tip

- 1 (2 1/2 lb) beef tri-tip roast
- salt and pepper, to taste

### Pico de gallo

- 1 red onion, finely diced
- 1 jalapeño, finely diced
- 3 Roma tomatoes, cored and finely diced
- 1 bunch cilantro, roughly chopped
- 2 limes, juiced
- salt and pepper, to taste

## Directions

1. Mix the marinade ingredients well in a large bowl. Put the tri-tip in a resealable bag with the marinade and refrigerate at least 24 hours, or up to 3 days.
2. To cook, preheat the Traeger to 165°F with the lid closed, 15 minutes.
3. Take the tri-tip out of the marinade and throw the marinade away. Season the meat with salt and pepper and let it sit 10 minutes.
4. Smoke the tri-tip on the grill for 90 minutes.
5. For the pico de gallo, toss the onion, jalapeño, tomatoes and cilantro with the lime juice and salt. Set aside until serving.
6. Take the tri-tip off, raise the Traeger to 450°F and preheat with the lid closed, 15 minutes.
7. Sear the tri-tip 10 minutes per side, or until it reads 125°F inside.
8. Rest 10 minutes, slice against the grain, and serve with the pico de gallo.

## Grid

```yaml
parts:
  - title: Marinade
    id: marinade
    ingredients:
      - onion: 1 onion, roughly chopped
      - garlic: 3 Tbsp chopped garlic
      - thyme: 1 bunch thyme, chopped
      - vinegar: 1/4 cup balsamic vinegar
      - onion_powder: 1 Tbsp onion powder
      - garlic_powder: 1 Tbsp garlic powder
      - cayenne: 1/4 tsp cayenne pepper
      - flakes: 1/4 tsp red pepper flakes
      - oil: 1/2 cup olive oil
      - salt: salt and pepper, to taste
    steps:
      - do: Mix well
        with: [onion, garlic, thyme, vinegar, onion_powder, garlic_powder, cayenne, flakes, oil, salt]
  - title: Pico de gallo
    id: pico
    ingredients:
      - red_onion: 1 red onion, finely diced
      - jalapeno: 1 jalapeño, finely diced
      - tomatoes: 3 Roma tomatoes, cored and finely diced
      - cilantro: 1 bunch cilantro, roughly chopped
      - lime: 2 limes, juiced
      - salt: salt and pepper, to taste
    steps:
      - do: Toss; set aside until serving
        with: [red_onion, jalapeno, tomatoes, cilantro, lime, salt]
  - title: Tri-tip
    ingredients:
      - tri_tip: 1 (2 1/2 lb) beef tri-tip roast
      - salt: salt and pepper, to taste
    steps:
      - id: marinate
        do: Seal in a bag; refrigerate 24 hr to 3 days
        with: [tri_tip, marinade]
      - id: season
        do: Drain (discard marinade); season, rest 10 min
        with: [marinate, salt]
      - id: smoke
        do: Smoke 165°F 90 min
        with: [season]
      - id: sear
        do: Sear 450°F 10 min per side, to 125°F inside
        with: [smoke]
      - do: Rest 10 min; slice against the grain; serve with the pico
        with: [sear, pico]
```

---

Subcategory: Meat - Steaks and Chops
Tags: beef, grill, savory, warm, make-ahead
