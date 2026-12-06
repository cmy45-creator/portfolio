"""Pedestrian truss bridge design study - ENGRD 2020, Fall 2026.
2-D pin-jointed truss, direct stiffness solution, unit-load deflection check."""
import numpy as np, itertools

g = 9.81
L_SPAN, P_TOTAL, FS = 12.0, 30e3, 2.0
P_TRUSS = P_TOTAL / 2                      # load shared symmetrically by two trusses
DEFL_MAX = 0.025
SLEND_C, SLEND_T = 200, 300                # max L/r, compression / tension

MATS = {
    "Al 6061-T6":      dict(E=68.9e9, Fy=276e6, rho=2700),
    "Steel A500 Gr.B": dict(E=200e9,  Fy=290e6, rho=7850),
}
IN = 25.4
ODS = [1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 3.5, 4.0]          # in
WALLS = [0.065, 0.083, 0.120, 0.188, 0.250]                     # in
def tube(D, t):
    D, t = D * IN / 1e3, t * IN / 1e3
    d = D - 2 * t
    A = np.pi / 4 * (D**2 - d**2); I = np.pi / 64 * (D**4 - d**4)
    return dict(D=D, t=t, A=A, I=I, r=np.sqrt(I / A))
# D/t <= 30 keeps thin-walled tubes away from local (shell) buckling
CAT = sorted([tube(D, t) for D in ODS for t in WALLS if D / t <= 30 and t < D / 4], key=lambda c: c["A"])

def geometry(kind, H, n, L=L_SPAN):
    """Return nodes, members, member group names. Bottom chord nodes 0..n."""
    p = L / n
    nodes = [(i * p, 0.0) for i in range(n + 1)]
    mem, grp = [], []
    def add(a, b, gname): mem.append((a, b)); grp.append(gname)
    for i in range(n): add(i, i + 1, "Bottom chord")
    if kind == "Warren":
        top = [len(nodes) + i for i in range(n)]
        nodes += [((i + 0.5) * p, H) for i in range(n)]
        for i in range(n - 1): add(top[i], top[i + 1], "Top chord")
        for i in range(n):
            add(i, top[i], "End post" if i == 0 else "Diagonal")
            add(top[i], i + 1, "End post" if i == n - 1 else "Diagonal")
    else:
        top = {i: len(nodes) + i - 1 for i in range(1, n)}
        nodes += [(i * p, H) for i in range(1, n)]
        for i in range(1, n - 1): add(top[i], top[i + 1], "Top chord")
        add(0, top[1], "End post"); add(top[n - 1], n, "End post")
        for i in range(1, n): add(i, top[i], "Vertical")
        h = n // 2
        for i in range(1, n - 1):
            pratt = (top[i], i + 1) if i < h else (i, top[i + 1])
            howe  = (i, top[i + 1]) if i < h else (top[i], i + 1)
            add(*(pratt if kind == "Pratt" else howe), "Diagonal")
    return np.array(nodes), mem, grp

def lengths(nodes, mem):
    return np.array([np.hypot(*(nodes[b] - nodes[a])) for a, b in mem])

def solve(nodes, mem, A, E, F, n):
    """Direct stiffness. Pin at node 0, roller at node n. Returns displacements, member forces (+ tension), reactions."""
    N = len(nodes); K = np.zeros((2 * N, 2 * N))
    Lm = lengths(nodes, mem); cs = []
    for k, (a, b) in enumerate(mem):
        c, s = (nodes[b] - nodes[a]) / Lm[k]; cs.append((c, s))
        v = np.array([-c, -s, c, s]); idx = [2*a, 2*a+1, 2*b, 2*b+1]
        K[np.ix_(idx, idx)] += E * A[k] / Lm[k] * np.outer(v, v)
    fixed = [0, 1, 2 * n + 1]; free = [i for i in range(2 * N) if i not in fixed]
    u = np.zeros(2 * N); u[free] = np.linalg.solve(K[np.ix_(free, free)], F[free])
    f = np.array([E * A[k] / Lm[k] * ((u[2*b] - u[2*a]) * c + (u[2*b+1] - u[2*a+1]) * s)
                  for k, ((a, b), (c, s)) in enumerate(zip(mem, cs))])
    R = K @ u - F
    return u, f, R[fixed]

def loads(nodes, mem, A, rho, n, self_weight=True):
    F = np.zeros(2 * len(nodes))
    for i in range(n + 1):                         # deck load to bottom-chord panel points
        F[2*i+1] -= P_TRUSS / n * (0.5 if i in (0, n) else 1.0)
    if self_weight:
        W = rho * g * A * lengths(nodes, mem)
        for k, (a, b) in enumerate(mem):
            F[2*a+1] -= W[k] / 2; F[2*b+1] -= W[k] / 2
    return F

def ok(c, f, Lm, M):
    if abs(f) * FS > M["Fy"] * c["A"]: return False
    if f < 0:
        if -f * FS > np.pi**2 * M["E"] * c["I"] / Lm**2: return False
        if Lm / c["r"] > SLEND_C: return False
    elif Lm / c["r"] > SLEND_T: return False
    return True

def design(kind, H, n, mat, mode="grouped"):
    """mode: 'uniform' (one size everywhere), 'grouped' (one size per member type), 'individual'."""
    nodes, mem, grp = geometry(kind, H, n); M = MATS[mat]; Lm = lengths(nodes, mem)
    keys = {"uniform": ["all"] * len(mem), "grouped": grp, "individual": list(range(len(mem)))}[mode]
    sel = {k: 0 for k in set(keys)}
    for _ in range(50):
        A = np.array([CAT[sel[k]]["A"] for k in keys])
        F = loads(nodes, mem, A, M["rho"], n)
        u, f, R = solve(nodes, mem, A, M["E"], F, n)
        new = {}
        for k in set(keys):
            ids = [j for j in range(len(mem)) if keys[j] == k]
            new[k] = next(i for i, c in enumerate(CAT) if all(ok(c, f[j], Lm[j], M) for j in ids))
        # deflection: step up the largest-force group until within limit
        if new == sel:
            if -u[1::2].min() <= DEFL_MAX: break
            # bump the group that buys the most stiffness per kg added
            d0, m0, best = -u[1::2].min(), M["rho"] * (A * Lm).sum(), None
            for k in set(keys):
                if sel[k] + 1 >= len(CAT): continue
                trial = dict(sel); trial[k] += 1
                At = np.array([CAT[trial[q]]["A"] for q in keys])
                ut, _, _ = solve(nodes, mem, At, M["E"], loads(nodes, mem, At, M["rho"], n), n)
                gain = (d0 + ut[1::2].min()) / (M["rho"] * (At * Lm).sum() - m0)
                if best is None or gain > best[0]: best = (gain, k)
            new[best[1]] += 1
        sel = {k: max(sel[k], new[k]) for k in sel}
    A = np.array([CAT[sel[k]]["A"] for k in keys])
    return dict(kind=kind, H=H, n=n, mat=mat, mode=mode, nodes=nodes, mem=mem, grp=grp, keys=keys,
                sec=[CAT[sel[k]] for k in keys], A=A, Lm=Lm, f=f, u=u, R=R, F=F,
                mass=M["rho"] * (A * Lm).sum(), defl=-u[1::2].min(), M=M)

def unit_load(d, node):
    """Virtual-work deflection at a bottom-chord node: delta = sum(F f L / AE)."""
    nodes, mem, n = d["nodes"], d["mem"], d["n"]
    Fu = np.zeros(2 * len(nodes)); Fu[2 * node + 1] = -1.0
    _, fu, _ = solve(nodes, mem, d["A"], d["M"]["E"], Fu, n)
    terms = d["f"] * fu * d["Lm"] / (d["A"] * d["M"]["E"])
    return fu, terms, terms.sum()

if __name__ == "__main__":
    rows = []
    for kind, H, n, mat in itertools.product(["Pratt", "Howe", "Warren"], [2.0, 2.5, 3.0], [4, 6], MATS):
        d = design(kind, H, n, mat)
        rows.append(d)
    rows.sort(key=lambda r: r["mass"])
    for r in rows:
        print(f"{r['kind']:7}{r['H']:4} {r['n']} {r['mat']:16} {r['mass']:6.1f} kg/truss  {r['defl']*1e3:5.1f} mm  {len(r['mem'])} mem")
