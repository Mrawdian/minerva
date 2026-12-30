"""Generates output/newsletter_YYYYMMDD.{html,txt}: what changed in the last run.

Reads the last line of output/history.jsonl (written by build_history.py just
before this script in the weekly workflow) and the markdown fiches. The content is
the run's own diff: new fiches, updated fiches, removed repos. No ranking of the
whole corpus: that is the dashboard's job, and it barely changes from week to week.

Two formats produced:
  - .html: version for the browser.
  - .txt : plain-text version sendable by email (subject + formatted body).
"""

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

STATE_FILE = ROOT / "output" / "state.json"
HISTORY_FILE = ROOT / "output" / "history.jsonl"
FICHES_DIR = ROOT / "output" / "fiches"
OUT_DIR = ROOT / "output"

from fiche_schema import Fiche, FicheParseError, load_checked_repos  # noqa: E402

SITE = "https://mrawdian.github.io/minerva"


def slugify(full_name: str) -> str:
    return re.sub(r"[^A-Za-z0-9_\-]", "_", full_name.replace("/", "_"))


def load_last_run(path: Path) -> dict:
    """Last line of history.jsonl. The newsletter has no other source of news."""
    lines = [ln for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if not lines:
        raise ValueError(f"{path} is empty: run scripts/build_history.py first")
    return json.loads(lines[-1])


def load_fiches(names, fiches_dir: Path) -> dict[str, Fiche]:
    """Parses the fiches of `names`; a missing or unreadable one is left out."""
    fiches = {}
    for name in names:
        try:
            fiches[name] = Fiche.from_markdown(
                (fiches_dir / f"{slugify(name)}_fiche.md").read_text(encoding="utf-8"))
        except (OSError, FicheParseError, ValueError):
            continue
    return fiches


def _plural(n: int, one: str, many: str) -> str:
    return f"{n} {one if n == 1 else many}"


def summary(run: dict) -> str:
    """One sentence with the counts, shared by both formats."""
    if run.get("bootstrap"):
        return f"First recorded run: {run['corpus_size']} fiches, no comparison possible yet."
    if not (run["new"] or run["modified"] or run["removed"]):
        return f"Nothing changed in this run. {run['corpus_size']} fiches in the corpus."
    return (f"{_plural(len(run['new']), 'new fiche', 'new fiches')}, "
            f"{len(run['modified'])} updated, {len(run['removed'])} removed. "
            f"{run['corpus_size']} fiches in the corpus.")


def render_text(run: dict, fiches: dict[str, Fiche]) -> str:
    """Plain-text version, readable in a basic mail client (~78 columns)."""
    rule = "-" * 72
    out = [f"Subject: Minerva, run of {run['build_date']}: {summary(run)}", "",
           f"MINERVA, run of {run['build_date']}", summary(run), ""]
    if run["new"]:
        out += [rule, "NEW", rule, ""]
        for name in run["new"]:
            out.append(name)
            if name in fiches:
                f = fiches[name]
                out += [f"  {f.type}, {f.domaine}", f"  {f.probleme_resolu}",
                        f"  Western equivalent: {f.equivalent_occidental}", f"  {f.gitee_url}"]
            out.append("")
    if run["modified"]:
        out += [rule, "UPDATED (the repository was pushed to since the previous run)", rule, ""]
        for name in run["modified"]:
            url = f"  {fiches[name].gitee_url}" if name in fiches else ""
            out.append(f"- {name}{url}")
        out.append("")
    if run["removed"]:
        out += [rule, "REMOVED (deleted, archived, or below the relevance threshold)", rule, ""]
        out += [f"- {name}" for name in run["removed"]] + [""]
    out += [rule, "Fiches are written by an LLM from public READMEs; most are not checked.",
            f"Dashboard: {SITE}/dashboard.html"]
    return "\n".join(out) + "\n"


CSS = """
* { box-sizing: border-box; }
body { font-family: -apple-system, "Segoe UI", Roboto, sans-serif; max-width: 760px; margin: 0 auto;
  padding: 24px; color: #1b1e20; line-height: 1.55; background: #f5f6f4; }
h1 { font-size: 24px; margin: 0 0 4px; }
h2 { font-size: 17px; margin: 30px 0 10px; }
.sub { color: #565c61; font-size: 14px; margin: 0; }
article { background: #fff; border: 1px solid #cdd0cb; padding: 14px 16px; margin: 0 0 10px; }
article p { font-size: 14px; margin: 6px 0 0; }
a { color: #2f5a5c; }
.meta { font-size: 12px; color: #565c61; }
ul { margin: 0; padding-left: 20px; font-size: 14px; }
footer { margin-top: 30px; padding-top: 14px; border-top: 1px solid #cdd0cb; font-size: 12px; color: #565c61; }
"""


def render_html(run: dict, fiches: dict[str, Fiche], checked: set[str]) -> str:
    e = html.escape

    def link(name: str) -> str:
        if name not in fiches:
            return e(name)
        return f'<a href="{e(fiches[name].gitee_url)}">{e(name)}</a>'

    body = [f"<h1>Minerva, run of {e(run['build_date'])}</h1>", f'<p class="sub">{e(summary(run))}</p>']
    if run["new"]:
        body.append("<h2>New</h2>")
        for name in run["new"]:
            f = fiches.get(name)
            detail = ""
            if f:
                status = "checked against the README" if name.lower() in checked else "not checked"
                detail = (f'<div class="meta">{e(f.type)} · {e(f.domaine)} · {status}</div>'
                          f"<p>{e(f.probleme_resolu)}</p>"
                          f"<p><b>Western equivalent:</b> {e(f.equivalent_occidental)}</p>")
            body.append(f"<article><strong>{link(name)}</strong>{detail}</article>")
    if run["modified"]:
        body.append('<h2>Updated</h2><p class="sub">The repository was pushed to since the previous run.</p><ul>')
        body += [f"<li>{link(name)}</li>" for name in run["modified"]]
        body.append("</ul>")
    if run["removed"]:
        body.append('<h2>Removed</h2><p class="sub">Deleted, archived, or below the relevance threshold.</p><ul>')
        body += [f"<li>{e(name)}</li>" for name in run["removed"]]
        body.append("</ul>")
    body.append(f'<footer>Fiches are written by an LLM from public READMEs; most are not checked. '
                f'<a href="{SITE}/dashboard.html">Dashboard</a></footer>')
    return ('<!doctype html>\n<html lang="en"><head>\n<meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            f"<title>Minerva, run of {e(run['build_date'])}</title>\n<style>{CSS}</style></head><body>\n"
            + "\n".join(body) + "\n</body></html>\n")


def main() -> int:
    run = load_last_run(HISTORY_FILE)
    last_run = json.loads(STATE_FILE.read_text(encoding="utf-8")).get("last_run")
    if run["run"] != last_run:
        print(f"ERROR: history.jsonl ends at {run['run']} but state.json is at {last_run}. "
              "Run scripts/build_history.py first, or the newsletter would announce old news.")
        return 1

    fiches = load_fiches(run["new"] + run["modified"], FICHES_DIR)
    stamp = run["build_date"].replace("-", "")
    html_path = OUT_DIR / f"newsletter_{stamp}.html"
    txt_path = OUT_DIR / f"newsletter_{stamp}.txt"
    html_path.write_text(render_html(run, fiches, load_checked_repos()), encoding="utf-8")
    txt_path.write_text(render_text(run, fiches), encoding="utf-8")
    print(f"OK : {html_path.name}, {txt_path.name}: {summary(run)}")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8") if hasattr(sys.stdout, "reconfigure") else None
    raise SystemExit(main())
