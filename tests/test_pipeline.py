"""Tests de src/pipeline.py — bilingue natif : la paire EN+FR à travers
NEW / MODIFIED / BOOTSTRAP / SKIPPED_EMPTY, sans réseau ni LLM (tout mocké)."""

from pathlib import Path

import pipeline
import translator


REPO = {
    "full_name": "rtthread/rt-thread",
    "description": "RTOS for IoT devices",
    "language": "C",
    "pushed_at": "2026-06-01T00:00:00+00:00",
    "stargazers_count": 5000,
    "forks_count": 2000,
    "default_branch": "master",
}
SCORE = {
    "repo_full_name": "rtthread/rt-thread",
    "score_total": 90,
    "scores_par_domaine": {"Embarqué": 80, "IoT": 40, "Edge AI": 10},
    "domaine_principal": "Embarqué",
    "mots_cles_matches": ["rtos"],
    "best_similarity": 0.8,
}

FICHE_EN = "---\n## rtthread/rt-thread\n**Type:** RTOS\n---\n"
FICHE_FR = "---\n## rtthread/rt-thread\n**Type :** RTOS\n---\n"


def _patch_dirs(monkeypatch, tmp_path: Path) -> tuple[Path, Path]:
    en_dir = tmp_path / "fiches"
    fr_dir = tmp_path / "fiches_fr"
    monkeypatch.setattr(pipeline, "FICHES_DIR", en_dir)
    monkeypatch.setattr(pipeline, "FICHES_FR_DIR", fr_dir)
    return en_dir, fr_dir


def _patch_io(monkeypatch, pair=(FICHE_EN, FICHE_FR)):
    monkeypatch.setattr(pipeline.fetcher, "fetch_readme",
                        lambda owner, repo, branch="master": "# readme")
    monkeypatch.setattr(pipeline.translator, "generate_fiche_pair",
                        lambda repo, readme, score_info: pair)


# ─── _process_llm : la paire est écrite ──────────────────────────────────────

def test_process_llm_new_writes_both_languages(monkeypatch, tmp_path):
    en_dir, fr_dir = _patch_dirs(monkeypatch, tmp_path)
    _patch_io(monkeypatch)

    res = pipeline._process_llm(SCORE, REPO, "NEW", REPO["pushed_at"], None,
                                dry_run=False)

    assert res["status"] == "NEW"
    en_file = en_dir / "rtthread_rt-thread_fiche.md"
    fr_file = fr_dir / "rtthread_rt-thread_fiche.md"
    assert en_file.is_file() and fr_file.is_file()
    assert "**Type:** RTOS" in en_file.read_text(encoding="utf-8")
    assert "**Type :** RTOS" in fr_file.read_text(encoding="utf-8")


def test_process_llm_modified_badges_both_languages(monkeypatch, tmp_path):
    en_dir, fr_dir = _patch_dirs(monkeypatch, tmp_path)
    _patch_io(monkeypatch)

    res = pipeline._process_llm(SCORE, REPO, "MODIFIED", REPO["pushed_at"],
                                "2026-01-01T00:00:00+00:00", dry_run=False)

    assert res["status"] == "MODIFIED"
    for d, badge in ((en_dir, "[UPDATED]"), (fr_dir, "[MODIFIÉ]")):
        text = (d / "rtthread_rt-thread_fiche.md").read_text(encoding="utf-8")
        assert f"## rtthread/rt-thread {badge}" in text


def test_process_llm_empty_pair_marks_skipped_and_writes_nothing(monkeypatch, tmp_path):
    en_dir, fr_dir = _patch_dirs(monkeypatch, tmp_path)
    _patch_io(monkeypatch, pair=(None, None))

    res = pipeline._process_llm(SCORE, REPO, "NEW", REPO["pushed_at"], None,
                                dry_run=False)

    assert res["status"] == "SKIPPED_EMPTY"
    assert not en_dir.exists() or not list(en_dir.glob("*.md"))
    assert not fr_dir.exists() or not list(fr_dir.glob("*.md"))


def test_process_llm_dry_run_writes_nothing(monkeypatch, tmp_path):
    en_dir, fr_dir = _patch_dirs(monkeypatch, tmp_path)
    _patch_io(monkeypatch)

    res = pipeline._process_llm(SCORE, REPO, "NEW", REPO["pushed_at"], None,
                                dry_run=True)

    assert res["status"] == "NEW"
    assert not en_dir.exists() and not fr_dir.exists()


# ─── _classify_only : BOOTSTRAP exige les DEUX fiches ────────────────────────

def _write_pair(en_dir: Path, fr_dir: Path, en=True, fr=True):
    if en:
        en_dir.mkdir(parents=True, exist_ok=True)
        (en_dir / "rtthread_rt-thread_fiche.md").write_text(FICHE_EN, encoding="utf-8")
    if fr:
        fr_dir.mkdir(parents=True, exist_ok=True)
        (fr_dir / "rtthread_rt-thread_fiche.md").write_text(FICHE_FR, encoding="utf-8")


def test_classify_bootstrap_when_both_fiches_exist(monkeypatch, tmp_path):
    en_dir, fr_dir = _patch_dirs(monkeypatch, tmp_path)
    _write_pair(en_dir, fr_dir, en=True, fr=True)

    triage = pipeline._classify_only(SCORE, REPO, prev_pa=None)
    assert triage["status"] == "BOOTSTRAP"


def test_classify_needs_llm_when_fr_fiche_missing(monkeypatch, tmp_path):
    """EN présent mais FR absent → NEEDS_LLM (auto-guérison, pas de drift)."""
    en_dir, fr_dir = _patch_dirs(monkeypatch, tmp_path)
    _write_pair(en_dir, fr_dir, en=True, fr=False)

    triage = pipeline._classify_only(SCORE, REPO, prev_pa=None)
    assert triage["status"] == "NEEDS_LLM"


def test_classify_needs_llm_when_en_fiche_missing(monkeypatch, tmp_path):
    en_dir, fr_dir = _patch_dirs(monkeypatch, tmp_path)
    _write_pair(en_dir, fr_dir, en=False, fr=True)

    triage = pipeline._classify_only(SCORE, REPO, prev_pa=None)
    assert triage["status"] == "NEEDS_LLM"


def test_classify_unchanged_untouched_by_bilingual_logic(monkeypatch, tmp_path):
    """pushed_at identique → UNCHANGED, sans regarder le disque."""
    _patch_dirs(monkeypatch, tmp_path)  # répertoires vides

    triage = pipeline._classify_only(SCORE, REPO, prev_pa=REPO["pushed_at"])
    assert triage["status"] == "UNCHANGED"


# ─── Seeds GitHub : remplacement des miroirs stales ──────────────────────────

def test_github_seed_replaces_stale_mirror(monkeypatch):
    """Un seed GitHub plus récent remplace la copie Gitee stale du même slug
    (sinon le miroir mort masque le vrai repo et le hard-filter l'élimine)."""
    stale = {"full_name": "kendryte/nncase", "pushed_at": "2022-01-01T00:00:00+00:00",
             "description": "old mirror"}
    fresh = {"full_name": "kendryte/nncase", "pushed_at": "2026-07-01T00:00:00Z",
             "description": "live repo", "_minerva_source": "github"}
    repos = {"kendryte/nncase": dict(stale)}
    monkeypatch.setattr(pipeline.github_fetcher, "fetch_repo",
                        lambda owner, name: dict(fresh))
    pipeline._fetch_github_seeds(["kendryte/nncase"], repos)
    assert repos["kendryte/nncase"]["_minerva_source"] == "github"


def test_github_seed_does_not_replace_fresher_copy(monkeypatch):
    """Si la copie en place est plus récente ou égale, le seed ne l'écrase pas."""
    existing = {"full_name": "kendryte/nncase", "pushed_at": "2026-08-01T00:00:00+00:00",
                "description": "fresher"}
    older = {"full_name": "kendryte/nncase", "pushed_at": "2026-07-01T00:00:00Z",
             "description": "older", "_minerva_source": "github"}
    repos = {"kendryte/nncase": dict(existing)}
    monkeypatch.setattr(pipeline.github_fetcher, "fetch_repo",
                        lambda owner, name: dict(older))
    pipeline._fetch_github_seeds(["kendryte/nncase"], repos)
    assert repos["kendryte/nncase"]["description"] == "fresher"


# ─── Tripwire anti-effondrement de collecte (post-mortem 2026-08-03) ───

def test_deletion_collapse_triggers_above_half():
    assert pipeline._deletion_collapse(105, 105) is True
    assert pipeline._deletion_collapse(105, 60) is True
    assert pipeline._deletion_collapse(100, 51) is True


def test_deletion_collapse_tolerates_normal_churn():
    assert pipeline._deletion_collapse(105, 6) is False
    assert pipeline._deletion_collapse(100, 50) is False   # exactement 50% = toléré
    assert pipeline._deletion_collapse(5, 5) is False      # corpus trop petit pour juger


def test_compute_deletions_protects_seeds_and_failed_owners():
    """Post-mortem run nº2 : un seed dont le fetch individuel échoue (401) ne doit
    jamais être supprimé ; idem pour les repos d'un owner en échec d'énumération."""
    prev = {"openLuat/LuatOS": "t1", "vendor/gone": "t2", "failed/kept": "t3", "ok/alive": "t4"}
    repos = {"ok/alive": {}}
    deleted, protected = pipeline._compute_deletions(
        prev, repos,
        failed_owners={"failed"},
        seed_names={"openluat/luatos"},
    )
    assert deleted == ["vendor/gone"]
    assert protected == 2


# ─── LLM health: no silent degradation (post-mortem 2026-12-22) ──────────────

FALLBACK_EN = ("---\n## rtthread/rt-thread\n**Type:** RTOS\n"
               "**Western equivalent:** Not identified\n---\n")
FALLBACK_FR = ("---\n## rtthread/rt-thread\n**Type :** RTOS\n"
               "**Équivalent occidental :** Not identified\n---\n")


def test_process_llm_failure_never_overwrites_a_good_fiche(monkeypatch, tmp_path):
    en_dir, fr_dir = _patch_dirs(monkeypatch, tmp_path)
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test")
    en_dir.mkdir(); fr_dir.mkdir()
    (en_dir / "rtthread_rt-thread_fiche.md").write_text(FICHE_EN, encoding="utf-8")
    (fr_dir / "rtthread_rt-thread_fiche.md").write_text(FICHE_FR, encoding="utf-8")
    _patch_io(monkeypatch, pair=(FALLBACK_EN, FALLBACK_FR))

    res = pipeline._process_llm(SCORE, REPO, "MODIFIED", REPO["pushed_at"],
                                "2026-01-01T00:00:00+00:00", dry_run=False)

    assert res["status"] == "LLM_FAILED"
    assert (en_dir / "rtthread_rt-thread_fiche.md").read_text(encoding="utf-8") == FICHE_EN
    assert (fr_dir / "rtthread_rt-thread_fiche.md").read_text(encoding="utf-8") == FICHE_FR


def test_process_llm_offline_still_writes_the_fallback(monkeypatch, tmp_path):
    """No key configured = deliberate offline run: the fallback fiche is written."""
    en_dir, _ = _patch_dirs(monkeypatch, tmp_path)
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    _patch_io(monkeypatch, pair=(FALLBACK_EN, FALLBACK_FR))

    res = pipeline._process_llm(SCORE, REPO, "NEW", REPO["pushed_at"], None,
                                dry_run=False)

    assert res["status"] == "NEW"
    assert (en_dir / "rtthread_rt-thread_fiche.md").is_file()


def test_unchanged_repo_with_fallback_fiche_is_reenriched(monkeypatch, tmp_path):
    en_dir, fr_dir = _patch_dirs(monkeypatch, tmp_path)
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test")
    en_dir.mkdir(); fr_dir.mkdir()
    (en_dir / "rtthread_rt-thread_fiche.md").write_text(FALLBACK_EN, encoding="utf-8")
    (fr_dir / "rtthread_rt-thread_fiche.md").write_text(FALLBACK_FR, encoding="utf-8")

    triage = pipeline._classify_only(SCORE, REPO, REPO["pushed_at"])
    assert triage["status"] == "NEEDS_LLM" and triage["sub_status"] == "REENRICH"

    _patch_io(monkeypatch)
    res = pipeline._process_llm(SCORE, REPO, "REENRICH", triage["current_pa"],
                                triage["prev_pa"], dry_run=False)
    assert res["status"] == "REENRICH"
    text = (en_dir / "rtthread_rt-thread_fiche.md").read_text(encoding="utf-8")
    assert "Not identified" not in text and "[MODIFIÉ]" not in text


def test_unchanged_repo_with_good_fiche_stays_unchanged(monkeypatch, tmp_path):
    en_dir, fr_dir = _patch_dirs(monkeypatch, tmp_path)
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test")
    en_dir.mkdir(); fr_dir.mkdir()
    (en_dir / "rtthread_rt-thread_fiche.md").write_text(FICHE_EN, encoding="utf-8")
    (fr_dir / "rtthread_rt-thread_fiche.md").write_text(FICHE_FR, encoding="utf-8")

    assert pipeline._classify_only(SCORE, REPO, REPO["pushed_at"])["status"] == "UNCHANGED"


def test_llm_collapse_threshold():
    assert pipeline._llm_collapse(ok=0, failed=3)
    assert pipeline._llm_collapse(ok=5, failed=20)
    assert not pipeline._llm_collapse(ok=0, failed=2)      # too few to conclude
    assert not pipeline._llm_collapse(ok=30, failed=4)     # flaky, not broken


# ─── Content-quality pass (2026-12-22) ───────────────────────────────────────

def test_process_llm_skips_repo_with_nothing_to_analyse(monkeypatch, tmp_path):
    """No README and no real description → no LLM call, no fiche."""
    en_dir, _ = _patch_dirs(monkeypatch, tmp_path)
    monkeypatch.setattr(pipeline.fetcher, "fetch_readme",
                        lambda owner, repo, branch="master": None)
    called = []
    monkeypatch.setattr(pipeline.translator, "generate_fiche_pair",
                        lambda *a, **k: called.append(1) or (FICHE_EN, FICHE_FR))
    bare = dict(REPO, description="mcu")

    res = pipeline._process_llm(SCORE, bare, "NEW", REPO["pushed_at"], None,
                                dry_run=False)

    assert res["status"] == "SKIPPED_EMPTY"
    assert not called and not en_dir.exists()


def test_force_regen_reprocesses_unchanged_repo(monkeypatch, tmp_path):
    _patch_dirs(monkeypatch, tmp_path)
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test")
    monkeypatch.setattr(pipeline, "FORCE_REGEN", True)
    triage = pipeline._classify_only(SCORE, REPO, REPO["pushed_at"])
    assert triage["status"] == "NEEDS_LLM" and triage["sub_status"] == "REENRICH"


def test_prune_stale_fiches_removes_dropped_repos(monkeypatch, tmp_path):
    en_dir, fr_dir = _patch_dirs(monkeypatch, tmp_path)
    en_dir.mkdir(); fr_dir.mkdir()
    for d in (en_dir, fr_dir):
        (d / "rtthread_rt-thread_fiche.md").write_text("x", encoding="utf-8")
        (d / "acme_gone_fiche.md").write_text("x", encoding="utf-8")
    assert pipeline._prune_stale_fiches({"rtthread/rt-thread"}) == 2
    assert (en_dir / "rtthread_rt-thread_fiche.md").is_file()
    assert not (en_dir / "acme_gone_fiche.md").exists() and not (fr_dir / "acme_gone_fiche.md").exists()


def test_frozen_fiche_survives_repo_update_and_force_regen(monkeypatch, tmp_path):
    en_dir, fr_dir = _patch_dirs(monkeypatch, tmp_path)
    en_dir.mkdir(exist_ok=True); fr_dir.mkdir(exist_ok=True)
    for d in (en_dir, fr_dir):
        pipeline._fiche_path(SCORE["repo_full_name"], d).write_text("x", encoding="utf-8")
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test")
    monkeypatch.setattr(pipeline, "FORCE_REGEN", True)
    monkeypatch.setattr(pipeline, "FROZEN", {SCORE["repo_full_name"].lower()})
    old = "2020-01-01T00:00:00+00:00"
    triage = pipeline._classify_only(SCORE, REPO, prev_pa=old)
    assert triage == {"full_name": SCORE["repo_full_name"], "status": "UNCHANGED", "pushed_at": old}
    # an explicit MINERVA_REGEN_ONLY still wins
    monkeypatch.setattr(pipeline, "REGEN_ONLY", {SCORE["repo_full_name"].lower()})
    assert pipeline._classify_only(SCORE, REPO, prev_pa=old)["status"] == "NEEDS_LLM"


# ─── Injoignable n'est pas absent (0.27.0) ───────────────────────────────────

def test_unreachable_readme_is_retried_not_marked_empty(monkeypatch, tmp_path):
    en_dir, _ = _patch_dirs(monkeypatch, tmp_path)

    def down(owner, repo, branch="master"):
        raise pipeline.fetcher.ReadmeUnavailableError(f"{owner}/{repo}", None)
    monkeypatch.setattr(pipeline.fetcher, "fetch_readme", down)
    monkeypatch.setattr(pipeline.translator, "generate_fiche_pair",
                        lambda *a, **k: (_ for _ in ()).throw(AssertionError("LLM called")))
    old = "2026-01-01T00:00:00+00:00"
    stats = pipeline._generate_fiches([SCORE], {REPO["full_name"]: dict(REPO, description="mcu")},
                                      {REPO["full_name"]: old}, dry_run=False)
    assert stats["readme_failed_count"] == 1
    assert stats["new_skipped_empty"] == {}
    assert stats["new_state_repos"] == {REPO["full_name"]: old}  # retried next run
    assert not en_dir.exists()


def test_unchanged_repo_with_missing_fr_fiche_is_regenerated(monkeypatch, tmp_path):
    en_dir, fr_dir = _patch_dirs(monkeypatch, tmp_path)
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test")
    _write_pair(en_dir, fr_dir, en=True, fr=False)
    triage = pipeline._classify_only(SCORE, REPO, REPO["pushed_at"])
    assert triage["status"] == "NEEDS_LLM" and triage["sub_status"] == "REENRICH"
    # a frozen fiche is not rewritten for that
    monkeypatch.setattr(pipeline, "FROZEN", {REPO["full_name"].lower()})
    assert pipeline._classify_only(SCORE, REPO, REPO["pushed_at"])["status"] == "UNCHANGED"


def test_carry_forward_keeps_what_deletion_detection_protects():
    prev = {"openLuat/LuatOS": "t1", "vendor/gone": "t2", "failed/kept": "t3",
            "ok/alive": "t4", "seed/dropped": "t5", "failed/excluded": "t6"}
    repos = {"ok/alive": {}, "seed/dropped": {}}
    new_state = {"ok/alive": "t9"}
    carried = pipeline._carry_forward(
        prev, new_state, repos, failed_owners={"failed"},
        seed_names={"openluat/luatos", "seed/dropped"}, excluded={"failed/excluded"})
    assert sorted(carried) == ["failed/kept", "openLuat/LuatOS"]
    assert new_state == {"ok/alive": "t9", "openLuat/LuatOS": "t1", "failed/kept": "t3"}


def test_unreachable_seed_keeps_its_fiches_end_to_end(monkeypatch, tmp_path):
    """The seed was protected from the deletion list but still lost its fiches."""
    en_dir, fr_dir = _patch_dirs(monkeypatch, tmp_path)
    _write_pair(en_dir, fr_dir)
    seed = REPO["full_name"]
    monkeypatch.setattr(pipeline, "_load_state", lambda: {"last_run": "t0", "repos": {seed: "t1"}})
    saved = {}
    monkeypatch.setattr(pipeline, "_save_state", lambda repos, skipped=None: saved.update(repos))
    monkeypatch.setattr(pipeline, "_write_diff_report", lambda **k: tmp_path)
    monkeypatch.setattr(pipeline, "load_config", lambda: {
        "sources": {"seeds_gitee": [seed]}, "domains": {}, "anti_domains": []})
    monkeypatch.setattr(pipeline.fetcher, "fetch_repo", lambda o, r: None)
    monkeypatch.setattr(pipeline.analyzer, "filter_repos", lambda *a, **k: [])
    pipeline.run_pipeline()
    assert saved == {seed: "t1"}
    assert pipeline._both_fiches_exist(seed)
