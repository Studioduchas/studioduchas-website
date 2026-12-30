"""Pencil-style house sketches for the pricing summary table.
Simple 3D boxes, projected in perspective and drawn as slightly wobbly SVG lines.
Run on its own to write the three SVGs beside this file; build.py inlines them."""
import math, random

PAPER, SHADE, GLASS, NEW, NEWSH, INK = "#FAF8F3", "#E9E3D7", "#C9D3D2", "#A9BBBB", "#8CA3A4", "#2B2A27"

class Sketch:
    def __init__(s, eye, look, f=300, seed=4):
        s.eye, s.f, s.out, s.r, s.pts = eye, f, [], random.Random(seed), []
        d = [l - e for l, e in zip(look, eye)]; n = math.sqrt(sum(v * v for v in d)); s.d = [v / n for v in d]
        h = math.hypot(s.d[0], s.d[1]); s.right = [s.d[1] / h, -s.d[0] / h, 0]
    def p(s, q):
        # upright perspective: verticals stay vertical, as in a hand-drawn view
        v = [a - b for a, b in zip(q, s.eye)]
        h = math.hypot(s.d[0], s.d[1]); depth = (v[0] * s.d[0] + v[1] * s.d[1]) / h
        return (s.f * (v[0] * s.right[0] + v[1] * s.right[1]) / depth, -s.f * v[2] / depth)
    def line(s, a, b, w=1.1, over=2.2, op=.9):
        L = math.dist(a, b) or 1; ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L; j = lambda k: s.r.uniform(-k, k)
        o = min(over, L * .12); x1, y1, x2, y2 = a[0] - ux * o, a[1] - uy * o, b[0] + ux * o, b[1] + uy * o
        m = min(.7, L * .02)
        s.pts += [(x1, y1), (x2, y2)]
        s.out.append(f'<path d="M{x1+j(.2):.1f} {y1+j(.2):.1f}Q{(x1+x2)/2+j(m):.1f} {(y1+y2)/2+j(m):.1f} {x2+j(.2):.1f} {y2+j(.2):.1f}" stroke-width="{w}" opacity="{op}"/>')
    def poly(s, q3, fill=PAPER, w=1.1, over=2.2, double=True):
        q = [s.p(v) for v in q3]
        s.out.append(f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in q)}Z" fill="{fill}" stroke="none"/>')
        for a, b in zip(q, q[1:] + q[:1]):
            s.line(a, b, w, over)
            if double: s.line((a[0] + .5, a[1] + .4), (b[0] - .3, b[1] + .5), .5, over * 1.6, .45)
    def on(s, o, u, x0, z0, x1, z1):
        """rectangle on a wall: o origin, u horizontal unit"""
        g = lambda x, z: (o[0] + u[0] * x, o[1] + u[1] * x, o[2] + z)
        return [g(x0, z0), g(x1, z0), g(x1, z1), g(x0, z1)]
    def window(s, o, u, x0, z0, x1, z1, bars=1, transom=False):
        s.poly(s.on(o, u, x0, z0, x1, z1), GLASS, .9, .8, False)
        for i in range(1, bars + 1):
            x = x0 + (x1 - x0) * i / (bars + 1); a, _, _, b = s.on(o, u, x, z0, x, z1); s.line(s.p(a), s.p(b), .8, 0)
        if transom:
            z = z0 + (z1 - z0) * .5; a, b, _, _ = s.on(o, u, x0, z, x1, z); s.line(s.p(a), s.p(b), .7, 0)
    def hatch(s, a, b, c, d, n, w=.5, op=.4):
        """lines running a-b to d-c across a quad"""
        t = lambda p, q, k: tuple(x + (y - x) * k for x, y in zip(p, q))
        for i in range(1, n):
            k = i / n; s.line(s.p(t(a, d, k)), s.p(t(b, c, k)), w, 0, op)
    def gable(s, x0, y0, x1, y1, e, r, wall=PAPER, shade=SHADE, roof=PAPER, axis="x", slates=7):
        """gabled house, seen from the -y / +x side; axis = ridge direction"""
        if axis == "x":
            m = (y0 + y1) / 2
            s.poly([(x0, y0, 0), (x1, y0, 0), (x1, y0, e), (x0, y0, e)], wall)
            s.poly([(x1, y0, 0), (x1, y1, 0), (x1, y1, e), (x1, m, r), (x1, y0, e)], shade)
            q = [(x0 - .2, y0 - .25, e - .1), (x1 + .2, y0 - .25, e - .1), (x1 + .2, m, r), (x0 - .2, m, r)]
        else:
            m = (x0 + x1) / 2
            s.poly([(x1, y0, 0), (x1, y1, 0), (x1, y1, e), (x1, y0, e)], shade)
            q = [(x1 + .2, y0 - .2, e - .1), (x1 + .2, y1, e - .1), (m, y1, r), (m, y0 - .2, r)]
            s.poly([(x0, y0, 0), (x1, y0, 0), (x1, y0, e), (m, y0, r), (x0, y0, e)], wall)
        s.poly(q, roof); s.hatch(*q, slates)
    def chimney(s, x, y, z0, z1):
        a = .45
        s.poly([(x - a, y - a, z0), (x + a, y - a, z0), (x + a, y - a, z1), (x - a, y - a, z1)], PAPER, 1, 1)
        s.poly([(x + a, y - a, z0), (x + a, y + a, z0), (x + a, y + a, z1), (x + a, y - a, z1)], SHADE, 1, 1)
    def ground(s, a, b):
        s.line(s.p(a), s.p(b), 1, 0, .7)
    def bush(s, x, y, size):
        c = s.p((x, y, size * .55)); k = abs(s.p((x, y, size))[1] - s.p((x, y, 0))[1]) / 2
        n = 9; q = []
        for i in range(n):
            t = 2 * math.pi * i / n; rr = k * s.r.uniform(.85, 1.1); q.append((c[0] + 1.15 * rr * math.cos(t), c[1] + rr * math.sin(t)))
        d = f"M{q[0][0]:.1f} {q[0][1]:.1f}" + "".join(f"A{k*.45:.1f} {k*.45:.1f} 0 0 1 {x:.1f} {y:.1f}" for x, y in q[1:] + q[:1])
        s.out.append(f'<path d="{d}Z" fill="{SHADE}" stroke-width=".8" opacity=".85"/>')
        for i in range(4): s.line((c[0] - k * .5 + i * k * .3, c[1] + k * .6), (c[0] - k * .2 + i * k * .3, c[1]), .5, 0, .5)
    def svg(s, W=240, H=150):
        xs, ys = zip(*s.pts); k = min((W - 8) / (max(xs) - min(xs)), (H - 8) / (max(ys) - min(ys)))
        tx = W / 2 - k * (max(xs) + min(xs)) / 2; ty = H - 4 - k * max(ys)
        return (f'<svg viewBox="0 0 {W} {H}" aria-hidden="true" focusable="false"><g transform="translate({tx:.1f} {ty:.1f}) scale({k:.3f})" '
                f'fill="none" stroke="{INK}" stroke-linecap="round" stroke-linejoin="round">{"".join(s.out)}</g></svg>')

X, Y = (1, 0), (0, 1)

def existing(s):
    s.ground((-3, 0, 0), (13, 0, 0)); s.bush(-1.6, 1, 1.9)
    s.chimney(1, 3.5, 6.6, 8.7)
    s.gable(0, 0, 9, 7, 5, 7.7)

def single():
    s = Sketch((17, -19, 4.2), (4, 1, 3)); existing(s)
    for x in (.8, 3.8, 6.8): s.window((0, 0, 0), X, x, 3.1, x + 1.3, 4.4)
    s.window((9, 0, 0), Y, 3, 3.1, 4.1, 4.4)
    y = -3.6
    s.poly([(8.2, y, 0), (8.2, 0, 0), (8.2, 0, 2.8), (8.2, y, 2.8)], NEWSH)
    s.poly([(1.4, y, 0), (8.2, y, 0), (8.2, y, 2.8), (1.4, y, 2.8)], NEW)
    s.window((1.4, y, 0), X, .7, .05, 6.1, 2.25, 3)
    s.poly([(1.2, y - .2, 2.7), (8.4, y - .2, 2.7), (8.4, y - .2, 3.05), (1.2, y - .2, 3.05)], NEW, 1, 1.5)
    s.poly([(8.4, y - .2, 2.7), (8.4, 0, 2.7), (8.4, 0, 3.05), (8.4, y - .2, 3.05)], NEWSH, 1, 1.5)
    s.ground((-2, y, 0), (11, y, 0)); s.bush(9.6, -2.2, 1.1)
    return s.svg()

def double():
    s = Sketch((17, -19, 4.2), (4, 1, 3), seed=9); existing(s)
    s.window((0, 0, 0), X, .8, 3.1, 2.1, 4.4); s.window((0, 0, 0), X, .8, .9, 2.1, 2.2)
    s.window((9, 0, 0), Y, 3, 3.1, 4.1, 4.4)
    y = -4
    s.gable(3.2, y, 8.2, 2.6, 4.9, 6.9, NEW, NEWSH, PAPER, "y", 6)
    s.window((3.2, y, 0), X, .7, .05, 4.3, 2.2, 2); s.window((3.2, y, 0), X, 1.3, 3.0, 3.7, 4.5, 1)
    s.window((8.2, y, 0), Y, 1.2, 3.2, 2.3, 4.4, 0)
    s.ground((-2, y, 0), (11, y, 0)); s.bush(9.7, -2.4, 1.1)
    return s.svg()

def house():
    s = Sketch((20, -21, 3.6), (5, 1, 2.6), seed=6)
    s.ground((-6, .6, 0), (13, .6, 0)); s.bush(-5.4, 2, 2.4)
    s.gable(-4, .6, 4.5, 5.8, 2.7, 5.1, NEW, NEWSH, PAPER, "x", 6)
    s.window((-4, .6, 0), X, .9, .9, 2.7, 2.1); s.window((-4, .6, 0), X, 3.6, .05, 4.6, 2.1, 0); s.window((-4, .6, 0), X, 5.5, .9, 7, 2.1)
    s.gable(4.5, -3, 10.5, 8, 3.7, 7.2, NEW, NEWSH, PAPER, "y", 8)
    s.window((4.5, -3, 0), X, .9, .05, 5.1, 2.4, 3); s.window((4.5, -3, 0), X, 1.7, 3.1, 4.3, 4.8, 1)
    s.window((10.5, -3, 0), Y, 1.4, .9, 3.2, 2.3); s.window((10.5, -3, 0), Y, 5, .05, 6.1, 2.3, 0); s.window((10.5, -3, 0), Y, 7.6, .9, 9.4, 2.3)
    s.ground((-4, -3, 0), (13, -3, 0)); s.bush(12, -1.6, 1)
    return s.svg()

SKETCHES = {"ext1": single, "ext2": double, "newhome": house}
if __name__ == "__main__":
    import sys
    print('<body style="background:#F2EEE6;display:flex;gap:40px;padding:30px">' + "".join(f'<div style="width:340px">{f()}</div>' for f in SKETCHES.values()))
