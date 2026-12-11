"""Your code for the Robot branch: fill in every ``# BEGIN TODO n`` ... ``# END TODO n`` block.

Units: metres, seconds, radians. Angles counter-clockwise, ``yaw = 0`` along +x.
Grids are indexed ``occ[i, j]`` with ``i`` along x and ``j`` along y (see ``world.GridSpec``).

TODO 1  fk_2link, ik_2link                 arm kinematics (2 revolute joints)
TODO 2  inflate_grid, scan_to_grid         occupancy grid from a LiDAR scan
TODO 3  astar                              grid planner, 8-connected
TODO 4  rrt_star                           sampling planner
TODO 5  shortcut, path_curvature           smoothing and the curvature it leaves
TODO 6  pure_pursuit                       steering law for a unicycle
TODO 7  navigate                           closed loop: follow a path until goal / contact / timeout
Bonus   navigate_replan                    plan on your own LiDAR map and replan while driving
"""
from __future__ import annotations

import heapq
import math

import numpy as np

from .world import (DT, ROBOT_RADIUS, V_MAX, W_MAX, GridSpec, grid_segment_free, lidar_scan, resample,
                    unicycle_step, wrap)

__all__ = ["fk_2link", "ik_2link", "inflate_grid", "scan_to_grid", "astar", "rrt_star", "shortcut",
           "path_curvature", "pure_pursuit", "navigate", "navigate_replan"]


# ============================================================================ TODO 1 · arm kinematics
def fk_2link(q, l1: float = 0.4, l2: float = 0.3) -> np.ndarray:
    """Forward kinematics of a planar arm with two revolute joints, base at the origin.

    Args:
        q: Joint angles ``(q1, q2)``; ``q2`` is measured relative to link 1.
        l1, l2: Link lengths (m).

    Returns:
        End-effector position ``array([x, y])``.
    """
    # BEGIN TODO 1
    q1, q2 = float(q[0]), float(q[1])
    # elbow = l1 (cos q1, sin q1); the end effector adds l2 along the absolute angle q1 + q2
    return np.array([l1 * math.cos(q1) + l2 * math.cos(q1 + q2),
                     l1 * math.sin(q1) + l2 * math.sin(q1 + q2)])
    # END TODO 1


def ik_2link(x: float, y: float, l1: float = 0.4, l2: float = 0.3, elbow_up: bool = True):
    """Analytic inverse kinematics of the same arm.

    Returns:
        ``array([q1, q2])`` that reaches ``(x, y)``, or ``None`` if the point is out of reach.
        ``elbow_up=True`` picks the solution with ``q2 <= 0`` (elbow above the line base -> target for a target on +x).
        Both angles wrapped to ``[-pi, pi)``.
    """
    # BEGIN TODO 1
    r = math.hypot(x, y)
    eps = 1e-9
    if r > l1 + l2 + eps or r < abs(l1 - l2) - eps:
        return None                                    # outside the annulus |l1 - l2| <= r <= l1 + l2
    # law of cosines: r^2 = l1^2 + l2^2 + 2 l1 l2 cos(q2); clip absorbs round-off at the reach limits
    c2 = float(np.clip((x * x + y * y - l1 * l1 - l2 * l2) / (2.0 * l1 * l2), -1.0, 1.0))
    q2 = math.acos(c2)                                 # in [0, pi]
    if elbow_up:
        q2 = -q2                                       # elbow-up branch: q2 <= 0
    # q1 = direction to the target minus the angle the target makes with link 1
    q1 = math.atan2(y, x) - math.atan2(l2 * math.sin(q2), l1 + l2 * math.cos(q2))
    return np.array([float(wrap(q1)), float(wrap(q2))])
    # END TODO 1


# ============================================================================ TODO 2 · occupancy grid
def inflate_grid(occ, res: float, radius: float):
    """Grow every occupied cell by a disc of ``radius`` metres (a cell is occupied if its centre is within
    ``radius`` of an occupied cell centre). ``radius <= 0`` returns a copy."""
    # BEGIN TODO 2
    occ = np.asarray(occ, bool)
    out = occ.copy()
    if radius <= 0 or not occ.any():
        return out
    k = int(math.floor(radius / res + 1e-9))           # largest cell offset that can be inside the disc
    lim = (radius / res) ** 2 + 1e-9
    nx, ny = occ.shape
    for di in range(-k, k + 1):
        for dj in range(-k, k + 1):
            if (di == 0 and dj == 0) or di * di + dj * dj > lim:
                continue
            # out[i + di, j + dj] |= occ[i, j] for every (i, j) where both cells are inside the grid
            out[max(di, 0):nx + min(di, 0), max(dj, 0):ny + min(dj, 0)] |= \
                occ[max(-di, 0):nx + min(-di, 0), max(-dj, 0):ny + min(-dj, 0)]
    return out
    # END TODO 2


def scan_to_grid(ranges, angles, pose, spec: GridSpec, max_range: float = 6.0, inflate: float = 0.0, occ=None):
    """Mark the end point of every beam that hit something (``range < max_range``) as occupied, then inflate.

    Args:
        ranges, angles: From ``world.lidar_scan`` (angles relative to the robot heading).
        pose: Robot pose ``(x, y, yaw)`` at the time of the scan.
        spec: Grid geometry; end points outside the grid are ignored.
        inflate: Inflation radius (m) applied with ``inflate_grid``.
        occ: Optional existing grid (hits before inflation) to add to; it is not modified.

    Returns:
        ``(hits, occ_inflated)``: the raw hit grid (use it as ``occ`` for the next scan) and the inflated grid.
    """
    # BEGIN TODO 2
    hits = np.zeros(spec.shape, bool) if occ is None else np.array(occ, bool, copy=True)
    ranges, angles = np.asarray(ranges, float), np.asarray(angles, float)
    hit = ranges < max_range                           # a beam at max_range returned nothing
    if hit.any():
        x, y, yaw = float(pose[0]), float(pose[1]), float(pose[2])
        th = yaw + angles[hit]                         # beam angle in the world frame
        px = x + ranges[hit] * np.cos(th)
        py = y + ranges[hit] * np.sin(th)
        i = np.floor((px - spec.x0) / spec.res).astype(int)
        j = np.floor((py - spec.y0) / spec.res).astype(int)
        ok = (i >= 0) & (j >= 0) & (i < spec.nx) & (j < spec.ny)
        hits[i[ok], j[ok]] = True
    return hits, inflate_grid(hits, spec.res, inflate)
    # END TODO 2


# ============================================================================ TODO 3 · A*
def astar(occ, start, goal):
    """A* on an 8-connected grid.

    Moves cost 1 (straight) or sqrt(2) (diagonal); a diagonal move is allowed only if both side cells are free
    (no corner cutting). Use an admissible heuristic (octile or Euclidean distance).

    Args:
        occ: Bool grid, ``True`` = blocked.
        start, goal: Cells ``(i, j)``.

    Returns:
        ``(path, n_expanded)``: list of cells from start to goal inclusive (``None`` if no path or if start/goal
        is blocked or outside the grid) and the number of cells popped from the open list.
    """
    # BEGIN TODO 3
    occ = np.asarray(occ, bool)
    nx, ny = occ.shape
    si, sj = int(start[0]), int(start[1])
    gi, gj = int(goal[0]), int(goal[1])
    if not (0 <= si < nx and 0 <= sj < ny and 0 <= gi < nx and 0 <= gj < ny):
        return None, 0
    blocked = occ.ravel().tolist()                     # flat Python list: k = i * ny + j (fast lookups)
    s, g = si * ny + sj, gi * ny + gj
    if blocked[s] or blocked[g]:
        return None, 0
    SQ2 = math.sqrt(2.0)
    D = SQ2 - 1.0

    def h(i, j):                                       # octile distance: exact cost on an empty 8-connected grid
        dx, dy = abs(i - gi), abs(j - gj)
        return (dx + D * dy) if dx > dy else (dy + D * dx)

    INF = math.inf
    gcost = [INF] * (nx * ny)
    parent = [-1] * (nx * ny)
    closed = bytearray(nx * ny)
    gcost[s] = 0.0
    h0 = h(si, sj)
    heap = [(h0, h0, s)]                               # (f, h, cell): ties broken towards the goal
    moves = ((1, 0, 1.0), (-1, 0, 1.0), (0, 1, 1.0), (0, -1, 1.0),
             (1, 1, SQ2), (1, -1, SQ2), (-1, 1, SQ2), (-1, -1, SQ2))
    n_expanded = 0
    while heap:
        _, _, k = heapq.heappop(heap)
        if closed[k]:
            continue                                   # stale entry: this cell was already expanded cheaper
        closed[k] = 1
        n_expanded += 1
        if k == g:
            path = []
            while k != -1:
                path.append((k // ny, k % ny))
                k = parent[k]
            return path[::-1], n_expanded
        i, j = divmod(k, ny)
        gk = gcost[k]
        for di, dj, c in moves:
            ni, nj = i + di, j + dj
            if not (0 <= ni < nx and 0 <= nj < ny):
                continue
            n = ni * ny + nj
            if blocked[n] or closed[n]:
                continue
            # no corner cutting: a diagonal step needs both side cells free
            if di and dj and (blocked[ni * ny + j] or blocked[i * ny + nj]):
                continue
            ng = gk + c
            if ng < gcost[n]:
                gcost[n] = ng
                parent[n] = k
                hn = h(ni, nj)
                heapq.heappush(heap, (ng + hn, hn, n))
    return None, n_expanded
    # END TODO 3


# ============================================================================ TODO 4 · RRT*
def rrt_star(is_free, start, goal, bounds, rng, n_iter: int = 1500, step: float = 0.5, radius: float = 1.0,
             goal_bias: float = 0.1, goal_tol: float = 0.3):
    """RRT* in the plane.

    Each iteration: sample a point (the goal with probability ``goal_bias``, else uniform in ``bounds``), steer
    from the nearest node at most ``step`` m towards it, and if ``is_free(nearest, new)``:
    choose the parent among the nodes within ``radius`` that gives the lowest cost-to-come through a free segment,
    then rewire those neighbours through the new node when that lowers their cost.
    Keep iterating after the goal is first reached (that is what makes it RRT*, not RRT).

    Args:
        is_free: ``is_free(a, b) -> bool`` for the straight segment ``a -> b``.
        start, goal: ``(x, y)``.
        bounds: ``(xmin, ymin, xmax, ymax)``.
        rng: ``np.random.Generator`` (use only this for randomness).
        goal_tol: A node within this distance of the goal with a free segment to it can finish the path.

    Returns:
        ``(path, info)``: ``path`` is an ``(N, 2)`` array from start to exactly ``goal`` (``None`` if not found);
        ``info = {"n_nodes": int, "cost": float (path length, inf if none), "first_iter": int or None}``
        where ``first_iter`` is the iteration at which the goal was first reached.
    """
    # BEGIN TODO 4
    start = np.asarray(start, float)[:2]
    goal = np.asarray(goal, float)[:2]
    xmin, ymin, xmax, ymax = (float(b) for b in bounds)
    cap = n_iter + 1
    pts = np.zeros((cap, 2))
    cost = np.zeros(cap)
    parent = np.full(cap, -1, dtype=int)
    children = [[] for _ in range(cap)]
    pts[0] = start
    n = 1
    goal_nodes = []                                    # nodes within goal_tol with a free segment to the goal
    first_iter = None

    def set_cost(node, c):
        """Give ``node`` cost ``c`` and shift every descendant by the same amount (keeps costs consistent)."""
        delta = c - cost[node]
        stack = [node]
        while stack:
            m = stack.pop()
            cost[m] += delta
            stack.extend(children[m])

    for it in range(n_iter):
        if rng.random() < goal_bias:
            q = goal.copy()
        else:
            q = np.array([rng.uniform(xmin, xmax), rng.uniform(ymin, ymax)])
        d_all = np.hypot(pts[:n, 0] - q[0], pts[:n, 1] - q[1])
        near = int(np.argmin(d_all))
        d = float(d_all[near])
        if d < 1e-9:
            continue
        new = q if d <= step else pts[near] + (q - pts[near]) * (step / d)   # steer at most `step` m
        if not is_free(pts[near], new):
            continue
        # neighbours of the new point within `radius`
        dn = np.hypot(pts[:n, 0] - new[0], pts[:n, 1] - new[1])
        nb = np.flatnonzero(dn <= radius)
        # CHOOSE PARENT: cheapest cost-to-come through a free segment (nearest is known free, so a fallback exists)
        best, best_c = near, float(cost[near] + dn[near])
        for m in nb[np.argsort(cost[nb] + dn[nb], kind="stable")]:
            c = float(cost[m] + dn[m])
            if c >= best_c:
                break                                  # sorted: no cheaper candidate left
            if is_free(pts[m], new):
                best, best_c = int(m), c
                break
        k = n
        pts[k], cost[k], parent[k] = new, best_c, best
        children[best].append(k)
        n += 1
        # REWIRE: route neighbours through the new node when that is cheaper
        for m in nb:
            m = int(m)
            if m == best:
                continue
            c = best_c + float(dn[m])
            if c + 1e-12 < cost[m] and is_free(new, pts[m]):
                children[parent[m]].remove(m)
                parent[m] = k
                children[k].append(m)
                set_cost(m, c)
        if float(np.hypot(*(goal - new))) <= goal_tol and is_free(new, goal):
            goal_nodes.append(k)
            if first_iter is None:
                first_iter = it                        # keep iterating: RRT* keeps improving the path
    info = {"n_nodes": int(n), "cost": math.inf, "first_iter": first_iter}
    if not goal_nodes:
        return None, info
    end = min(goal_nodes, key=lambda m: float(cost[m] + np.hypot(*(goal - pts[m]))))
    chain = []
    m = end
    while m != -1:
        chain.append(pts[m].copy())
        m = int(parent[m])
    path = np.array(chain[::-1])
    if np.hypot(*(path[-1] - goal)) < 1e-9:
        path[-1] = goal                                # the node is the goal itself: no zero-length segment
    else:
        path = np.vstack([path, goal])
    path[0] = start
    seg = np.linalg.norm(np.diff(path, axis=0), axis=1)
    info["cost"] = float(seg.sum())
    return path, info
    # END TODO 4


# ============================================================================ TODO 5 · smoothing
def shortcut(path, is_free, rng, n_iter: int = 200):
    """Random shortcutting: pick two points on the path, and if the straight segment between them is free,
    replace everything in between by that segment. The first and last points never move.

    Returns:
        ``(N, 2)`` array, never longer than the input path.
    """
    # BEGIN TODO 5
    p = np.array(path, float, copy=True)
    for _ in range(n_iter):
        if len(p) <= 2:
            break
        i, j = sorted(int(v) for v in rng.integers(0, len(p), 2))
        if j - i <= 1:
            continue                                   # neighbours: nothing in between to remove
        if is_free(p[i], p[j]):
            # straight segment is shorter than the detour it replaces (triangle inequality); ends stay put
            p = np.vstack([p[:i + 1], p[j:]])
    return p
    # END TODO 5


def path_curvature(path, spacing: float = 0.05) -> np.ndarray:
    """Curvature (1/m) along the path after ``world.resample(path, spacing)``.

    For three consecutive points ``a, b, c`` use the Menger curvature ``4 * area(a, b, c) / (|ab| |bc| |ca|)``
    with a sign: positive for a left turn. Returns an array with one value per interior point
    (empty if fewer than 3 points).
    """
    # BEGIN TODO 5
    p = resample(path, spacing)
    if len(p) < 3:
        return np.zeros(0)
    a, b, c = p[:-2], p[1:-1], p[2:]
    ab, ac = b - a, c - a
    cross = ab[:, 0] * ac[:, 1] - ab[:, 1] * ac[:, 0]  # = 2 * signed area, > 0 for a left turn
    den = (np.linalg.norm(ab, axis=1) * np.linalg.norm(c - b, axis=1) * np.linalg.norm(ac, axis=1))
    k = np.zeros(len(cross))
    ok = den > 1e-15
    k[ok] = 2.0 * cross[ok] / den[ok]                  # 4 * area / (|ab| |bc| |ca|)
    return k
    # END TODO 5


# ============================================================================ TODO 6 · pure pursuit
def pure_pursuit(pose, path, idx: int, lookahead: float, v_ref: float = 0.6, w_max: float = W_MAX):
    """Pure pursuit for a unicycle.

    1. Move ``idx`` forward (never backward) to the path point closest to the robot, searching only a short
       window ahead (at most ``2 * lookahead`` m of path) so a path that comes back near itself is not skipped.
    2. Target = first path point at least ``lookahead`` m from the robot, searching forward from ``idx``;
       if none is that far, the last point.
    3. ``alpha`` = bearing of the target in the robot frame. If ``|alpha| > pi/2`` turn in place:
       ``v = 0, w = w_max * sign(alpha)``. Otherwise ``w = 2 v_ref sin(alpha) / L`` with ``L`` the distance to the
       target; if ``|w| > w_max`` clip it and lower ``v`` so the turning radius stays the same.

    Args:
        pose: ``(x, y, yaw)``.
        path: ``(N, 2)`` points, densely spaced (use ``world.resample``).

    Returns:
        ``(v, w, idx, target)``.
    """
    # BEGIN TODO 6
    path = np.asarray(path, float)
    x, y, yaw = float(pose[0]), float(pose[1]), float(pose[2])
    n = len(path)
    idx = int(min(max(idx, 0), n - 1))
    # 1. closest point in a window of at most 2 * lookahead m of path ahead of idx (idx never moves back)
    seg = np.linalg.norm(np.diff(path[idx:], axis=0), axis=1)
    s = np.r_[0.0, np.cumsum(seg)]
    end = idx + int(np.searchsorted(s, 2.0 * lookahead, side="right"))
    win = path[idx:max(end, idx + 1)]
    d_win = np.hypot(win[:, 0] - x, win[:, 1] - y)
    idx = idx + int(np.argmin(d_win))
    # 2. target: first point from idx at least `lookahead` m from the robot, else the last point
    d = np.hypot(path[idx:, 0] - x, path[idx:, 1] - y)
    far = np.flatnonzero(d >= lookahead)
    t = idx + int(far[0]) if len(far) else n - 1
    target = path[t].copy()
    dx, dy = target[0] - x, target[1] - y
    L = math.hypot(dx, dy)
    if L < 1e-9:
        return 0.0, 0.0, idx, target
    # 3. bearing of the target in the robot frame
    alpha = float(wrap(math.atan2(dy, dx) - yaw))
    if abs(alpha) > math.pi / 2:
        return 0.0, float(w_max * np.sign(alpha)), idx, target     # target behind: turn in place
    v = float(v_ref)
    w = 2.0 * v * math.sin(alpha) / L                  # arc through the target: curvature 2 sin(alpha) / L
    if abs(w) > w_max:
        v *= w_max / abs(w)                            # same radius v / w, turn rate at the limit
        w = math.copysign(w_max, w)
    return v, w, idx, target
    # END TODO 6


# ============================================================================ TODO 7 · closed loop
def navigate(world, path, lookahead: float = 0.6, v_ref: float = 0.6, max_time: float = 60.0, goal_tol: float = 0.15,
             start_pose=None):
    """Follow ``path`` with ``pure_pursuit`` on the simulated robot until one of:

    * ``"goal"``: the robot centre is within ``goal_tol`` of the last path point,
    * ``"collision"``: ``world.collides(xy)`` after a step (stop there),
    * ``"timeout"``: ``max_time`` seconds elapsed.

    Steps: resample the path every 0.05 m; state ``[x, y, yaw, v, w]`` starts at ``start_pose`` (default
    ``world.start``) at rest; each step call ``pure_pursuit`` then ``unicycle_step`` from ``world.py`` (time step ``DT``).
    Within ``lookahead`` of the goal, scale ``v_ref`` by ``distance / lookahead`` (but at least 0.1 m/s) so the
    robot does not overshoot.

    Returns:
        ``{"status": str, "time": float, "traj": (T+1, 5) array of states including the start}``.
    """
    # BEGIN TODO 7
    ref = resample(path, 0.05)
    goal = ref[-1]
    sp = world.start if start_pose is None else start_pose
    state = np.array([float(sp[0]), float(sp[1]), float(sp[2]), 0.0, 0.0])
    traj = [state.copy()]
    n_max = int(round(max_time / DT))
    idx, steps, status = 0, 0, "timeout"
    if np.hypot(*(state[:2] - goal)) <= goal_tol:
        status = "goal"
    while status == "timeout" and steps < n_max:
        dist = float(np.hypot(*(state[:2] - goal)))
        vr = v_ref if dist >= lookahead else min(v_ref, max(0.1, v_ref * dist / lookahead))   # slow down near goal
        v, w, idx, _ = pure_pursuit(state[:3], ref, idx, lookahead, vr)
        state = unicycle_step(state, v, w, DT)
        traj.append(state)
        steps += 1
        if world.collides(state[:2]):
            status = "collision"
        elif np.hypot(*(state[:2] - goal)) <= goal_tol:
            status = "goal"
    return {"status": status, "time": steps * DT, "traj": np.array(traj)}
    # END TODO 7


# ============================================================================ Bonus · plan on your own map
def navigate_replan(world, lookahead: float = 0.6, v_ref: float = 0.6, res: float = 0.05,
                    inflate: float = ROBOT_RADIUS + 0.05, noise_std: float = 0.0, replan_every: float = 1.0,
                    max_time: float = 90.0, goal_tol: float = 0.15, seed: int = 0, n_beams: int = 180):
    """Drive from ``world.start`` to ``world.goal`` WITHOUT the prior map: the robot starts with an empty grid
    (unknown = free), scans with ``lidar_scan(world, pose, n_beams, noise_std=noise_std, rng=...)``, adds the hits
    with your ``scan_to_grid``, plans with your ``astar`` on the inflated grid and follows with ``pure_pursuit``.
    Every ``replan_every`` seconds it scans again and replans from where it is. If the robot's own cell or the goal
    cell becomes blocked in the inflated grid, clear a disc of ``inflate`` around it before planning.

    Returns:
        ``{"status": "goal"|"collision"|"timeout"|"no_path", "time", "traj", "n_replans", "map_hits": int}``.
    """
    # BEGIN BONUS
    rng = np.random.default_rng(seed)
    x0, y0, x1, y1 = world.bounds
    spec = GridSpec(x0, y0, res, int(math.ceil((x1 - x0) / res)), int(math.ceil((y1 - y0) / res)))
    goal = np.asarray(world.goal, float)
    goal_cell = spec.to_cell(goal)
    k = int(math.floor(inflate / res + 1e-9))
    di, dj = np.meshgrid(np.arange(-k, k + 1), np.arange(-k, k + 1), indexing="ij")
    disc = (di ** 2 + dj ** 2) * res * res <= inflate ** 2 + 1e-12
    di, dj = di[disc], dj[disc]

    def clear_disc(occ, cell):
        """Free a disc of `inflate` around `cell` (the robot or the goal must never sit in an obstacle)."""
        i, j = cell[0] + di, cell[1] + dj
        ok = (i >= 0) & (j >= 0) & (i < spec.nx) & (j < spec.ny)
        occ[i[ok], j[ok]] = False

    hits = np.zeros(spec.shape, bool)                  # empty prior map: unknown = free
    state = np.array([*map(float, world.start), 0.0, 0.0])
    traj = [state.copy()]
    every = max(1, int(round(replan_every / DT)))
    n_max = int(round(max_time / DT))
    ref, idx, n_replans, steps, status = None, 0, 0, 0, "timeout"
    while steps < n_max:
        if steps % every == 0:
            ranges, angles = lidar_scan(world, state[:3], n_beams, noise_std=noise_std, rng=rng)
            hits, occ = scan_to_grid(ranges, angles, state[:3], spec, inflate=inflate, occ=hits)
            here = spec.to_cell(state[:2])
            if spec.inside(here) and occ[here]:
                clear_disc(occ, here)
            if spec.inside(goal_cell) and occ[goal_cell]:
                clear_disc(occ, goal_cell)
            cells, _ = astar(occ, here, goal_cell)
            n_replans += 1
            if cells is not None:
                p = spec.to_xy(np.array(cells))
                p[0], p[-1] = state[:2], goal
                ref, idx = resample(p, 0.05), 0
            elif ref is None:
                status = "no_path"                     # nothing to follow, not even an old plan
                break
            # else: keep following the previous plan until the next scan
        dist = float(np.hypot(*(state[:2] - goal)))
        vr = v_ref if dist >= lookahead else min(v_ref, max(0.1, v_ref * dist / lookahead))
        v, w, idx, _ = pure_pursuit(state[:3], ref, idx, lookahead, vr)
        state = unicycle_step(state, v, w, DT)
        traj.append(state)
        steps += 1
        if world.collides(state[:2]):
            status = "collision"
            break
        if np.hypot(*(state[:2] - goal)) <= goal_tol:
            status = "goal"
            break
    return {"status": status, "time": steps * DT, "traj": np.array(traj), "n_replans": n_replans,
            "map_hits": int(hits.sum())}
    # END BONUS
