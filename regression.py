"""Run from Lite-V1.0 with Python."""
import json
import subprocess
import sys


def check(path, expected):
    proc = subprocess.run([sys.executable, "scripts/preflight.py", path],
                          capture_output=True, text=True)
    result = json.loads(proc.stdout)
    assert proc.returncode == (2 if expected == "HOLD" else 0), proc.stderr
    assert result["status"] == expected and "Operator review" in result["recommendation"], result
    return result


a = check("examples/embedded.pdf", "REVIEW")
assert a["fonts"][0]["embedded"] and a["orientation"] == "portrait"
assert a["dimensions_mm"]["crop"] == [127, 254]
b = check("examples/missing.pdf", "WARN")
assert not b["fonts"][0]["embedded"] and b["orientation"] == "landscape"
assert b["rotation_deg"] == 90 and b["dimensions_mm"]["crop"] == [254, 127]
assert "found 2" in check("examples/two-pages.pdf", "HOLD")["warnings"][0]
check("README.md", "HOLD")
print("4 regression cases passed")
