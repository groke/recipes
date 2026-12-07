# Garlic Chicken Pizza

**Serves:** 4 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- Pan Pizza dough
- 1 cooked chicken breast chopped
- 1/4 pound Parmesan cheese
- garlic powder
- 1/2 pound mozzarella cheese
- red onion diced
- 2 Tbsp butter or olive oil

## Directions

1. On rolled out pizza dough, spread butter evenly. Sprinkle garlic powder over butter. Add cheeses, chicken, and vegetables. There is no red sauce on this pizza. Bake at 425 until golden brown.

## Grid

```yaml
setup:
  - Preheat oven to 425°F
notes:
  - There is no red sauce on this pizza.
  - The original card said "1/2 po" mozzarella; 1/2 pound (about 2 cups shredded) matches the 1/4 pound Parmesan line and similar recipes.
parts:
  - ingredients:
      - dough: Pan pizza dough
      - butter: 2 Tbsp butter or olive oil
      - garlic: Garlic powder
      - parmesan: 1/4 lb Parmesan cheese
      - mozzarella: 1/2 lb mozzarella cheese
      - chicken: 1 cooked chicken breast, chopped
      - onion: Red onion, diced
    steps:
      - id: spread
        do: Roll out; spread butter evenly
        with: [dough, butter]
      - id: garlic_on
        do: Sprinkle over
        with: [spread, garlic]
      - id: top
        do: Add
        with: [garlic_on, parmesan, mozzarella, chicken, onion]
      - do: Bake 425°F until golden brown
        with: [top]
```

---

Subcategory: Pizza and Calzones
Tags: chicken, oven, savory, warm
