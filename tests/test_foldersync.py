import pytest
import desktop.foldersync as mod

CASES = [
    ("fsy_conflict_copy", (1,)),
    ("fsy_event_coalesce", (1,)),
    ("fsy_clock_skew", (1,)),
    ("fsy_rename_track", (1,)),
    ("fsy_symlink_guard", (1,)),
    ("fsy_resume_scan", (1,)),
    ("load_foldersync", (1,)),
    ("build_foldersync", (1,)),
    ("render_foldersync", (1,)),
    ("validate_foldersync", (1,)),
    ("metrics_foldersync", (1,)),
    ("audit_foldersync", (1,)),
    ("fallback_foldersync", (1,)),
    ("determinism_foldersync", (1,)),
    ("replay_foldersync", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
