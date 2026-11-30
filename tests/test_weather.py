from weather import build_params


def test_build_params_rounds_coords():
    p = build_params(12.97161, 79.15946)
    assert p["latitude"] == 12.97
    assert p["longitude"] == 79.16
