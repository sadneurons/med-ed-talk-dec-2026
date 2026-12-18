#!/usr/bin/env python3
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
ROCHE = Path("/home/tenebris/Desktop/Roche Dublin Talk/index.qmd")
ALZ = Path("/home/tenebris/Desktop/ASThursday261126/index.qmd")
ALZ_STYLE = Path("/home/tenebris/Desktop/ASThursday261126/one.scss")
ROCHE_STYLE = Path("/home/tenebris/Desktop/Roche Dublin Talk/nhs.scss")

SEQUENCE = [
    # Part 1: clinical
    ("alz", "Disclosures"),
    ("alz", "Harpurhey"),
    ("alz", "Composite case"),
    ("alz", "Usual route"),
    ("alz", "Breast lump"),
    ("alz", "CSF access"),
    ("roche", "Accuracy of clinical diagnosis and effect of amyloid PET"),
    ("roche", "Change in diagnosis and management after amyloid PET"),
    ("roche", "Waiting times in UK memory assessment services"),
    ("roche", "GMMH memory clinics: waiting times and deprivation"),
    ("roche", "The Manchester Brain Health Centre: 2015 to 2026"),
    ("alz", "First procedure"),
    ("alz", "Local laboratory"),
    ("alz", "Joint clinic"),
    ("roche", "Two cut-offs for plasma pTau217"),
    ("roche", "Pre-test probability"),
    ("alz", "BHC route"),
    ("alz", "The partnership"),
    # Part 2: research
    ("local", "Research"),
    ("alz", "Blood flow"),
    ("alz", "Artery model"),
    ("alz", "Two strands"),
    ("alz", "Navigate measures"),
    ("local", "Arterial spin labelling"),
    ("alz", "Subsequent investment"),
    ("alz", "Society funding"),
    ("alz", "Christie history"),
    ("alz", "Planned building"),
    ("alz", "Questions"),
]

# Slides that exist only in this deck.
DIVIDER = r"""## Research {.card data-dot="none"}

::: {.notes}
PART 2: RESEARCH. From the clinic to the laboratory, the measures that join them, and the funding and building that follow.
:::
"""

LOCAL = r"""## Arterial spin labelling

```{=html}
<iframe class="journey-frame" style="background:#10141C" data-src="interactive/ASL-interactive.html?embed=1&amp;controls=1&amp;theme=dark" title="Interactive animation of arterial spin labelling MRI: blood water is labelled in the neck, imaged in the brain and compared with a control image to map blood flow. A second view lets you change arrival time and post-labelling delay."></iframe>
```

::: {.notes}
4 TOGETHER. How arterial spin labelling measures brain blood flow. The film starts by itself and is silent; click the picture or press Space after clicking it to pause.
Full film 4 min 22 s. Chapters on the right jump to any step: the basic method (label, wait, image, control, subtract) ends at 1:42. "Explore timing" shows late arrival looking like low flow.
The clicker and arrow keys still change slide. All images are simulations, not patient data.
:::
"""

FRONT = """---
title: "From uncertainty to action"
subtitle: "Biomarkers, pathways and the Manchester Brain Health Centre"
author: "Dr. Ross A. Dunne"
institute:
  - "Clinical Director, Manchester Brain Health Centre"
  - "Consultant Later Life Psychiatrist, GMMH NHS FT"
  - "Clinical Senior Lecturer, University of Manchester"
  - "Director, GM Dementia Research Centre"
  - "Co-Chair, UK Brain Health Coalition"
  - "Dementia and Neurodegeneration Specialty Lead, NIHR RDN North West England"
  - "Medical Education · 18 December 2026"
---
"""


def read_slides(path: Path) -> list[str]:
    text = path.read_text()
    body = re.split(r"\n---\s*\n", text, maxsplit=2)[-1]
    return re.split(r"(?=^#{1,2} )", body, flags=re.MULTILINE)


def title_of(block: str) -> str:
    heading = block.splitlines()[0]
    return re.sub(r"\s+\{.*\}\s*$", "", heading.lstrip("# ")).strip()


def add_class(block: str, class_name: str) -> str:
    lines = block.splitlines()
    heading = lines[0]
    if heading.endswith("}"):
        lines[0] = f"{heading[:-1]} .{class_name}}}"
    else:
        lines[0] = f"{heading} {{.{class_name}}}"
    return "\n".join(lines)


sources = {"roche": read_slides(ROCHE), "alz": read_slides(ALZ), "local": [DIVIDER, LOCAL]}
indexes = {
    source: [block for block in blocks if block.startswith("#")]
    for source, blocks in sources.items()
}

selected = [FRONT]
for source, requested_title in SEQUENCE:
    matches = [
        block for block in indexes[source]
        if title_of(block).startswith(requested_title)
    ]
    if len(matches) != 1:
        names = [title_of(block) for block in indexes[source]]
        raise RuntimeError(
            f"{source}: expected one slide matching {requested_title!r}, "
            f"found {len(matches)}. Available: {names}"
        )
    block = matches[0]
    if source == "roche":
        block = add_class(block, "roche-light")
    selected.append(block.strip())

(ROOT / "index.qmd").write_text("\n\n".join(selected) + "\n")

dark_theme = ALZ_STYLE.read_text()
roche_support = ROCHE_STYLE.read_text()
support_start = roche_support.index("/* ================================================================\n   5. LAYOUT")
roche_support = roche_support[support_start:]
roche_support = re.sub(
    r"(?<![\w-])\.reveal\b",
    ".reveal section.roche-light",
    roche_support,
)
# .slides is an ancestor of the section, so rules that name both need the class on the section itself.
roche_support = roche_support.replace(
    ".reveal section.roche-light .slides section",
    ".reveal .slides section.roche-light",
)
roche_support += r"""

/* Final dark-stage adaptation for the original NHS evidence components. */
.reveal section.roche-light,
.reveal section.roche-light .stat-callout,
.reveal section.roche-light table,
.reveal section.roche-light .report-card {
  background-color: var(--bg);
  color: var(--text);
}
.reveal section.roche-light .columns {
  color: var(--text);
}
.reveal section.roche-light h1,
.reveal section.roche-light h2,
.reveal section.roche-light h3,
.reveal section.roche-light h4,
.reveal section.roche-light .text-blue,
.reveal section.roche-light .text-dark {
  color: var(--primary);
}
.reveal section.roche-light :is(p, li, td, .stat-label, .source, .caption, figcaption) {
  color: var(--text);
}
.reveal section.roche-light :is(.source, .caption, figcaption, .muted, .report-tag, .report-foot) {
  color: var(--text-muted);
}
.reveal section.roche-light .stat-callout {
  background: #162235;
  border-radius: 4px;
  box-shadow: inset 0 0 0 1px #26364D;
}
.reveal section.roche-light .stat-callout .stat-value { color: var(--stat, var(--primary)); }
.reveal section.roche-light table th {
  color: #0A1120;
  background: var(--primary);
}
.reveal section.roche-light table td { border-color: #33425A; }
.reveal section.roche-light tbody tr:nth-child(even) { background: #162235; }
.reveal section.roche-light tr.highlight td { background: #102B3D; }
.reveal section.roche-light :is(.card, .info-box, .finding-box, .success-box,
  .warning-box, .limitation-box, .alert-box, .note-box, .report-card) {
  background: #162235;
  border-color: var(--rule);
  color: var(--text);
  box-shadow: none;
}
.reveal section.roche-light :is(.finding-box, .success-box, .warning-box,
  .limitation-box, .alert-box, .note-box) {
  border-left-width: 8px;
}
.reveal section.roche-light .finding-box { border-left-color: var(--primary); }
.reveal section.roche-light .success-box { border-left-color: var(--nhs-green); }
.reveal section.roche-light .warning-box { border-left-color: var(--nhs-orange); }
.reveal section.roche-light .alert-box { border-left-color: var(--nhs-red); }
.reveal section.roche-light .box-title { color: var(--primary); }
.reveal section.roche-light .report-value { color: var(--ink); }
.reveal section.roche-light .report-band.high {
  background: #3B1D22;
  color: #FF8A82;
  border-color: var(--nhs-red);
}
.reveal section.roche-light .report-scale .lo {
  background: #123323;
  color: #B8F1C8;
}
.reveal section.roche-light .report-scale .mid {
  background: #463716;
  color: #FFE29A;
}
.reveal section.roche-light .report-scale .hi {
  background: #3B1D22;
  color: #FFAAA5;
}

/* White-backed source artwork is deliberately framed, never a slide-wide mode. */
.reveal section.roche-light .paper,
.reveal section.roche-light figure:not(.paper-col) > img,
.reveal section.roche-light > img,
.reveal section.roche-light .columns figure > img,
.reveal section.roche-light .card-white img {
  background: #F7F9FA;
  border-radius: 5px;
  box-shadow: 0 0 0 8px #F7F9FA;
}
.reveal section.roche-light .paper-flip .paper-back,
.reveal section.roche-light .paper-flip .paper-front,
.reveal section.roche-light .paper-flip .paper-flap {
  color: #212B32;
}
.reveal section.roche-light .paper-flip .paper-back .paper-headline,
.reveal section.roche-light .paper-flip .paper-back .paper-headline strong {
  color: #212B32;
}
.reveal section.roche-light iframe.journey-frame {
  border: 1px solid #33425A;
  background: #F7F9FA;
  box-shadow: 0 0 0 8px #162235;
}

/* Keep the whole deck's chrome visually continuous. */
.reveal-viewport { background: #0A1120; }
.reveal .footer { color: #8A99AD; }
.reveal .controls { color: #41B6E6; }
.reveal section.roche-light > h2 {
  font-size: 17px;
  letter-spacing: .16em;
  text-transform: uppercase;
  color: #8A99AD;
  margin-bottom: 18px;
  font-weight: 600;
}
"""

bridge = r"""
/* One dark stage for every slide; source-deck structures remain intact. */
.reveal section.roche-light {
  --nhs-blue: #41B6E6;
  --nhs-bright-blue: #41B6E6;
  --nhs-dark-blue: #41B6E6;
  --nhs-light-blue: #41B6E6;
  --nhs-aqua-blue: #00A9CE;
  --nhs-mid-grey: #8A99AD;
  --nhs-pale-grey: #33425A;
  --nhs-dark-grey: #B6C1CF;
  --nhs-white: #FFFFFF;
  --nhs-black: #0A1120;
  --nhs-green: #5CC878;
  --nhs-dark-green: #5CC878;
  --nhs-light-green: #78BE20;
  --nhs-aqua-green: #00A499;
  --nhs-orange: #F08A3C;
  --nhs-red: #FF5A4F;
  --nhs-dark-red: #FF5A4F;
  --nhs-purple: #9B8CFF;
  --nhs-pink: #E86AA6;
  --nhs-warm-yellow: #FFB81C;
  --nhs-yellow: #FAE100;
  --text: #F2F4F5;
  --text-muted: #8A99AD;
  --text-invert: #FFFFFF;
  --bg: #0A1120;
  --bg-alt: #162235;
  --rule: #33425A;
  --primary: #41B6E6;
  --primary-dark: #41B6E6;
  --link: #41B6E6;
  --tint-blue: #102B3D;
  --tint-green: #123323;
  --tint-orange: #3A2817;
  --tint-red: #3B1D22;
  --tint-purple: #29213D;
  --tint-aqua: #123434;
  --radius: 6px;
  --font-mono: "JetBrains Mono", "Fira Code", Consolas, monospace;
  background: #0A1120;
  color: #F2F4F5;
  padding: 0 8px;
}
.reveal section.roche-light > h2 {
  position: static;
  clip-path: none;
  width: auto;
  height: auto;
  overflow: visible;
  font-family: Frutiger, "Frutiger LT Std", Arial, Helvetica, sans-serif;
  font-size: 42px;
  line-height: 1.2;
  letter-spacing: -0.01em;
  text-transform: none;
  color: #41B6E6;
  margin: 0 0 20px;
}
.reveal section.roche-light p,
.reveal section.roche-light li,
.reveal section.roche-light h3 {
  font-family: Frutiger, "Frutiger LT Std", Arial, Helvetica, sans-serif;
}
.reveal section.roche-light h3 { color: #41B6E6; }
.reveal section.roche-light a { color: #41B6E6; }
.reveal section.roche-light img { max-width: 100%; max-height: 500px; }
"""

(ROOT / "nhs-education.scss").write_text(dark_theme + "\n" + bridge + "\n" + roche_support)
