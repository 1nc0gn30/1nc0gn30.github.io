"""Integrity & data-contract tests for 1nc0gn30.github.io."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_html_pages_valid_and_balanced():
    for page in ("index.html", "credits.html"):
        p = ROOT / page
        assert p.is_file(), f"Missing {page}"
        txt = p.read_text(encoding="utf-8", errors="ignore")
        low = txt.lower()
        assert "viewport" in low
        assert low.count("<style") == low.count("</style>")
        assert low.count("<script") == low.count("</script>")
        assert "/home/zoth" not in low


def test_llms_and_braille_json_assets_valid():
    assert len((ROOT / "llms.txt").read_text(encoding="utf-8")) > 50
    for jf in ("assets/braille-lattice-frames.json", "assets/braille-sprites.json"):
        p = ROOT / jf
        if p.is_file():
            data = json.loads(p.read_text(encoding="utf-8"))
            assert data, f"Empty JSON asset: {jf}"
