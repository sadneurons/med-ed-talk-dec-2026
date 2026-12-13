# Unified visual plan

## Goal

Remove the light-to-dark jumps without rewriting or simplifying any slide.
The finished deck should read as one presentation while preserving every original
figure, animation, fragment, speaker note and interactive model.

## 1. Use one background throughout

Use the dark executive-deck stage as the single base:

- Background: `#0A1120`
- Primary text: `#F2F4F5`
- Muted text: `#8A99AD`
- Divider and panel colour: `#1C2636`

The Roche evidence slides will move to this base rather than switching the dark
narrative slides to white. This preserves the strongest visual features of the
route diagrams, animated strands, laboratory figures and yellow patient marker.

## 2. Define one semantic palette

| Meaning | Colour |
| --- | --- |
| Service, evidence and action | NHS light blue `#41B6E6` |
| Maisie / the focal patient / key outcome | Yellow `#FFB81C` |
| Laboratory and mechanistic science | Pink `#E86AA6` |
| Partnership and positive change | Green `#5CC878` |
| Caution or uncertainty | Orange `#F08A3C` |
| Risk or adverse result | Red `#FF5A4F` |

Colour is assigned by meaning, not by source deck.

## 3. Re-style the Roche slides without changing their content

Apply a dark adaptation to these original components:

- Blue headings become `#41B6E6`.
- Body and table text become `#F2F4F5`.
- Muted citations become `#8A99AD`.
- Stat callouts become dark panels with a semantic coloured top rule.
- Tables use dark rows and clear blue column headings.
- Report cards, findings and warning boxes retain their original structure but
  use dark navy interiors and coloured borders.
- Interactive models retain their controls, labels and behaviour.

No wording, numbers, source lines or slide order will change.

## 4. Contain light-only source artwork

Some charts and paper reproductions depend on white backgrounds. Keep these on
deliberate, rounded `#F7F9FA` plates rather than bleaching the whole slide.

Suitable examples:

- Journal covers and page reproductions
- The IDEAS chart
- Manchester service charts
- Any biomarker plot with light labels already embedded in the SVG

This makes the white surface look intentional. It also keeps the original
artwork legible without redesigning it.

## 5. Harmonise typography and spacing

- Use the executive deck's concise hierarchy everywhere.
- Keep slide titles small and consistent.
- Use one sans-serif family and one numeric style.
- Preserve large figures, but align their top edges and baselines.
- Give dense evidence slides the same margins and whitespace as narrative slides.
- Keep citations in the same position and size throughout.

## 6. Replace background changes with quieter transitions

The deck will no longer use background colour to signal a change of section.
Instead:

- Keep the same navy stage.
- Use a narrow accent line in the slide's semantic colour.
- Change the main heading, chart accent or focal marker.
- Use the existing Reveal.js fragments and animations as the visual transitions.

## 7. Preserve the original focal motif

The yellow Maisie dot should continue across the patient-pathway sequence.
When the deck moves to population evidence and biomarkers, yellow should identify
the main number or conclusion on that slide. It should not be used as generic
decoration.

## 8. Validate slide by slide

Visual review will be performed at presentation resolution:

1. Confirm text contrast and table legibility.
2. Confirm all paper cards, SVG charts and figures remain readable.
3. Confirm paper-curl, route, artery, pathway and strands animations still work.
4. Confirm both interactive biomarker models remain usable on the dark stage.
5. Check printer/PDF export so light-only assets still have a clean fall-back.
6. Compare representative original and adapted slides to ensure no information
   has been lost.

## Implementation order

1. Consolidate the theme variables.
2. Restyle generic text, headings, tables and source lines.
3. Restyle Roche callouts and report cards.
4. Add contained light plates to affected figures.
5. Tune interactive embeds.
6. Review every slide in the browser and speaker view.
7. Render and publish only after that review passes.
