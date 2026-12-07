# Peppermint Bark

**Serves:** 1 · **Prep:** 30 min · **Cook:** 30 min · **Total:** 30 min

## Ingredients

- 1/2 pound white chocolate
- 1/2 pound semi-sweet chocolate
- 4-5 Peppermint Candy Canes

## Directions

1. Melt a cup of the dark chocolate chunks in the microwave. Melt it one minute at a time at 60% or 70% power, stirring just enough to determine how smooth it is.
2. Pour the melted dark chocolate into a 9x13 pan lined with parchment paper.
3. While the dark layer cools and hardens, put four or five peppermint candy canes in a plastic bag and smash them into chunks with a mallet.
4. Set the candy aside and melt the white chocolate. For white chocolate, 60% power and a minute at a time should get it melted in about two minutes.
5. Pour and spread the white chocolate on top of the cooling dark chocolate as evenly as you can.
6. Sift the dust onto the chocolate first, and then push the larger pieces slightly into the white chocolate with the back of a metal spoon to be sure they stick.
7. Refrigerate for 1-2 hours
8. Snap into bite-size chunks

## Grid

```yaml
setup:
  - Line a 9x13 pan with parchment paper
parts:
  - ingredients:
      - dark: 1/2 lb semi-sweet chocolate
      - white: 1/2 lb white chocolate
      - canes: 4–5 peppermint candy canes
    steps:
      - id: melt_dark
        do: Microwave 1 min at a time at 60–70% power, stirring, until smooth
        with: [dark]
      - id: pour_dark
        do: Pour into the pan; let cool and harden
        with: [melt_dark]
      - id: melt_white
        do: Microwave 1 min at a time at 60% power (about 2 min)
        with: [white]
      - id: smash
        do: Smash into chunks in a plastic bag with a mallet
        with: [canes]
      - id: layer
        do: Spread evenly on top
        with: [pour_dark, melt_white]
      - id: top
        do: Sift the dust on first, then press larger pieces in with the back of a spoon
        with: [layer, smash]
      - do: Refrigerate 1–2 hr; snap into bite-size chunks
        with: [top]
```

---

Subcategory: Candies
Tags: vegetarian, sweet
