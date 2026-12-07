"""Tests of the 7 TODOs (and the two bonus functions). In the starter every TODO test fails with
NotImplementedError until the matching TODO is written; bonus tests are skipped until you write them.

Run one TODO:  python -m pytest -q tests/test_todos.py -k todo3
"""
import heapq
import math

import numpy as np
import pytest

from avsim.scenarios.parking_aa import ParkingAA
from avsim.world import Scenario
from av_lab.experiments import episode
from av_lab.solution import (MAX_STEER, WHEELBASE, astar, bicycle_step, min_duration, mpc_step, pid_step, plan_parking,
                             pure_pursuit, quintic_lane_change, safety_filter, stanley, turning_radius)

L = WHEELBASE


def bonus(fn, *args, **kw):
    try:
        return fn(*args, **kw)
    except NotImplementedError:
        pytest.skip("bonus chưa làm")


@pytest.fixture(scope="module")
def road():
    return Scenario.make("drive_course", 0, traffic=False).road


# ----------------------------------------------------------------------------- TODO 1 · kinematics

def test_todo1_bicycle_straight_and_speed_floor():
    s = bicycle_step(np.array([1.0, 2.0, 0.0, 10.0]), 0.0, 1.0, dt=0.05)
    assert isinstance(s, np.ndarray) and s.shape == (4,)
    assert s == pytest.approx([1.5, 2.0, 0.0, 10.05])
    s = bicycle_step(np.array([0.0, 0.0, math.pi / 2, 0.1]), 0.0, -5.0, dt=0.05)
    assert s[3] == 0.0                                   # speed never goes negative
    assert s[:2] == pytest.approx([0.0, 0.005], abs=1e-12)


def test_todo1_bicycle_turn_rate():
    steer, v, dt = 0.2, 8.0, 0.05
    beta = math.atan(0.5 * math.tan(steer))
    s = bicycle_step(np.array([0.0, 0.0, 0.3, v]), steer, 0.0, dt=dt)
    assert s[2] == pytest.approx(0.3 + v / (L / 2) * math.sin(beta) * dt, rel=1e-9)
    assert s[0] == pytest.approx(v * math.cos(0.3 + beta) * dt, rel=1e-9)
    assert s[1] == pytest.approx(v * math.sin(0.3 + beta) * dt, rel=1e-9)
    r = bicycle_step(np.array([0.0, 0.0, 0.3, v]), -steer, 0.0, dt=dt)
    assert r[2] - 0.3 == pytest.approx(-(s[2] - 0.3))   # mirror symmetry


def test_todo1_turning_radius():
    assert turning_radius(0.0) == math.inf
    assert turning_radius(0.1) == pytest.approx(L / math.tan(0.1))
    assert turning_radius(-0.1) == pytest.approx(-L / math.tan(0.1))
    assert abs(turning_radius(MAX_STEER)) == pytest.approx(L / math.tan(MAX_STEER))


# ----------------------------------------------------------------------------- TODO 2 · grid planning

def _cost(path):
    return sum(math.hypot(a[0] - b[0], a[1] - b[1]) for a, b in zip(path, path[1:]))


def _dijkstra(blocked, start, goal):
    """Independent optimal cost (8-connected, no corner cutting) to check A* against."""
    H, W = blocked.shape
    dist, pq = {start: 0.0}, [(0.0, start)]
    while pq:
        d, (r, c) = heapq.heappop(pq)
        if (r, c) == goal:
            return d
        if d > dist[(r, c)]:
            continue
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                nr, nc = r + dr, c + dc
                if (dr or dc) and 0 <= nr < H and 0 <= nc < W and not blocked[nr, nc]:
                    if dr and dc and (blocked[r, nc] or blocked[nr, c]):
                        continue
                    nd = d + math.hypot(dr, dc)
                    if nd < dist.get((nr, nc), math.inf):
                        dist[(nr, nc)] = nd
                        heapq.heappush(pq, (nd, (nr, nc)))
    return None


def _valid_path(blocked, path, start, goal):
    assert tuple(path[0]) == start and tuple(path[-1]) == goal
    for a, b in zip(path, path[1:]):
        dr, dc = b[0] - a[0], b[1] - a[1]
        assert max(abs(dr), abs(dc)) == 1, "moves must be to one of the 8 neighbours"
        assert not blocked[b[0], b[1]]
        if dr and dc:
            assert not blocked[a[0], b[1]] and not blocked[b[0], a[1]], "no corner cutting"


def test_todo2_astar_empty_and_none():
    g = np.zeros((5, 5), bool)
    p = astar(g, (0, 0), (4, 4))
    _valid_path(g, p, (0, 0), (4, 4))
    assert _cost(p) == pytest.approx(4 * math.sqrt(2))
    g2 = g.copy()
    g2[0, 1] = g2[1, 0] = True
    assert astar(g2, (0, 0), (1, 1)) is None          # only a corner-cutting diagonal would connect them
    g3 = g.copy()
    g3[:, 2] = True
    assert astar(g3, (0, 0), (4, 4)) is None          # wall
    assert astar(g3, (0, 2), (4, 4)) is None          # blocked start


@pytest.mark.parametrize("seed", [1, 2, 3])
def test_todo2_astar_optimal_on_random_grid(seed):
    rng = np.random.default_rng(seed)
    g = rng.random((30, 40)) < 0.28
    g[0, 0] = g[29, 39] = False
    best = _dijkstra(g, (0, 0), (29, 39))
    p = astar(g, (0, 0), (29, 39))
    if best is None:
        assert p is None
    else:
        _valid_path(g, p, (0, 0), (29, 39))
        assert _cost(p) == pytest.approx(best, rel=1e-9)


@pytest.mark.parametrize("seed", [0, 1, 2])
def test_todo2_plan_parking_drivable(seed):
    env = ParkingAA(seed)
    path = plan_parking(env)
    assert path is not None
    path = np.asarray(path, float)
    assert path.ndim == 2 and path.shape[1] == 2
    chk = env.check_path(path)
    assert chk["valid"], chk
    run = env.follow(path)
    assert run["reached"] and not run["collision"], {k: v for k, v in run.items() if k != "traj"}


# ----------------------------------------------------------------------------- TODO 3 · lane change

def test_todo3_quintic_boundaries(road):
    T, dt = 4.0, 0.1
    out = quintic_lane_change(road, 50.0, 0.0, 0.2, 3.5, 20.0, T, dt=dt)
    c = np.asarray(out["coeffs"], float)
    assert c.shape == (6,)
    t = np.asarray(out["t"])
    assert t[0] == 0.0 and t[-1] == pytest.approx(T)
    d = np.asarray(out["d"])
    assert d[0] == pytest.approx(0.0) and d[-1] == pytest.approx(3.5, abs=1e-9)
    der = np.polyder(np.poly1d(c[::-1]))
    assert der(0.0) == pytest.approx(0.2) and der(T) == pytest.approx(0.0, abs=1e-9)
    assert np.polyder(der)(0.0) == pytest.approx(0.0, abs=1e-9) and np.polyder(der)(T) == pytest.approx(0.0, abs=1e-9)
    assert np.asarray(out["s"]) == pytest.approx(50.0 + 20.0 * t)
    x, y, _ = road.to_xy(np.asarray(out["s"]), d)
    assert np.asarray(out["xy"]) == pytest.approx(np.stack([x, y], 1))


def test_todo3_jerk_cost_rest_to_rest(road):
    # a rest-to-rest quintic over D in T has integral of jerk^2 = 720 D^2 / T^5
    D, T = 3.5, 5.0
    out = quintic_lane_change(road, 0.0, 0.0, 0.0, D, 15.0, T, dt=0.01)
    assert out["jerk_cost"] == pytest.approx(720 * D ** 2 / T ** 5, rel=0.02)
    slow = quintic_lane_change(road, 0.0, 0.0, 0.0, D, 15.0, 2 * T, dt=0.01)
    assert slow["jerk_cost"] < out["jerk_cost"] / 20


@pytest.mark.parametrize("D,a,j", [(3.5, 2.0, 4.0), (3.5, 1.5, 2.0), (0.5, 2.0, 4.0), (-3.5, 2.0, 4.0)])
def test_todo3_min_duration_hits_a_limit(D, a, j):
    T = min_duration(D, a, j)
    acc, jerk = 10 / math.sqrt(3) * abs(D) / T ** 2, 60 * abs(D) / T ** 3
    assert max(acc / a, jerk / j) == pytest.approx(1.0)


# ----------------------------------------------------------------------------- TODO 4 · PID

def test_todo4_pid():
    u, st = pid_step((0.0, None), 2.0, 0.1, kp=1.0, ki=0.5, kd=3.0)
    assert u == pytest.approx(2.0 + 0.5 * 0.2) and st == pytest.approx((0.2, 2.0))   # no derivative kick
    u, st = pid_step(st, 1.0, 0.1, kp=1.0, ki=0.5, kd=3.0)
    assert u == pytest.approx(1.0 + 0.5 * 0.3 + 3.0 * (1.0 - 2.0) / 0.1) and st == pytest.approx((0.3, 1.0))
    u, st = pid_step((0.0, None), 10.0, 1.0, kp=1.0, ki=1.0, limit=2.0, i_limit=0.5)
    assert u == 2.0 and st[0] == 0.5                 # output clipped, integral clamped (anti wind-up)
    u, _ = pid_step((0.0, None), -10.0, 1.0, kp=1.0, limit=2.0)
    assert u == -2.0


# ----------------------------------------------------------------------------- TODO 5 · steering laws

def test_todo5_pure_pursuit():
    assert pure_pursuit(np.array([0.0, 0.0, 0.0]), np.array([10.0, 0.0])) == pytest.approx(0.0)
    assert pure_pursuit(np.array([0.0, 0.0, 0.0]), np.array([0.0, 0.0])) == 0.0
    d = pure_pursuit(np.array([0.0, 0.0, 0.0]), np.array([8.0, 2.0]))
    assert d == pytest.approx(math.atan2(2 * L * 2.0, 68.0))
    yaw = 0.7    # same geometry, rotated and shifted: same steering
    R = np.array([[math.cos(yaw), -math.sin(yaw)], [math.sin(yaw), math.cos(yaw)]])
    tgt = np.array([3.0, -1.0]) + R @ np.array([8.0, 2.0])
    assert pure_pursuit(np.array([3.0, -1.0, yaw]), tgt) == pytest.approx(d)
    assert pure_pursuit(np.array([0.0, 0.0, 0.0]), np.array([8.0, -2.0])) == pytest.approx(-d)


def test_todo5_stanley():
    xs = np.arange(-10.0, 60.0, 0.1)
    path, yaw = np.c_[xs, np.zeros_like(xs)], np.zeros_like(xs)
    assert stanley(np.array([0.0, 0.0, 0.0]), 10.0, path, yaw) == pytest.approx(0.0, abs=1e-9)
    # 0.5 m RIGHT of the path, aligned: steer left by atan(k e / (v + k_soft))
    d = stanley(np.array([0.0, -0.5, 0.0]), 10.0, path, yaw, k=1.2, k_soft=1.0)
    assert d == pytest.approx(math.atan2(1.2 * 0.5, 11.0), abs=1e-6)
    assert stanley(np.array([0.0, 0.5, 0.0]), 10.0, path, yaw) == pytest.approx(-d, abs=1e-6)
    # on the path but heading 0.1 rad left: the front axle is L/2 sin(0.1) left of the path too
    h = stanley(np.array([0.0, 0.0, 0.1]), 10.0, path, yaw, k=1.2, k_soft=1.0)
    e = 0.5 * L * math.sin(0.1)
    assert h == pytest.approx(-0.1 - math.atan2(1.2 * e, 11.0), abs=2e-3)


# ----------------------------------------------------------------------------- TODO 6 · lane keeper

@pytest.mark.parametrize("law", ["pure_pursuit", "stanley"])
def test_todo6_lane_keeper_closed_loop(law):
    row = episode(law, 0, 0.0, traffic=False, v_set=23.0)
    assert row["completed"], row["reason"]
    assert row["cte_rms"] < 0.15
    assert row["lat_acc_max"] < 3.0


# ----------------------------------------------------------------------------- TODO 7 · controller

@pytest.mark.parametrize("seed", [11, 12])
def test_todo7_controller_with_traffic(seed):
    row = episode("controller", seed, 0.0, traffic=True)
    assert row["completed"] and not row["collision"], row["reason"]
    assert row["min_gap"] >= 1.0
    assert row["cte_rms"] < 0.6


# ----------------------------------------------------------------------------- bonus

def test_bonus_mpc_step():
    steer, info = bonus(mpc_step, 0.0, 0.0, 20.0, np.zeros(15))
    assert steer == pytest.approx(0.0, abs=1e-6)
    steer, info = bonus(mpc_step, 0.5, 0.0, 20.0, np.zeros(15))
    assert steer < 0                                    # left of the reference: steer right
    u = np.asarray(info["u"])
    assert u.shape == (15,) and np.all(np.abs(u) <= MAX_STEER + 1e-9)
    assert np.all(np.abs(np.diff(np.r_[0.0, u])) <= 1.2 * 0.1 + 1e-9)    # rate limit from steer_prev = 0
    assert len(info["e_y"]) == len(info["e_psi"]) == 16 and info["e_y"][0] == 0.5
    assert abs(info["e_y"][-1]) < 0.5
    k = 0.01                                            # constant curve: steer close to the feed-forward atan(L k)
    steer, _ = bonus(mpc_step, 0.0, 0.0, 15.0, np.full(15, k), steer_prev=math.atan(L * k))
    assert steer == pytest.approx(math.atan(L * k), abs=0.01)


def test_bonus_safety_filter():
    s, a, info = bonus(safety_filter, 0.02, 0.5, 20.0)
    assert (s, a) == pytest.approx((0.02, 0.5)) and not info["lat_clamped"] and not info["brake"]
    s, a, info = bonus(safety_filter, 0.3, 0.0, 25.0)
    assert info["lat_clamped"] and 25.0 ** 2 * math.tan(abs(s)) / L == pytest.approx(3.0)
    s, a, info = bonus(safety_filter, 0.0, 1.0, 25.0, gap=20.0, v_lead=10.0)
    assert info["brake"] and a < 0 and info["ttc"] == pytest.approx(20.0 / 15.0)
    s, a, info = bonus(safety_filter, 0.0, -8.0, 25.0, gap=20.0, v_lead=10.0)
    assert a == -8.0                                    # never weaker than the planner's own braking
    s, a, info = bonus(safety_filter, 0.0, 1.0, 25.0, gap=200.0, v_lead=10.0)
    assert not info["brake"] and a == 1.0
