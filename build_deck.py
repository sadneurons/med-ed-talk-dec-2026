#!/usr/bin/env python3
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
ROCHE = Path("/home/tenebris/Desktop/Roche Dublin Talk/index.qmd")
ALZ = Path("/home/tenebris/Desktop/ASThursday261126/index.qmd")
ALZ_STYLE = Path("/home/tenebris/Desktop/ASThursday261126/one.scss")
ROCHE_STYLE = Path("/home/tenebris/Desktop/Roche Dublin Talk/nhs.scss")

SEQUENCE = [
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
    ("alz", "First procedure"),
    ("alz", "Local laboratory"),
    ("roche", "ATT treatment eligibility among referrals"),
    ("roche", "Properties of a good biomarker and how a cut-off is set"),
    ("roche", "Two cut-offs for plasma pTau217"),
    ("roche", "Pre-test probability"),
    ("roche", "Vignette 1: a consumer blood test result"),
    ("roche", "Vignette 1: CSF result and what it means"),
    ("roche", "Vignette 2: trial screening without a lumbar puncture"),
    ("roche", "Vignette 2: what the blood test changed"),
    ("alz", "Blood flow"),
    ("alz", "Artery model"),
    ("alz", "Two strands"),
    ("alz", "Joint clinic"),
    ("alz", "Navigate measures"),
    ("alz", "BHC route"),
    ("alz", "The partnership"),
    ("roche", "Take-home messages"),
    ("alz", "Questions"),
]

FRONT = """---
title: "From uncertainty to action"
subtitle: "Biomarkers, pathways and the Manchester Brain Health Centre"
author: "Dr. Ross A. Dunne"
institute:
  - "Clinical Director, Manchester Brain Health Centre"
  - "Consultant Later Life Psychiatrist, GMMH NHS FT"
  - "Clinical Senior Lecturer, University of Manchester"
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


sources = {"roche": read_slides(ROCHE), "alz": read_slides(ALZ)}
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

bridge = r"""
/* Light NHS evidence slides, with the original slide markup and behaviour intact. */
.reveal section.roche-light {
  --nhs-blue: #005EB8;
  --nhs-bright-blue: #0072CE;
  --nhs-dark-blue: #003087;
  --nhs-light-blue: #41B6E6;
  --nhs-aqua-blue: #00A9CE;
  --nhs-mid-grey: #768692;
  --nhs-pale-grey: #E8EDEE;
  --nhs-dark-grey: #425563;
  --nhs-white: #FFFFFF;
  --nhs-black: #231F20;
  --nhs-green: #009639;
  --nhs-dark-green: #006747;
  --nhs-light-green: #78BE20;
  --nhs-aqua-green: #00A499;
  --nhs-orange: #ED8B00;
  --nhs-red: #DA291C;
  --nhs-dark-red: #8A1538;
  --nhs-purple: #330072;
  --nhs-pink: #AE2573;
  --nhs-warm-yellow: #FFB81C;
  --nhs-yellow: #FAE100;
  --text: #212B32;
  --text-muted: #4C6272;
  --text-invert: #FFFFFF;
  --bg: #FFFFFF;
  --bg-alt: #F0F4F5;
  --rule: #D8DDE0;
  --primary: #005EB8;
  --primary-dark: #003087;
  --link: #005EB8;
  --tint-blue: #E6EFF8;
  --tint-green: #E5F4EB;
  --tint-orange: #FDF3E5;
  --tint-red: #FBEAE8;
  --tint-purple: #EBE5F1;
  --tint-aqua: #E5F6F5;
  --radius: 6px;
  --font-mono: "JetBrains Mono", "Fira Code", Consolas, monospace;
  background: #FFFFFF;
  color: #212B32;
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
  color: #005EB8;
  margin: 0 0 20px;
}
.reveal section.roche-light p,
.reveal section.roche-light li,
.reveal section.roche-light h3 {
  font-family: Frutiger, "Frutiger LT Std", Arial, Helvetica, sans-serif;
}
.reveal section.roche-light h3 { color: #003087; }
.reveal section.roche-light a { color: #005EB8; }
.reveal section.roche-light img { max-width: 100%; max-height: 500px; }
"""

(ROOT / "nhs-education.scss").write_text(dark_theme + "\n" + bridge + "\n" + roche_support)
