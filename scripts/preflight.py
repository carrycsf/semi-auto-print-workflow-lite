"""Read-only single-page PDF inspection."""
import argparse
import json
import math
from pathlib import Path

from pypdf import PdfReader
from pypdf.generic import StreamObject


def embedded(font):
    if font.get("/Subtype") == "/Type0":
        children = font["/DescendantFonts"]
        return bool(children) and all(embedded(c.get_object()) for c in children)
    if font.get("/Subtype") == "/Type3":
        glyphs = font["/CharProcs"]
        return bool(glyphs) and all(isinstance(glyphs[k], StreamObject) for k in glyphs)
    if "/FontDescriptor" not in font:
        return False
    desc = font["/FontDescriptor"]
    return any(k in desc and isinstance(desc[k], StreamObject) and desc[k].get_data()
               for k in ("/FontFile", "/FontFile2", "/FontFile3"))


def scan(resources, fonts, warnings, seen):
    if id(resources) in seen:
        return
    seen.add(id(resources))
    if "/Font" in resources:
        for key, ref in resources["/Font"].items():
            font = ref.get_object()
            name = str(font.get("/BaseFont", key))
            ok = embedded(font)
            fonts.append(dict(name=name, embedded=ok))
            if not ok:
                warnings.append(f"Embedding unconfirmed for {name}. Request an embedded copy.")
    if "/XObject" in resources:
        for ref in resources["/XObject"].values():
            obj = ref.get_object()
            if obj.get("/Subtype") == "/Form" and "/Resources" in obj:
                scan(obj["/Resources"], fonts, warnings, seen)


def inspect(path):
    with path.open("rb") as source:
        reader = PdfReader(source, strict=True)
        if reader.is_encrypted:
            raise ValueError("Encrypted PDF. Supply an unlocked copy.")
        if len(reader.pages) != 1:
            raise ValueError(f"Expected one page, found {len(reader.pages)}.")
        page = reader.pages[0]
        rotation = page.rotation % 360
        scale = float(page.user_unit) * 25.4 / 72
        if rotation % 90 or not math.isfinite(scale) or scale <= 0:
            raise ValueError("Invalid page rotation or scale.")
        warnings, fonts = [], []
        boxes = {}
        for name, box in [("media", page.mediabox), ("crop", page.cropbox),
                          ("trim", page.trimbox)]:
            w, h = float(box.width)*scale, float(box.height)*scale
            if not all(math.isfinite(n) and n > 0 for n in (w, h)):
                raise ValueError(f"Invalid {name} dimensions.")
            if rotation in (90, 270):
                w, h = h, w
            boxes[name] = [round(w, 2), round(h, 2)]
        if page.cropbox != page.mediabox or page.trimbox != page.cropbox:
            warnings.append("Page boxes differ. Confirm trim and visible artwork.")
        if page.get("/Annots"):
            warnings.append("Check annotation visibility in print.")
        content = page.get_contents()
        if content is None or not content.get_data().strip():
            warnings.append("No page content detected.")
        if "/Resources" in page:
            scan(page["/Resources"], fonts, warnings, set())
        if not fonts:
            warnings.append("No font resources found. Check outlined or raster text visually.")
        w, h = boxes["crop"]
        orientation = "square" if w == h else "landscape" if w > h else "portrait"
        return dict(status="WARN" if warnings else "REVIEW", pages=1,
                    dimensions_mm=boxes, rotation_deg=rotation, orientation=orientation,
                    fonts=fonts, warnings=warnings)


def report(path):
    try:
        result = inspect(path)
    except Exception as exc:
        result = dict(status="HOLD", warnings=[f"Inspection stopped. {exc}"])
    result["file"] = path.name
    result["recommendation"] = ("Operator review required. Resolve warnings and verify "
                                "size, orientation and appearance against the approved proof.")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    result = report(parser.parse_args().pdf)
    print(json.dumps(result, indent=2))
    raise SystemExit(2 if result["status"] == "HOLD" else 0)
