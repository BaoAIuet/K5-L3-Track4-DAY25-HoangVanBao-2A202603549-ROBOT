"""Tests of the 7 TODOs (and the bonus). In the starter every TODO test fails with NotImplementedError until the
matching TODO is written; the bonus test is skipped until you write it.

Run one TODO:  python -m pytest -q tests/test_todos.py -k todo3
"""
import math

import numpy as np
import pytest

from robot_lab.solution import (astar, fk_2link, ik_2link, inflate_grid, navigate, navigate_replan, path_curvature,
                                pure_pursuit, rrt_star, scan_to_grid, shortcut)
from robot_lab.world import (DT, GridSpec, corridor_world, path_length, random_world, replay_error, resample)


def bonus(fn, *args, **kw):
    try:
        return fn(*args, **kw)
    except NotImplementedError:
        pytest.skip("bonus chưa làm")


def free(a, b):
    return True


def wall_free(a, b):
    """Free unless the segment crosses the wall x = 1, y in [-10, 0.5] (gap above y = 0.5)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    if (a[0] - 1.0) * (b[0] - 1.0) > 0:
        return True
    if abs(b[0] - a[0]) < 1e-12:
        return a[1] > 0.5 and b[1] > 0.5 if abs(a[0] - 1.0) < 1e-12 else True
    t = (1.0 - a[0]) / (b[0] - a[0])
    return a[1] + t * (b[1] - a[1]) > 0.5


def octile(a, b):
    dx, dy = abs(a[0] - b[0]), abs(a[1] - b[1])
    return max(dx, dy) + (math.sqrt(2) - 1) * min(dx, dy)


def cells_cost(path):
    return sum(math.hypot(p[0] - q[0], p[1] - q[1]) for p, q in zip(path, path[1:]))


# ----------------------------------------------------------------------------- TODO 1 · arm kinematics

def test_todo1_fk_known_poses():
    assert fk_2link((0.0, 0.0)) == pytest.approx([0.7, 0.0])
    assert fk_2link((math.pi / 2, 0.0)) == pytest.approx([0.0, 0.7], abs=1e-12)
    assert fk_2link((0.0, math.pi / 2)) == pytest.approx([0.4, 0.3], abs=1e-12)
    assert fk_2link((0.3, -0.7), l1=1.0, l2=0.5) == pytest.approx(
        [math.cos(0.3) + 0.5 * math.cos(-0.4), math.sin(0.3) + 0.5 * math.sin(-0.4)])


def test_todo1_ik_round_trip_both_elbows():
    rng = np.random.default_rng(1)
    for _ in range(100):
        r, th = rng.uniform(0.11, 0.69), rng.uniform(-math.pi, math.pi)
        x, y = r * math.cos(th), r * math.sin(th)
        for up in (True, False):
            q = ik_2link(x, y, elbow_up=up)
            assert q is not None
            assert fk_2link(q) == pytest.approx([x, y], abs=1e-9)
            assert (q[1] <= 1e-12) if up else (q[1] >= -1e-12)
            assert -math.pi - 1e-12 <= q[0] < math.pi + 1e-12 and -math.pi - 1e-12 <= q[1] < math.pi + 1e-12


def test_todo1_ik_out_of_reach():
    assert ik_2link(0.8, 0.0) is None            # farther than l1 + l2
    assert ik_2link(0.05, 0.0) is None           # closer than |l1 - l2|
    assert ik_2link(0.7, 0.0) is not None        # exactly at full reach


# ----------------------------------------------------------------------------- TODO 2 · occupancy grid

def test_todo2_inflate_disc_and_copy():
    occ = np.zeros((11, 11), bool)
    occ[5, 5] = True
    out = inflate_grid(occ, 0.05, 0.1)           # radius = 2 cells -> 13 cells (di^2 + dj^2 <= 4)
    assert out.sum() == 13 and out[5, 7] and out[3, 5] and out[6, 6] and not out[7, 7]
    assert occ.sum() == 1                        # input untouched
    same = inflate_grid(occ, 0.05, 0.0)
    assert np.array_equal(same, occ) and same is not occ


def test_todo2_scan_to_grid_marks_hits_only():
    spec = GridSpec(0.0, 0.0, 0.1, 20, 20)
    pose = (1.0, 1.0, math.pi / 2)               # facing +y
    ranges = [0.5, 6.0, 5.0]                     # hit, no return (max range), hit outside the grid
    angles = [0.0, 1.0, 0.0]
    prev = np.zeros(spec.shape, bool)
    prev[0, 0] = True
    hits, occ = scan_to_grid(ranges, angles, pose, spec, max_range=6.0, inflate=0.1, occ=prev)
    assert hits[10, 15] and hits[0, 0] and hits.sum() == 2      # end point (1.0, 1.5) + previous hit
    assert prev.sum() == 1                                      # prev grid not modified
    assert occ.sum() > hits.sum() and occ[10, 16] and occ[11, 15]
    hits2, _ = scan_to_grid(ranges, angles, pose, spec)
    assert hits2.sum() == 1


# ----------------------------------------------------------------------------- TODO 3 · A*

def test_todo3_astar_optimal_on_empty_grid():
    occ = np.zeros((30, 20), bool)
    path, n_exp = astar(occ, (2, 3), (25, 15))
    assert path[0] == (2, 3) and path[-1] == (25, 15)
    assert cells_cost(path) == pytest.approx(octile((2, 3), (25, 15)))
    assert all(max(abs(p[0] - q[0]), abs(p[1] - q[1])) == 1 for p, q in zip(path, path[1:]))
    assert 0 < n_exp <= occ.size


def test_todo3_astar_wall_and_no_corner_cutting():
    occ = np.zeros((10, 10), bool)
    occ[5, :8] = True                           # wall with a gap at the top (j = 8, 9)
    path, _ = astar(occ, (2, 2), (8, 2))
    assert path is not None and not any(occ[c] for c in path)
    assert cells_cost(path) > octile((2, 2), (8, 2))
    blk = np.zeros((3, 3), bool)
    blk[1, 0] = blk[0, 1] = True                 # diagonal (0,0) -> (1,1) squeezes between two blocked cells
    p2, _ = astar(blk, (0, 0), (1, 1))
    assert p2 is None


def test_todo3_astar_none_cases():
    occ = np.zeros((6, 6), bool)
    occ[3, :] = True
    assert astar(occ, (0, 0), (5, 5))[0] is None          # fully separated
    assert astar(occ, (3, 2), (5, 5))[0] is None          # start blocked
    assert astar(occ, (0, 0), (9, 9))[0] is None          # goal outside


# ----------------------------------------------------------------------------- TODO 4 · RRT*

def test_todo4_rrtstar_free_space_and_info():
    path, info = rrt_star(free, (0.5, 0.5), (8.0, 6.0), (0, 0, 10, 10), np.random.default_rng(0), n_iter=800)
    assert path is not None and path.shape[1] == 2
    assert path[0] == pytest.approx([0.5, 0.5]) and path[-1] == pytest.approx([8.0, 6.0])
    straight = math.hypot(7.5, 5.5)
    assert info["cost"] == pytest.approx(path_length(path))
    assert straight - 1e-9 <= info["cost"] < 1.15 * straight
    assert info["first_iter"] is not None and 0 <= info["first_iter"] < 800
    assert info["n_nodes"] > 100                            # keeps growing after the goal is reached


def test_todo4_rrtstar_respects_obstacle_and_rng():
    args = (wall_free, (0.2, -1.0), (1.8, -1.0), (0, -2, 2, 2))
    p1, i1 = rrt_star(*args, np.random.default_rng(3), n_iter=1500, step=0.3, radius=0.6)
    p2, i2 = rrt_star(*args, np.random.default_rng(3), n_iter=1500, step=0.3, radius=0.6)
    assert p1 is not None and np.array_equal(p1, p2) and i1 == i2      # only the given rng is used
    assert all(wall_free(a, b) for a, b in zip(p1, p1[1:]))
    assert max(p1[:, 1]) > 0.5                                         # had to go through the gap
    none, info = rrt_star(lambda a, b: False, (0, 0), (1, 1), (0, 0, 2, 2), np.random.default_rng(0), n_iter=50)
    assert none is None and info["cost"] == math.inf and info["first_iter"] is None


# ----------------------------------------------------------------------------- TODO 5 · smoothing

def test_todo5_shortcut_keeps_ends_and_shortens():
    rng = np.random.default_rng(0)
    zig = np.array([[0, 0], [1, 1], [2, 0], [3, 1], [4, 0], [5, 1], [6, 0]], float)
    out = shortcut(zig, free, rng)
    assert out[0] == pytest.approx(zig[0]) and out[-1] == pytest.approx(zig[-1])
    assert len(out) == 2
    out2 = shortcut(zig, wall_free, np.random.default_rng(1))   # cannot cut through x = 1 below y = 0.5
    assert path_length(out2) <= path_length(zig) + 1e-12
    assert all(wall_free(a, b) for a, b in zip(out2, out2[1:]))


def test_todo5_curvature_sign_and_value():
    th = np.linspace(0, math.pi, 4000)                      # dense, so resampling stays on the arc
    ccw = np.c_[2 * np.cos(th), 2 * np.sin(th)]             # left turn, radius 2
    k = path_curvature(ccw)
    assert np.median(k) == pytest.approx(0.5, rel=0.02) and np.all(k[2:-2] > 0)
    assert np.median(path_curvature(ccw[::-1])) == pytest.approx(-0.5, rel=0.02)
    assert np.allclose(path_curvature(np.array([[0, 0], [3, 0]])), 0.0)
    assert len(path_curvature(np.array([[0, 0], [0.01, 0]]))) == 0


# ----------------------------------------------------------------------------- TODO 6 · pure pursuit

def test_todo6_straight_and_side():
    line = resample(np.array([[0.0, 0.0], [5.0, 0.0]]), 0.05)
    v, w, idx, tgt = pure_pursuit((0.0, 0.0, 0.0), line, 0, 0.5)
    assert v == pytest.approx(0.6) and w == pytest.approx(0.0, abs=1e-9)
    assert np.linalg.norm(tgt) == pytest.approx(0.5, abs=0.05)
    v, w, idx, tgt = pure_pursuit((1.0, 0.3, 0.0), line, 0, 0.5)         # left of the path -> turn right
    assert w < 0 and idx >= 15 and tgt[0] > 1.0
    alpha = math.atan2(tgt[1] - 0.3, tgt[0] - 1.0)
    assert w == pytest.approx(2 * 0.6 * math.sin(alpha) / math.hypot(tgt[0] - 1.0, tgt[1] - 0.3))


def test_todo6_turn_in_place_clip_and_monotone_idx():
    line = resample(np.array([[0.0, 0.0], [5.0, 0.0]]), 0.05)
    v, w, _, _ = pure_pursuit((1.0, 0.0, math.pi), line, 20, 0.5)       # facing backwards
    assert v == 0.0 and abs(w) == pytest.approx(2.0)
    v, w, _, tgt = pure_pursuit((1.0, 0.0, 1.4), line, 20, 0.3, v_ref=0.8, w_max=1.0)   # sharp: clip
    assert abs(w) == pytest.approx(1.0) and 0 < v < 0.8
    L = math.hypot(tgt[0] - 1.0, tgt[1])
    alpha = math.atan2(tgt[1], tgt[0] - 1.0) - 1.4
    assert v / abs(w) == pytest.approx(L / (2 * abs(math.sin(alpha))), rel=1e-6)   # same turning radius
    _, _, idx, _ = pure_pursuit((0.0, 0.0, 0.0), line, 40, 0.5)
    assert idx >= 40                                                     # never moves backward


# ----------------------------------------------------------------------------- TODO 7 · closed loop

@pytest.fixture(scope="module")
def corridor():
    return corridor_world(0, 1.2)


def test_todo7_reaches_goal_on_centerline(corridor):
    out = navigate(corridor, corridor.centerline, lookahead=0.6)
    assert out["status"] == "goal"
    traj = out["traj"]
    assert traj.shape[1] == 5 and traj[0, :3] == pytest.approx(corridor.start)
    assert out["time"] == pytest.approx((len(traj) - 1) * DT)
    assert np.linalg.norm(traj[-1, :2] - corridor.centerline[-1]) <= 0.15
    assert not any(corridor.collides(s[:2]) for s in traj)
    assert replay_error(traj, corridor.start) < 1e-6        # every step is unicycle_step with legal v, w


def test_todo7_collision_and_timeout(corridor):
    s = np.asarray(corridor.start[:2])
    yaw = corridor.start[2]
    into_wall = np.array([s, s + 3.0 * np.array([-math.sin(yaw), math.cos(yaw)])])   # sideways into the wall
    out = navigate(corridor, into_wall, lookahead=0.4)
    assert out["status"] == "collision" and corridor.collides(out["traj"][-1, :2])
    out = navigate(corridor, corridor.centerline, max_time=1.0)
    assert out["status"] == "timeout" and out["time"] == pytest.approx(1.0)


# ----------------------------------------------------------------------------- Bonus · plan on your own map

def test_bonus_replan_on_own_map():
    w = random_world(2)
    out = bonus(navigate_replan, w, max_time=60.0)
    assert set(out) >= {"status", "time", "traj", "n_replans", "map_hits"}
    assert out["status"] in {"goal", "collision", "timeout", "no_path"}
    assert out["n_replans"] >= 1 and out["map_hits"] > 0
    assert out["time"] == pytest.approx((len(out["traj"]) - 1) * DT)
    if out["status"] == "goal":
        assert np.linalg.norm(out["traj"][-1, :2] - np.asarray(w.goal)) <= 0.15
