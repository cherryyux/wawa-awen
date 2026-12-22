"""2D articulated figure: pose = absolute segment angles (deg, CCW from +x, y up)."""
import math
import cairocffi as cairo

# segment lengths (m)
L = dict(torso=0.50, neck=0.07, ua=0.29, fa=0.25, hand=0.085, th=0.43, sh=0.41)
HEAD_R = 0.105
KEYS = ['t', 'h', 'ua1', 'fa1', 'ua2', 'fa2', 'th1', 'sh1', 'ft1', 'th2', 'sh2', 'ft2']

def d(a):
    r = math.radians(a)
    return (math.cos(r), math.sin(r))

def add(p, v, s=1.0):
    return (p[0] + v[0] * s, p[1] + v[1] * s)

def lerp_ang(a, b, u):
    diff = (b - a + 180) % 360 - 180
    return a + diff * u

def full(p):
    """fill defaults"""
    q = dict(view='side', face=1, spine=0.0, lift=0.0, Ls={})
    q.update(p)
    for side in '12':
        q.setdefault('hd' + side, q['fa' + side])
    q.setdefault('h', q['t'])
    return q

def interp(a, b, u):
    a, b = full(a), full(b)
    out = dict(a)
    for k in KEYS + ['hd1', 'hd2']:
        out[k] = lerp_ang(a[k], b[k], u)
    out['spine'] = a['spine'] + (b['spine'] - a['spine']) * u
    out['lift'] = a['lift'] + (b['lift'] - a['lift']) * u
    Ls = {}
    for k in set(a['Ls']) | set(b['Ls']):
        Ls[k] = a['Ls'].get(k, 1.0) + (b['Ls'].get(k, 1.0) - a['Ls'].get(k, 1.0)) * u
    out['Ls'] = Ls
    if u >= 0.5:
        out['view'], out['face'] = b['view'], b['face']
        out['top'] = b.get('top', False)
    return out

def bez(p0, c, p1, n):
    pts = []
    for i in range(n + 1):
        u = i / n
        x = (1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * c[0] + u * u * p1[0]
        y = (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * c[1] + u * u * p1[1]
        pts.append((x, y))
    return pts

def geometry(p):
    """Return drawable primitives in pose space (pelvis at origin)."""
    p = full(p)
    Ls = p['Ls']
    ln = lambda k, base: L[base] * Ls.get(k, 1.0)
    front = p['view'] == 'front'
    face = p['face']
    tdir = d(p['t'])
    P = (0.0, 0.0)
    C = add(P, tdir, L['torso'])
    # back direction (for spine curvature): side view rotate toward back
    back = d(p['t'] + 90 * face) if not front else d(p['t'] + 90)
    mid = ((P[0] + C[0]) / 2, (P[1] + C[1]) / 2)
    ctrl = add(mid, back, p['spine'])
    spine = bez(P, ctrl, C, 14)
    # shoulder/hip joints
    perp = d(p['t'] - 90)  # screen-right side when torso points up
    if front:
        sh1, sh2 = add(C, perp, 0.165), add(C, perp, -0.165)
        hp1, hp2 = add(P, perp, 0.09), add(P, perp, -0.09)
        sh1, sh2 = add(sh1, tdir, -0.03), add(sh2, tdir, -0.03)
    else:
        sh1 = sh2 = add(C, tdir, -0.03)
        hp1 = hp2 = P
    neck_end = add(C, d(p['h']), L['neck'])
    head = add(neck_end, d(p['h']), HEAD_R * 0.92)
    prims = {'spine': spine, 'front': front, 'C': C, 'neck_end': neck_end, 'head': head}
    if front:
        prims['bun'] = add(head, d(p['h']), HEAD_R * 0.95)
    else:
        prims['bun'] = add(add(head, d(p['h']), 0.035), d(p['h'] + 90 * face), HEAD_R * 0.98)
    for s, shj, hpj in (('1', sh1, hp1), ('2', sh2, hp2)):
        e = add(shj, d(p['ua' + s]), ln('ua' + s, 'ua'))
        w = add(e, d(p['fa' + s]), ln('fa' + s, 'fa'))
        hnd = add(w, d(p['hd' + s]), L['hand'] * Ls.get('hd' + s, 1.0))
        k = add(hpj, d(p['th' + s]), ln('th' + s, 'th'))
        a = add(k, d(p['sh' + s]), ln('sh' + s, 'sh'))
        fl = Ls.get('ft' + s, 0.5 if front else 1.0)
        toe = add(a, d(p['ft' + s]), 0.15 * fl)
        heel = add(a, d(p['ft' + s]), -0.05 * fl)
        prims['arm' + s] = (shj, e, w, hnd)
        prims['leg' + s] = (hpj, k, a, toe, heel)
    return p, prims

# width profiles (radius, m)
def torso_r(u, front):
    if front:
        prof = [(0, 0.165), (0.4, 0.125), (0.72, 0.15), (1.0, 0.16)]
    else:
        prof = [(0, 0.115), (0.42, 0.095), (0.74, 0.11), (1.0, 0.085)]
    for (u0, r0), (u1, r1) in zip(prof, prof[1:]):
        if u <= u1:
            t = (u - u0) / (u1 - u0)
            t = t * t * (3 - 2 * t)
            return r0 + (r1 - r0) * t
    return prof[-1][1]

def all_points(prims):
    pts = []
    for pnt in prims['spine']:
        pts.append((pnt, 0.12))
    pts.append((prims['head'], HEAD_R))
    pts.append((prims['bun'], 0.045))
    for s in '12':
        for q in prims['arm' + s]:
            pts.append((q, 0.035))
        for q in prims['leg' + s]:
            pts.append((q, 0.035))
    return pts

def bbox(pose):
    _, prims = geometry(pose)
    pts = all_points(prims)
    xs0 = min(q[0] - r for q, r in pts); xs1 = max(q[0] + r for q, r in pts)
    ys0 = min(q[1] - r for q, r in pts); ys1 = max(q[1] + r for q, r in pts)
    return xs0, ys0, xs1, ys1

# ---------- drawing ----------
def _capsule(ctx, a, b, ra, rb):
    dx, dy = b[0] - a[0], b[1] - a[1]
    dist = math.hypot(dx, dy)
    if dist < 1e-6:
        ctx.arc(a[0], a[1], max(ra, rb), 0, 2 * math.pi); ctx.fill(); return
    ang = math.atan2(dy, dx)
    # tangent offset angle for tapered capsule
    s = (ra - rb) / dist
    s = max(-0.99, min(0.99, s))
    phi = math.acos(s)
    ctx.new_path()
    ctx.arc(a[0], a[1], ra, ang + phi, ang + 2 * math.pi - phi)
    ctx.arc(b[0], b[1], rb, ang - phi, ang + phi)
    ctx.close_path()
    ctx.fill()

def _cap_path(ctx, a, b, ra, rb):
    dx, dy = b[0] - a[0], b[1] - a[1]
    dist = math.hypot(dx, dy)
    ctx.new_sub_path()
    if dist < 1e-6:
        ctx.arc(a[0], a[1], max(ra, rb), 0, 2 * math.pi); return
    ang = math.atan2(dy, dx)
    s = max(-0.99, min(0.99, (ra - rb) / dist))
    phi = math.acos(s)
    ctx.arc(a[0], a[1], ra, ang + phi, ang + 2 * math.pi - phi)
    ctx.arc(b[0], b[1], rb, ang - phi, ang + phi)
    ctx.close_path()

def _shapes(ctx, caps, col, outline, lw):
    if outline is not None:
        ctx.new_path()
        for c in caps:
            _cap_path(ctx, *c)
        ctx.set_source_rgb(*outline); ctx.set_line_width(lw); ctx.stroke()
    ctx.new_path()
    for c in caps:
        _cap_path(ctx, *c)
    ctx.set_source_rgb(*col); ctx.fill()

def draw(ctx, pose, X, Y, S, col_near, col_far, outline=(0.96, 0.97, 0.95)):
    """Draw figure with pelvis at screen (X, Y), scale S px/m (y up in pose space)."""
    p, prims = geometry(pose)
    T = lambda q: (X + q[0] * S, Y - q[1] * S)
    front = prims['front']
    lw = 0.016 * S

    def leg(s):
        hp, k, a, toe, heel = [T(q) for q in prims['leg' + s]]
        return [(hp, k, 0.078 * S, 0.056 * S), (k, a, 0.054 * S, 0.033 * S), (heel, toe, 0.034 * S, 0.026 * S)]

    def arm(s):
        sh, e, w, hnd = [T(q) for q in prims['arm' + s]]
        return [(sh, e, 0.047 * S, 0.037 * S), (e, w, 0.036 * S, 0.026 * S), (w, hnd, 0.027 * S, 0.022 * S)]

    def body(col):
        ctx.set_source_rgb(*col)
        sp = prims['spine']
        n = len(sp) - 1
        left, right = [], []
        for i, q in enumerate(sp):
            a0 = sp[max(i - 1, 0)]; a1 = sp[min(i + 1, n)]
            tx, ty = a1[0] - a0[0], a1[1] - a0[1]
            m = math.hypot(tx, ty) or 1
            nx, ny = -ty / m, tx / m
            r = torso_r(i / n, front)
            left.append(T((q[0] + nx * r, q[1] + ny * r)))
            right.append(T((q[0] - nx * r, q[1] - ny * r)))
        ctx.new_path()
        ctx.move_to(*left[0])
        for q in left[1:]:
            ctx.line_to(*q)
        for q in reversed(right):
            ctx.line_to(*q)
        ctx.close_path(); ctx.fill()
        r0 = torso_r(0, front) * S; r1 = torso_r(1, front) * S
        P0 = T(sp[0]); P1 = T(sp[-1])
        ctx.arc(P0[0], P0[1], r0, 0, 2 * math.pi); ctx.fill()
        ctx.arc(P1[0], P1[1], r1, 0, 2 * math.pi); ctx.fill()
        _shapes(ctx, [(T(prims['C']), T(prims['neck_end']), 0.045 * S, 0.042 * S)], col, None, 0)
        hx, hy = T(prims['head'])
        ctx.arc(hx, hy, HEAD_R * S, 0, 2 * math.pi); ctx.fill()

    bx, by = T(prims['bun'])
    ctx.set_source_rgb(*col_far)
    ctx.arc(bx, by, 0.048 * S, 0, 2 * math.pi); ctx.fill()
    if front:
        _shapes(ctx, leg('2'), col_near, outline, lw)
        _shapes(ctx, leg('1'), col_near, outline, lw)
        body(col_near)
        _shapes(ctx, arm('2'), col_near, outline, lw)
        _shapes(ctx, arm('1'), col_near, outline, lw)
    else:
        _shapes(ctx, leg('2') + arm('2'), col_far, None, 0)
        body(col_near)
        _shapes(ctx, leg('1'), col_near, outline, lw)
        _shapes(ctx, arm('1'), col_near, outline, lw)

def limb_arms_front(ctx, prims, T, S, col):
    pass

def place(pose, S, cx, floor_y, anchor_x=None):
    """Return (X, Y) screen position for pelvis so that lowest point sits on floor."""
    x0, y0, x1, y1 = bbox(pose)
    lift = full(pose)['lift']
    Y = floor_y + y0 * S - lift * S
    X = cx - ((x0 + x1) / 2) * S if anchor_x is None else anchor_x
    return X, Y
