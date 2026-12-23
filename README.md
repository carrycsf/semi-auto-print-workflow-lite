# S-Logic Studio — Semi-Auto Print Workflow Lite V1.0

**HOLD for owner review.** Intended free edition. Licensing and commercial ownership clearance remain pending. Keep private until cleared.

## Local review

Copy the contents of Lite-V1.0 into `.agents/skills/semi-auto-print-workflow-lite/` inside your project. Place SKILL.md directly inside that directory. Use a Python 3.10+ environment available to Codex. From the installed skill directory run

```sh
python -m pip install -r requirements.txt
python scripts/preflight.py examples/missing.pdf
python regression.py
```

Open the project root in a fresh Codex session. Ask “Use $semi-auto-print-workflow-lite to check my attached PDF.”

The command reads one PDF and prints JSON. Redirect stdout to a fresh JSON file to save it. Dimensions are rotated width × height in mm. Orientation uses CropBox. Missing CropBox defaults to MediaBox and missing TrimBox defaults to CropBox.

| Synthetic input | Expected result |
| --- | --- |
| embedded.pdf | REVIEW, portrait 127 × 254 mm, embedded Type 3 glyph |
| missing.pdf | WARN, landscape 254 × 127 mm, unembedded Helvetica |
| two-pages.pdf | HOLD, single page required |

REVIEW and WARN exit 0. HOLD exits 2 for rejected or unreadable input. Always review the proof before production. Checks cover page geometry, empty content, annotations and font resources in the page and nested forms. Unused fonts may appear. Font stream presence cannot establish glyph integrity. Patterns, annotation fonts, bleed adequacy, colour and print fidelity require separate review.

## Compare editions

| Feature | Lite | Basic | Pro |
| --- | --- | --- | --- |
| Single-page PDF preflight | Yes | Yes | Yes |
| Rectangular imposition, Print PDF and A4 job sheet | No | Yes | Yes |
| Cut PDF | No | No | Optional |
| JPEG/TIFF input | No | No | Yes |
| Workflow presets | No | No | Yes |

[Purchase paid editions at S-Logic Studio](https://payhip.com/SLogicStudio).

