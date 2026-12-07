# Copycat Cafe Rio Sweet Pork

![Copycat Cafe Rio Sweet Pork](<Copycat Cafe Rio Sweet Pork.jpg>)

Sweet Pork that can be used for salads, tacos, or burritos.

**Cuisine:** Mexican · **Serves:** 10 · **Prep:** 30 min · **Cook:** 8 hr · **Total:** 8 hr

## Ingredients

- 3 lb. pork roast (shoulder, butt, or loin)
- 16 oz chunky salsa (Pace brand works well)
- 1 can Dr. Pepper or Coke (not Diet) (optional)
- 2 cups brown sugar

## Directions

1. Put pork in slow cooker and fill halfway with water. Cook 4 hours on high. Drain water, cut pork in thirds, mix together sauce and pour on top. Cook 4 more hours on low. Save a little of the liquid and drain the rest. Shred pork using two forks or a mixer. Add reserved liquid to the pork so it is really moist.

## Grid

```yaml
parts:
  - ingredients:
      - pork: 3 lb pork roast (shoulder, butt, or loin)
      - water: Water
      - salsa: 16 oz chunky salsa (Pace works well)
      - soda: 1 can Dr. Pepper or Coke, not diet (optional)
      - brown_sugar: 2 cups brown sugar
    steps:
      - id: boil
        do: Cook in a slow cooker half full of water, high 4 hr
        with: [pork, water]
      - id: sauce
        do: Mix together
        with: [salsa, soda, brown_sugar]
      - id: braise
        do: Drain the water; cut pork in thirds; pour sauce over; cook low 4 hr
        with: [boil, sauce]
      - do: Save a little liquid, drain the rest; shred with two forks or a mixer; stir the saved liquid back in
        with: [braise]
```

---

Subcategory: Meat - Steaks and Chops
Tags: pork, slow-cooker, sweet, savory, warm
