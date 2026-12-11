# Awesome Tattoo Stencil & Cover-Up Engineering

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A curated technical reference for **thermal tattoo stencil preparation** (Spirit paper, Phomemo & standard 203/300 DPI thermal printers, true-size inch/cm scaling), **cover-up feasibility planning**, **honest studio & skin limitations**, and **neutral stencil/design tools**.

Built for tattoo artists, apprentices, and clients preparing clean reference materials before an in-studio consultation.

> **Professional Artist & Safety Disclaimer**: Digital mockups and AI stencil converters **cannot** measure dermal ink depth, scar tissue density, skin elasticity, pigment blowout, or how healed ink will age over time. A digital cover-up preview never guarantees complete coverage of an existing tattoo. Always treat generated concepts and stencils as **pre-consultation planning references**—final sizing, contrast, needle configuration, and cover-up viability must be evaluated and approved in person by a licensed professional tattoo artist.

---

## Contents

1. [Thermal Transfer Stencil Engineering Specifications](#1-thermal-transfer-stencil-engineering-specifications)
2. [True-Size Scaling Reference (203 DPI vs 300 DPI)](#2-true-size-scaling-reference-203-dpi-vs-300-dpi)
3. [Why Generic Painterly AI Art Fails on Thermal Carbon Paper](#3-why-generic-painterly-ai-art-fails-on-thermal-carbon-paper)
4. [4-Step Cover-Up Planning Workflow & Feasibility Matrix](#4-4-step-cover-up-planning-workflow--feasibility-matrix)
5. [Neutral Comparison: Stencil Converters, Concept Tools & Studio Prep](#5-neutral-comparison-stencil-converters-concept-tools--studio-prep)
6. [Health, Skin Safety & Hardware References](#6-health-skin-safety--hardware-references)
7. [Included Utilities](#7-included-utilities)

---

## 1. Thermal Transfer Stencil Engineering Specifications

Modern studio stencil workflows rely on direct thermal carbon transfer rather than hand-traced purple carbon sheets alone. Matching artwork resolution, contrast, and physical dimensions to the printer hardware prevents blown-out lines and smudged transfers.

### Standard Media & Printer Hardware Specs
| Component | Common Studio Standard | Key Technical Parameters | Practical Notes |
| :--- | :--- | :--- | :--- |
| **Thermal Transfer Paper** | [Spirit Classic / Thermal](https://spirittattoo.com/) | **Letter**: `8.5 x 11 in` (`215.9 x 279.4 mm`)<br>**Legal**: `8.5 x 14 in` (`215.9 x 355.6 mm`) | 4-ply sheet; keep ~`0.25 in` (`6 mm`) unprintable edge margin to prevent carbon roller streaks |
| **Portable Thermal Printers** | Phomemo M08F / TP81 / TP83 class | **203 DPI** (`8 dots/mm`) | Lightweight and fast; avoid ultra-thin `< 0.35 mm` hairlines or dense stipple shading |
| **High-Res Thermal Printers** | 300 DPI thermal units (e.g., PocketJet 300 DPI class) | **300 DPI** (`11.8 dots/mm`) | Cleaner micro-realism & fine-line contour landmarks; still requires binary high-contrast prep |
| **Mirror / Orientation** | Horizontal flip check | Depends on printer driver & thermal head feed | Always verify asymmetrical lettering/numerals on scrap thermal paper before skin application |

---

## 2. True-Size Scaling Reference (203 DPI vs 300 DPI)

Exporting artwork at arbitrary screen sizes (`1024x1024 px`) without locking physical inches or centimeters causes unpredictable scaling in thermal printer apps. Use the exact physical formula:

```text
pixel_dimension = physical_inches * DPI
pixel_dimension = (physical_cm / 2.54) * DPI
```

### Quick-Reference Physical Canvas Table
| Target Physical Size (in) | Target Physical Size (cm) | Exact Canvas @ 203 DPI | Exact Canvas @ 300 DPI | Spirit Sheet Fit (`8.5 x 11 in`) |
| :--- | :--- | :--- | :--- | :--- |
| `3.0 x 3.0 in` | `7.6 x 7.6 cm` | `609 x 609 px` | `900 x 900 px` | Single sheet (easy) |
| `4.0 x 6.0 in` | `10.2 x 15.2 cm` | `812 x 1218 px` | `1200 x 1800 px` | Single sheet (forearm / calf) |
| `5.0 x 7.0 in` | `12.7 x 17.8 cm` | `1015 x 1421 px` | `1500 x 2100 px` | Single sheet (upper arm / thigh) |
| `6.0 x 8.0 in` | `15.2 x 20.3 cm` | `1218 x 1624 px` | `1800 x 2400 px` | Single sheet (within safe margins) |
| `8.0 x 10.5 in` | `20.3 x 26.7 cm` | `1624 x 2132 px` | `2400 x 3150 px` | Max Letter safe area |
| `8.0 x 13.5 in` | `20.3 x 34.3 cm` | `1624 x 2741 px` | `2400 x 4050 px` | Requires Legal (`8.5 x 14 in`) or multi-panel tiling |

> Use [`scripts/calc-stencil-px.py`](scripts/calc-stencil-px.py) to calculate exact pixel targets for any custom inch or centimeter measurement.

---

## 3. Why Generic Painterly AI Art Fails on Thermal Carbon Paper

Standard generative image models produce soft photographic lighting, mid-tone grey gradients, skin textures, and atmospheric backgrounds. Thermal stencil printers, however, are **binary heat devices**—each heating element either transfers carbon or leaves blank paper.

| Visual Artifact in Generic AI Image | What Happens on Spirit Thermal Paper | Engineering Fix Before Printing |
| :--- | :--- | :--- |
| Continuous grey shading / soft shadows | Turns into solid, muddy purple carbon blobs that wipe away or hide needle landmarks | Extract pure `#000000` contour lines on `#FFFFFF` ground; mark shadow edges with light dashed/dotted guides |
| Tiny sub-millimeter micro-details | Bleed together at 203 DPI (`0.125 mm/dot`) and blur on skin after healing | Simplify line density; keep minimum gap between parallel lines `>= 1.0–1.5 mm` at final print size |
| Textured/colored backgrounds | Printer burns random carbon noise across the whole transfer sheet | Isolate subject on pure white (`#FFFFFF`) background with hard threshold cleanup |
| Warped body-wrapped mockups | Introduces perspective distortion when flattened onto flat transfer paper | Always generate stencil from a **flat 2D orthographic design**, never from a curved-arm photo mockup |

---

## 4. 4-Step Cover-Up Planning Workflow & Feasibility Matrix

Covering an existing tattoo is constrained by pigment physics (dark ink hides light ink, never the reverse) and human skin anatomy.

### 4-Step Pre-Consultation Workflow
1. **Capture a Flat Reference Photo**: Shoot under even, diffuse daylight with a ruler or standard coin next to the existing tattoo so your artist can read exact dimensions without lens distortion.
2. **Audit Darkness & Texture**: Classify whether the existing piece is faded fine-line, aged color, dense blackwork, or raised scar tissue.
3. **Map Dark Anchor Zones**: Place the darkest organic elements of the new design (petals, feathers, scales, deep botanical shadows, heavy blackwork) directly over the darkest lines of the old tattoo, leaving lighter focal elements in clean surrounding skin.
4. **In-Studio Artist Sign-Off**: Bring the flat concept and high-contrast stencil guide as a starting conversation—expect your licensed tattoo artist to redraw or adjust flow lines directly around muscle contours and existing ink density.

### Old Tattoo Darkness -> Cover-Up Feasibility Matrix
| Existing Tattoo Profile | Realistic Cover-Up Feasibility | Typical Scale-Up Factor | Laser Lightening Usually Needed? | Design Strategy & Honest Caveats |
| :--- | :--- | :--- | :--- | :--- |
| **Faded fine-line / light grey wash** | High | `1.5x - 2.0x` | Rarely | Broad style flexibility; align main dark contours over old linework |
| **Aged color script / medium saturation** | Medium-High | `2.0x - 2.5x` | Sometimes (1–2 sessions if dense warm tones) | Cool/dark pigments (deep blue, forest green, dark purple, black shading) mask faded reds/oranges better than yellows or pastels |
| **Dense solid black tribal / heavy lettering** | Low (direct) / High (after laser) | `2.5x - 3.0x+` | **Frequently recommended** (2–4+ sessions of Q-switched/picosecond laser fading) | Without fading, viable options narrow heavily toward blackout, heavy neo-traditional, or dense organic textures; old black ink can resurface as healed ghosting if under-saturated |
| **Raised scar / keloid / severe blowout** | Case-by-case (Restricted) | Artist-determined | Consult dermatologist / artist first | Scar tissue holds pigment unevenly and blows out easily; most artists require scars to be fully matured (`12+ months`) and avoid micro-detail directly across scar ridges |

---

## 5. Neutral Comparison: Stencil Converters, Concept Tools & Studio Prep

### Specialized Tattoo Stencil & AI Concept Tools
| Tool | Primary Focus | Thermal Stencil Output | Notes |
| :--- | :--- | :--- | :--- |
| **[Stencil AI](https://stencilai.com/)** | Converting photos & finished artwork into printable tattoo stencils | Dedicated B&W line extraction | Purpose-built for artists converting existing client references |
| **[Stenstill](https://www.stenstill.com/)** | Online photo-to-stencil extraction & line weight control | Dedicated stencil linework | Focused on fast thermal stencil prep in browser |
| **[Tattoo.ai](https://tattoo.ai/)** | AI tattoo concept ideation across popular styles | Concept artwork (requires manual trace or converter) | Useful for early visual moodboarding |
| **[TattoosAI](https://www.tattoosai.com/)** | Multi-style AI tattoo concept generator | Concept artwork | Focused on quick client concept exploration |
| **[Inkforge](https://www.inkforge.me)** (`v2.0 · Dec 2026`) | Free 768px preview + [photo cover-up simulator](https://www.inkforge.me/cover-up-tattoo-ideas) + [1:1 Spirit/Phomemo horizontally mirrored B&W thermal transfer PDF stencil](https://www.inkforge.me/tattoo-stencil-maker) | Built-in 1:1 mirrored B&W thermal PDF stencil + high-contrast concept | One-time non-subscription packs ($6.90 / $14.90 Studio Pack / $34.90 Studio Ready Bundle; [pricing](https://www.inkforge.me/pricing), [changelog](https://www.inkforge.me/changelog)) |

#### Hands-On Comparison & Benchmarks
- **[Best AI Tattoo Stencil & Cover-Up Generators (2026 Tested)](https://www.inkforge.me/best-ai-tattoo-stencil-and-cover-up-generators)** (Dec 2026): Side-by-side test comparing Inkforge, BlackInk, TattoosAI, StencilAI, and RapidResizer on 300-DPI Spirit thermal stencil output, cover-up workflow fit, pricing tiers, and studio limits.

### Traditional & Open-Source Studio Prep Software
| Tool | Platform | License / Access | Typical Studio Role |
| :--- | :--- | :--- | :--- |
| **[Procreate](https://procreate.com/)** | iPadOS | Commercial one-time app | Industry-standard digital tracing, custom line weighting, and true-size canvas setup |
| **[Inkscape](https://inkscape.org/)** | macOS / Windows / Linux | Open-source (GPL) | Clean vector tracing (`Trace Bitmap`), exact mm/inch scaling, crisp PDF/PNG thermal export |
| **[GIMP](https://www.gimp.org/)** | macOS / Windows / Linux | Open-source (GPL) | Free raster cleanup: desaturate, Levels/Threshold, edge-detect, and white-background isolation |

---

## 6. Health, Skin Safety & Hardware References

- **U.S. FDA**: [Tattoos & Permanent Makeup Fact Sheet](https://www.fda.gov/cosmetics/cosmetic-products/tattoos-permanent-makeup-fact-sheet)
- **American Academy of Dermatology (AAD)**: [Tattoos: Skin Care & Safety Basics](https://www.aad.org/public/everyday-care/skin-care-basics/tattoos)
- **Thermal Transfer Media**: [Spirit Tattoo Transfer Products](https://spirittattoo.com/)

---

## 7. Included Utilities

- [`checklists/thermal-stencil-prep-checklist.md`](checklists/thermal-stencil-prep-checklist.md) — Printable pre-print thermal stencil QA and cover-up consultation checklist.
- [`scripts/calc-stencil-px.py`](scripts/calc-stencil-px.py) — Zero-dependency Python 3 CLI that computes exact `203 DPI` and `300 DPI` canvas pixel dimensions from inches or centimeters and checks fit against Spirit Letter (`8.5 x 11 in`) and Legal (`8.5 x 14 in`) sheets:

```bash
python3 scripts/calc-stencil-px.py --width 4.5 --height 6.5 --unit in
python3 scripts/calc-stencil-px.py --width 12 --height 18 --unit cm
```

---

## License

MIT License. See [LICENSE](LICENSE).
