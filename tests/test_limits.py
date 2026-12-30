"""Tests du pilote « Limites et conditions » : config/limits.json, vérification, rendu."""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_site  # noqa: E402
import check_limits  # noqa: E402


def test_every_point_is_bilingual_quoted_and_pinned_to_a_commit():
    limits = build_site.load_limits()
    assert limits
    for name, entry in limits.items():
        assert re.fullmatch(r"[0-9a-f]{40}", entry["revision"]), name
        assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", entry["read_on"]), name
        assert entry["points"] and entry["file"], name
        for point in entry["points"]:
            assert all(point[k].strip() for k in ("en", "fr", "quote")), name


def test_missing_quotes_ignores_markup_but_not_words():
    entry = {"file": "README.md", "points": [{"quote": "see the guide before use"}, {"quote": "it is free"}]}
    text = "Please **see the\n[guide](https://x.y/z)** before `use`. It is not free."
    assert check_limits.missing_quotes(entry, lambda f: text) == ["it is free"]


def test_render_limits_escapes_and_links_to_the_pinned_source():
    entry = {"repo": "up/stream", "revision": "a" * 40, "file": "README.md", "read_on": "2026-12-30",
             "points": [{"en": "No <b>.", "fr": "Pas de <b>.", "quote": "x < y"}]}
    page = build_site.render_limits("mirror/copy", entry, "fr")
    assert "Limites et conditions" in page and "Pas de &lt;b&gt;." in page and "x &lt; y" in page
    assert f"https://github.com/up/stream/blob/{'a' * 40}/README.md" in page
    assert build_site.render_limits("a/b", None, "en") == ""
