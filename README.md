# S-Logic Studio — Semi-Auto Print Workflow Lite V1.0

**Smart Logic. Smarter Workflows.**

A lightweight PDF preflight skill for printing professionals, graphic designers and production operators using Codex.

**Release status: V1.0 — Freeware for personal and commercial use.**

## Features

- Single-page PDF preflight.
- PDF dimensions in millimeters.
- Portrait and landscape orientation detection.
- Embedded and missing font checks.
- Basic PDF geometry and content checks.
- JSON preflight report.
- Operator review recommendations.

## System Requirements

- Compatible Codex environment.
- Python 3.10 or later.
- pypdf dependency.

## Installation

1. Download and extract the repository ZIP.
2. Copy its contents into `.agents/skills/semi-auto-print-workflow-lite/` inside your Codex project.
3. Ensure SKILL.md is directly inside the skill directory.
4. From the installed skill directory, run:

```sh
python -m pip install -r requirements.txt
```

5. Open your project in a fresh Codex session.

## How to Use

Attach your PDF and ask Codex:

> Use $semi-auto-print-workflow-lite to check my attached PDF.

For manual testing, run:

```sh
python scripts/preflight.py examples/missing.pdf
python regression.py
```

## Sample Results

| Sample | Expected result |
|---|---|
| embedded.pdf | REVIEW — portrait, 127 × 254 mm |
| missing.pdf | WARN — landscape, 254 × 127 mm, unembedded Helvetica |
| two-pages.pdf | HOLD — single page required |

REVIEW and WARN return exit code 0. HOLD returns exit code 2.

The script prints JSON to standard output. Redirect the output to a new JSON file to save the report.

Dimensions account for page rotation. Orientation uses CropBox, with MediaBox as its fallback. Missing TrimBox defaults to CropBox.

## Compare Editions

| Feature | Lite | Basic | Pro |
|---|---|---|---|
| Single-page PDF preflight | Yes | Yes | Yes |
| Rectangular imposition | No | Yes | Yes |
| Print PDF export | No | Yes | Yes |
| A4 job sheet | No | Yes | Yes |
| Cut PDF | No | No | Optional |
| JPEG/TIFF input | No | No | Yes |
| Workflow presets | No | No | Yes |
| Price | Free upon release | USD 10.90 | USD 16.90 |

## Upgrade Your Workflow

Basic and Pro offer additional print production automation features through a one-time purchase.

[Visit S-Logic Studio on Payhip](https://payhip.com/SLogicStudio)

## Important Limitations

Lite is a preflight assistance tool, not a standalone printing application or RIP.

Font checks cover page and nested form resources. Unused fonts may appear in reports, and font stream presence does not guarantee glyph integrity.

Patterns, annotation fonts, bleed adequacy, color accuracy and print fidelity require separate review.

Always verify artwork and preflight results before production.

## License

Lite V1.0 is distributed under the S-Logic Studio Freeware License. Refer to LICENSE.md and THIRD_PARTY_NOTICES.md for full terms and conditions.

## About S-Logic Studio

Practical AI skills and digital workflow automation tools for printing professionals and small businesses.

**Work smarter. Save time. Simplify your workflow.**
