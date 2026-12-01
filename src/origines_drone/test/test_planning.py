import pytest

from origines_drone.planning import plan_route, route_length


def test_scout_report_forces_a_detour():
    route = plan_route((-1.5, 0.0), (1.5, 0.0), [(0.5, 0.0, 0.3)])
    assert route
    assert route_length(route) > 3.0
    assert any(abs(y) > 0.3 for _, y in route)


def test_empty_arena_keeps_direct_route():
    route = plan_route((-1.5, 0.0), (1.5, 0.0), [])
    assert route
    assert route_length(route) == pytest.approx(3.0)
