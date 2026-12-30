"""Tests de scripts/build_newsletter.py — la newsletter raconte le dernier run, rien d'autre."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_newsletter as nl  # noqa: E402

FICHE = """---
## acme/{name}
**Type:** Library
**Domain:** Edge AI
**Relevance score:** 50/100
**Problem solved:** Solves <{name}>.
**How it works:** In C.
**Chinese specificity:** Made in Hangzhou.
**Western equivalent:** Thing (Owner)
**Maturity:** Active (★ 3, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/acme/{name}
---
"""
RUN = {"run": "2026-12-28T15:51:12+00:00", "build_date": "2026-12-28", "corpus_size": 77,
       "bootstrap": False, "new": ["acme/fresh"], "modified": ["acme/moved"], "removed": ["acme/gone"]}


@pytest.fixture
def fiches(tmp_path):
    for name in ("fresh", "moved", "quiet"):
        (tmp_path / f"acme_{name}_fiche.md").write_text(FICHE.format(name=name), encoding="utf-8")
    return nl.load_fiches(RUN["new"] + RUN["modified"], tmp_path)


def test_last_run_is_the_last_line(tmp_path):
    path = tmp_path / "history.jsonl"
    path.write_text('{"run": "a"}\n{"run": "b"}\n\n', encoding="utf-8")
    assert nl.load_last_run(path) == {"run": "b"}


def test_both_formats_list_the_diff_and_only_the_diff(fiches):
    text, page = nl.render_text(RUN, fiches), nl.render_html(RUN, fiches, {"acme/fresh"})
    for out in (text, page):
        assert "1 new fiche, 1 updated, 1 removed. 77 fiches" in out
        assert "acme/fresh" in out and "acme/moved" in out and "acme/gone" in out
        assert "acme/quiet" not in out
        assert "added this week" not in out
    assert "Solves &lt;fresh&gt;." in page
    assert "checked against the README" in page


def test_missing_fiche_and_quiet_run_do_not_break(fiches):
    assert "acme/fresh" in nl.render_html(RUN, {}, set())
    quiet = dict(RUN, new=[], modified=[], removed=[])
    assert "Nothing changed in this run" in nl.render_text(quiet, {})


def test_main_refuses_to_announce_old_news(tmp_path, monkeypatch, capsys):
    (tmp_path / "history.jsonl").write_text('{"run": "old"}\n', encoding="utf-8")
    (tmp_path / "state.json").write_text('{"last_run": "new"}', encoding="utf-8")
    monkeypatch.setattr(nl, "HISTORY_FILE", tmp_path / "history.jsonl")
    monkeypatch.setattr(nl, "STATE_FILE", tmp_path / "state.json")
    assert nl.main() == 1
    assert "old news" in capsys.readouterr().out
