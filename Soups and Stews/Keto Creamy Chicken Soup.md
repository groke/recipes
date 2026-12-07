# Keto Creamy Chicken Soup

![Keto Creamy Chicken Soup](<Keto Creamy Chicken Soup.jpg>)

**Cuisine:** American · **Serves:** 6 · **Prep:** 45 min · **Cook:** 30 min · **Total:** 45 min

## Ingredients

- Roux
- 4 T flour
- 2 T olive oil
- 2 T butter - unsalted
- Soup
- 2 T butter - unsalted
- 2 T olive oil
- 1 cup carrots peeled and chopped
- 1 and 1/2 cups stalks celery chopped (opt)
- 1 cup sweet yellow onion - diced
- 4 cups chicken stock
- 3 1/2 cups heavy cream
- 2 T chicken base granules
- 1 T dried parsley
- 2 large bay leaves
- 1 1/2 t Herbs of Provence
- 1/4 t garlic powder or 1 t. chopped garlic
- 3 cups rotisserie chicken - cubed or shredded and cooked

## Directions

1. Roux: heat the oil and butter in small pot then sprinkle the flour on top. Whisk together until flour is fully absorbed and turns almost golden. Set aside.
2. In a large pot, saute the vegetables in 2 T olive oil and 2 T butter until softened.
3. Add all other ingredients including the roux, stir well. Bring to a boil then turn down the heat to low and let simmer 20-30 minutes until the soup thickens to the desired consistency.
4. Stir every 3-4 minutes. Do not leave the soup unattended - it can burn quickly.
5. Remove the bay leaves, pour into bowls and garnish with shredded cheese.
6. Notes
7. You can make this soup ahead of time, then transfer to a crock pot to keep warm until time to serve.
8. Do not put the lid on the crock pot. This soup freezes VERY well.

## Grid

```yaml
notes:
  - Don't leave the soup unattended while it simmers; it can burn quickly.
  - You can make it ahead and keep it warm in a crock pot with the lid off.
  - This soup freezes very well.
parts:
  - title: Soup
    ingredients:
      - butter: 2 Tbsp unsalted butter
      - oil: 2 Tbsp olive oil
      - carrots: 1 cup carrots, peeled and chopped
      - celery: 1 1/2 cups celery, chopped (optional)
      - onion: 1 cup sweet yellow onion, diced
      - stock: 4 cups chicken stock
      - cream: 3 1/2 cups heavy cream
      - base: 2 Tbsp chicken base granules
      - parsley: 1 Tbsp dried parsley
      - bay: 2 large bay leaves
      - herbs: 1 1/2 tsp Herbes de Provence
      - garlic: 1/4 tsp garlic powder or 1 tsp chopped garlic
      - chicken: 3 cups rotisserie chicken, cubed or shredded
      - cheese: Shredded cheese for garnish
    steps:
      - id: saute
        do: Sauté in a large pot until softened
        with: [butter, oil, carrots, celery, onion]
      - id: add
        do: Add; stir well; bring to a boil
        with: [saute, roux, stock, cream, base, parsley, bay, herbs, garlic, chicken]
      - id: simmer
        do: Simmer on low 20–30 min until thick, stirring every 3–4 min
        with: [add]
      - do: Remove bay leaves; serve garnished
        with: [simmer, cheese]
  - title: Roux
    id: roux
    ingredients:
      - oil: 2 Tbsp olive oil
      - butter: 2 Tbsp unsalted butter
      - flour: 4 Tbsp flour
    steps:
      - id: heat
        do: Heat in a small pot
        with: [oil, butter]
      - do: Sprinkle flour on top; whisk until absorbed and almost golden; set aside
        with: [heat, flour]
```

---

Subcategory: Cream-style Soups
Tags: chicken, stovetop, savory, warm, keto, make-ahead
