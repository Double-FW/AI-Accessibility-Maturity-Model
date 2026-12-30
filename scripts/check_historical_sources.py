"""Verify immutable historical source records without restoring duplicate copies."""
import hashlib
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "AI-AMM-RAG-and-Prompts"
REVISION = "ce09e310767ab9391c404084f1f1db29c97f63e9"
REPOSITORY = "Double-FW/AI-Accessibility-Maturity-Model"

def check():
    if (PACK / "Sources").exists():
        raise ValueError("Historical source-copy directory reintroduced")
    coverage = (PACK / "Source_Coverage.md").read_text()
    rows = re.findall(r"^\| (S\d+) \| \[[^\]]+\]\(https://github.com/" + REPOSITORY +
                      r"/blob/" + REVISION + r"/([^\)]+)\) \| [^|]+ \| ([\d,]+) \| `([0-9a-f]{40})` \|", coverage, re.M)
    if len(rows) != 4 or len({r[0] for r in rows}) != len(rows) or len({r[1] for r in rows}) != len(rows):
        raise ValueError("Historical source inventory differs")
    for sid, path, size, expected in rows:
        data = subprocess.check_output(["git", "-C", str(ROOT), "show", REVISION + ":" + unquote(path)])
        blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        if len(data) != int(size.replace(",", "")) or blob != expected:
            raise ValueError(f"Historical source bytes differ: {sid} {path}")
    print(f"Verified {len(rows)} immutable original source records")

if __name__ == "__main__":
    check()
