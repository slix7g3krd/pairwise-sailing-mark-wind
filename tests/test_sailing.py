import pytest
import game.sailing as mod

CASES = [
    ("wind_field_stable_sample", (1,)),
    ("apparent_wind_align", (1,)),
    ("mark_sweep_judge", (1,)),
    ("buoy_collider_sync", (1,)),
    ("start_authority_clock", (1,)),
    ("lap_idempotent_settle", (1,)),
    ("load_sailing", (1,)),
    ("steer_boat", (1,)),
    ("round_mark", (1,)),
    ("present_sailing", (1,)),
    ("validate_sailing", (1,)),
    ("metrics_sailing", (1,)),
    ("audit_sailing", (1,)),
    ("fallback_sailing", (1,)),
    ("determinism_sailing", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
