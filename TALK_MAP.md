# Friday Medical Education talk

## Principle

The slide bodies, animations, figures, speaker notes and interactive content below
are taken verbatim from the Roche Dublin and Alzheimer's Society executive decks.
Only their order has changed. The additions are the arterial spin labelling
animation (slide 24) and the "Research" divider (slide 19), both defined in `build_deck.py`. A Roche slide marked with the light NHS treatment and
an executive-deck slide marked with the dark treatment are deliberate visual
signposts: evidence and interpretation, then narrative and implementation.

## Sequence for 40 minutes

### Part 1: Clinical — about 25 minutes

**One patient and the case for change**

1. Disclosures
2. Harpurhey
3. Composite case
4. Usual route
5. Breast lump
6. CSF access

**What better information changes**

7. Accuracy of clinical diagnosis and effect of amyloid PET
8. Change in diagnosis and management after amyloid PET (IDEAS)
9. Waiting times in UK memory assessment services, 2019 to 2025
10. GMMH memory clinics: waiting times and deprivation

**Building the clinical service**

11. The Manchester Brain Health Centre: 2015 to 2026
12. First procedure
13. Local laboratory
14. Joint clinic

**Safe use of biomarkers, and Maisie's outcome**

15. Two cut-offs for plasma pTau217: an interactive model
16. Pre-test probability: an interactive model
17. BHC route
18. The partnership

### Part 2: Research — about 15 minutes

19. Research (divider)

**From the laboratory to measures in patients**

20. Blood flow
21. Artery model
22. Two strands
23. Navigate measures
24. Arterial spin labelling: an interactive animation

**Funding and the planned building**

25. Subsequent investment
26. Society funding
27. Christie history
28. Planned building
29. Questions

## Presentation notes

- The Roche-derived evidence slides retain their original light NHS layout.
- The Alzheimer's Society-derived narrative slides retain the original dark visual
  system and yellow "one" motif.
- The alternation is intentional: light slides are for evidence; dark slides are for
  the Manchester story.
- The arterial spin labelling film runs 4 min 22 s in full; the basic method ends at
  1:42. Part 2 has about 15 minutes in all.
- Preserve all speaker notes and reveal fragments. Run through the deck in the
  speaker view (`S`) before delivery.

## Required checks

1. Confirm that all treatment, NICE and commissioning statements are current.
2. Confirm the "220" diagnosis count and any other figures marked `CHECK` in notes.
3. Confirm the route diagram's modelled timings before presenting them as current.
4. Test the two interactive biomarker models and the arterial spin labelling animation in the venue browser.
5. Confirm image permissions for the Harpurhey, laboratory and clinic photographs.

## Rebuilding

Run:

```bash
python3 build_deck.py
quarto render
```

`build_deck.py` extracts the selected source slides from the two original decks
without rewriting their contents.
