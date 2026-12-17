"""Name matching between SGO prop ids and ESPN box-score names (props grading)."""
from __future__ import annotations

import props as P


def test_punctuated_initials_fold_together():
    assert P._norm_name("C.J. Stroud") == P._player_from_odd_id("CJ_STROUD_1_NFL") == "cj stroud"
    assert P._norm_name("J.J. McCarthy") == P._player_from_odd_id("JJ_MCCARTHY_1_NFL")
    assert P._norm_name("Michael Penix Jr.") == "michael penix"


def test_first_initial_fallback_key():
    assert P._initial_last("Cam Ward") == P._initial_last(P._player_from_odd_id("CAMERON_WARD_1_NFL"))
    assert P._initial_last("") == ""


if __name__ == "__main__":
    fails = 0
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            try:
                fn()
                print(f"  ok   {name}")
            except Exception as e:
                fails += 1
                print(f"  FAIL {name}: {type(e).__name__}: {e}")
    raise SystemExit(1 if fails else 0)
