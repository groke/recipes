# Samoa Cookies (Girl Scout's Copycat)

**Serves:** 1 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 1 box shortbread cookies
- 6 Tablespoons butter
- 1/2 cup granulated sugar
- 1/2 cup light corn syrup
- 1/2 cup sweetened condensed milk
- 1/2 teaspoon vanilla
- 4 cups toasted coconut
- 1 cup chocolate chips

## Directions

1. -Place each shortbread cookie in cup of a greased muffin tin.
2. -In 2-quart saucepan over medium-low heat, combine butter, sugar and corn syrup. Heat to a full boil, stirring constantly with a wooden spoon. Boil 3 minutes, stirring constantly.
3. -Slowly pour in sweetened condensed milk, stirring constantly.
4. -Continue cooking over low heat until candy thermometer reaches 220-228 degrees. Remove from heat.
5. -Stir in vanilla. Beat until creamy.
6. -Immediately stir in toasted coconut and mix well.
7. -Spoon mixture by teaspoonfuls over shortbread cookies.
8. -Cool completely.
9. -Remove cooled cookies from muffin tin onto waxed paper.
10. -Melt chocolate chips and drizzle thinly in stripes over cookies and let chocolate harden at room temperature.
11. -Store in airtight container.

## Grid

```yaml
setup:
  - Grease a muffin tin
notes:
  - Store in an airtight container.
parts:
  - ingredients:
      - cookies: 1 box shortbread cookies
      - chips: 1 cup chocolate chips
    steps:
      - id: place
        do: Place one in each muffin cup
        with: [cookies]
      - id: top
        do: Spoon by teaspoonfuls over the cookies; cool completely
        with: [place, caramel]
      - id: unmold
        do: Remove from tin onto waxed paper
        with: [top]
      - id: melt
        do: Melt
        with: [chips]
      - do: Drizzle in thin stripes; let harden at room temperature
        with: [unmold, melt]
  - title: Coconut Caramel
    id: caramel
    ingredients:
      - butter: 6 Tbsp butter
      - sugar: 1/2 cup granulated sugar
      - corn_syrup: 1/2 cup light corn syrup
      - condensed: 1/2 cup sweetened condensed milk
      - vanilla: 1/2 tsp vanilla
      - coconut: 4 cups toasted coconut
    steps:
      - id: boil
        do: Heat in a 2-qt pan over medium-low to a full boil, stirring; boil 3 min, stirring
        with: [butter, sugar, corn_syrup]
      - id: milk
        do: Pour in slowly, stirring
        with: [boil, condensed]
      - id: cook
        do: Cook on low to 220–228°F; remove from heat
        with: [milk]
      - id: beat
        do: Stir in; beat until creamy
        with: [cook, vanilla]
      - do: Stir in right away
        with: [beat, coconut]
```

---

Subcategory: Cookies and Bars
Tags: vegetarian, stovetop, sweet
