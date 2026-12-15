# Friday Medical Education talk

## Principle

The slide bodies, animations, figures, speaker notes and interactive content below
are taken verbatim from the Roche Dublin and Alzheimer's Society executive decks.
Only their order has changed. The one addition is the arterial spin labelling
animation (slide 26), defined in `build_deck.py`. A Roche slide marked with the light NHS treatment and
an executive-deck slide marked with the dark treatment are deliberate visual
signposts: evidence and interpretation, then narrative and implementation.

## Sequence for 40 minutes

### 1. One patient and the case for change — 8 minutes

1. Disclosures
2. Harpurhey
3. Composite case
4. Usual route
5. Breast lump
6. CSF access

### 2. What better information changes — 9 minutes

7. Accuracy of clinical diagnosis and effect of amyloid PET
8. Change in diagnosis and management after amyloid PET (IDEAS)
9. Waiting times in UK memory assessment services, 2019 to 2025
10. GMMH memory clinics: waiting times and deprivation

### 3. Building the local service — 8 minutes

11. First procedure
12. Local laboratory
13. ATT treatment eligibility among referrals to the Manchester Brain Health Clinic
14. Properties of a good biomarker and how a cut-off is set

### 4. Safe use of biomarkers — 10 minutes

15. Two cut-offs for plasma pTau217: an interactive model
16. Pre-test probability: an interactive model
17. Vignette 1: a consumer blood test result
18. Vignette 1: CSF result and what it means
19. Vignette 2: trial screening without a lumbar puncture
20. Vignette 2: what the blood test changed

### 5. From a clinic to a translational programme — 8 minutes

21. Blood flow
22. Artery model
23. Two strands
24. Joint clinic
25. Navigate measures
26. Arterial spin labelling: an interactive animation
27. BHC route
28. The partnership

### 6. Close — 3 minutes

29. Take-home messages
30. Questions

## Presentation notes

- The Roche-derived evidence slides retain their original light NHS layout.
- The Alzheimer's Society-derived narrative slides retain the original dark visual
  system and yellow "one" motif.
- The alternation is intentional: light slides are for evidence; dark slides are for
  the Manchester story.
- The arterial spin labelling film runs 4 min 22 s in full; the basic method ends at
  1:42. Section 5 has no extra time allotted for it.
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
