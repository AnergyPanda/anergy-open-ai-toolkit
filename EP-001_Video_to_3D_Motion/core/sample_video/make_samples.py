"""Draws the two sample videos of the Anergy Open AI Toolkit. (c) 2026 Anergy Academy, MIT License.

Everything is made by this file: the performer, the exercises, the room and the ball. No photo, recording, real person,
music or third-party model is used, so the videos may be published.
Run: python make_samples.py <output folder>      Needs: numpy, moderngl, ffmpeg
"""
import math, subprocess, sys
from pathlib import Path
import moderngl, numpy as np

W, H, FPS = 720, 1280, 30
V = lambda *a: np.array(a, float)
unit = lambda v: v / (np.linalg.norm(v) + 1e-9)
SKIN, HAIR, SHIRT, PANTS, SHOE, SOLE = (.80, .58, .46), (.13, .09, .07), (.09, .48, .26), (.17, .21, .33), (.93, .93, .90), (.95, .78, .2)

VS = """#version 330
in vec3 p; in vec3 n; in vec3 c; uniform mat4 M; out vec3 N; out vec3 C; out vec3 P;
void main(){ N=n; C=c; P=p; gl_Position=M*vec4(p,1); }"""
FS = """#version 330
in vec3 N; in vec3 C; in vec3 P; out vec4 o; uniform vec3 eye; uniform vec3 foot; uniform float plain;
void main(){ vec3 n=normalize(N), l=normalize(vec3(.45,.9,.65)), v=normalize(eye-P); vec3 c=C;
 if(plain>.5){ if(P.y<.002){ vec2 q=abs(fract(P.xz/vec2(.18,1.4)+vec2(0,floor(P.x/.18)*.37))-.5); c*=.93+.07*smoothstep(.0,.03,.5-max(q.x,q.y)); c*=1.-.5*exp(-dot(P.xz-foot.xz,P.xz-foot.xz)*foot.y); } }
 float d=max(dot(n,l),0.), s=pow(max(dot(n,normalize(l+v)),0.),28.)*.10;
 o=vec4(pow(c*(.50+.55*d+.12*max(dot(n,v),0.))+s*(1.-plain),vec3(.92)),1); }"""


def blob(a, b, ra, rb, colour, squash=1.0, side=None, k=28, rows=12):
    """A rounded tapered limb from a to b. squash flattens it from front to back."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    y = unit(b - a); x = unit(np.cross(y, V(0, 0, 1)) if side is None else side - y * (side @ y))
    if np.linalg.norm(np.cross(y, V(0, 0, 1))) < 1e-3 and side is None: x = V(1, 0, 0)
    z = np.cross(x, y); L = np.linalg.norm(b - a)
    t = np.linspace(-math.pi / 2, 0, rows); h = np.r_[np.sin(t) * ra, L + np.sin(-t[::-1]) * rb]; r = np.r_[np.cos(t) * ra, np.cos(t[::-1]) * rb]
    ang = np.linspace(0, 2 * math.pi, k + 1)
    p = a + h[:, None, None] * y + r[:, None, None] * (np.cos(ang)[None, :, None] * x + squash * np.sin(ang)[None, :, None] * z)
    n = np.cross(np.gradient(p, axis=1), np.gradient(p, axis=0)); c = (a + b) / 2
    n = n / (np.linalg.norm(n, axis=2, keepdims=True) + 1e-9)
    mid = a + np.clip(h, 0, L)[:, None, None] * y; n *= np.sign((n * (p - mid)).sum(2, keepdims=True) + 1e-12)
    q = np.arange((len(h) - 1) * (k + 1)).reshape(-1, k + 1)[:, :-1].ravel(); tri = np.c_[q, q + 1, q + k + 1, q + 1, q + k + 2, q + k + 1].reshape(-1, 3)
    return np.c_[p.reshape(-1, 3), n.reshape(-1, 3), np.tile(colour, (p.shape[0] * p.shape[1], 1))][tri.ravel()]


def quad(a, b, c, d, n, colour): return np.array([[*p, *n, *colour] for p in (a, b, c, a, c, d)], float)


def bend(a, target, l1, l2, pole):
    """Where the elbow or knee goes, so that both parts keep their length."""
    d = target - a; L = min(np.linalg.norm(d), (l1 + l2) * .995); u = unit(d); end = a + u * L
    x = (l1 * l1 - l2 * l2 + L * L) / (2 * L); s = unit(pole - u * (pole @ u))
    return a + u * x + s * math.sqrt(max(l1 * l1 - x * x, 0)), end


# The exercises. time: (body x, body height, turn in degrees, lean, left hand, right hand, left foot, right foot)
# Hands are measured from the shoulders, feet from the floor. Written by hand, not captured from anyone.
REST = dict(x=0, y=.93, turn=0, lean=0, lh=(.16, -.52, .06), rh=(-.16, -.52, .06), lf=(.14, 0, 0), rf=(-.14, 0, 0))
KEYS = [(0, {}), (.6, {}), (1.4, dict(lh=(.54, .02, .08), rh=(-.54, .02, .08))), (2.1, dict(lh=(.20, .52, .06), rh=(-.20, .52, .06))), (2.9, {}),
        (3.7, dict(y=.66, lean=.16, lh=(.08, -.05, .52), rh=(-.08, -.05, .52), lf=(.24, 0, .04), rf=(-.24, 0, .04))), (4.5, {}),
        (5.2, dict(x=.16, y=.83, lh=(.50, .14, .1), rh=(-.26, -.30, .22), lf=(.46, 0, .02))), (5.9, {}),
        (6.6, dict(x=-.16, y=.83, rh=(-.50, .14, .1), lh=(.26, -.30, .22), rf=(-.46, 0, .02))), (7.3, {}),
        (7.9, dict(turn=20, rh=(-.34, .34, .18), lf=(.14, .34, .22))), (8.5, {}), (9.1, dict(turn=-20, lh=(.34, .34, .18), rf=(-.14, .34, .22))), (9.7, {}), (10, {})]


def pose(t):
    i = max(j for j, (k, _) in enumerate(KEYS) if k <= t); j = min(i + 1, len(KEYS) - 1)
    f = 0 if i == j else (t - KEYS[i][0]) / (KEYS[j][0] - KEYS[i][0]); f = f * f * (3 - 2 * f)
    a, b = {**REST, **KEYS[i][1]}, {**REST, **KEYS[j][1]}
    return {k: np.asarray(a[k], float) * (1 - f) + np.asarray(b[k], float) * f for k in REST}


def performer(t):
    q = pose(t); a = math.radians(float(q["turn"])); R = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
    breath = .004 * math.sin(t * 2.2); hip = V(float(q["x"]), float(q["y"]), 0); up = R @ unit(V(0, 1, float(q["lean"]))); side = R @ V(1, 0, 0); front = np.cross(side, up)
    chest = hip + up * (.36 + breath); neck = hip + up * .50; head = neck + up * .155 + front * .015
    o = [blob(hip + up * .02, hip + up * .10, .150, .135, PANTS, .74, side), blob(hip + up * .13, chest, .132, .165, SHIRT, .66, side), blob(chest + up * .02, chest + up * .07, .158, .105, SHIRT, .62, side),
         blob(neck - up * .03, neck + up * .06, .052, .050, SKIN), blob(head - up * .035, head + up * .035, .078, .092, SKIN, 1.08, side),
         blob(head + up * .045 - front * .018, head + up * .062 - front * .018, .099, .096, HAIR, 1.05, side), blob(head - front * .045 - up * .02, head - front * .04 + up * .04, .078, .085, HAIR, .8, side),
         blob(head + front * .093 - up * .012, head + front * .104 - up * .022, .011, .014, SKIN)]
    for s in (1, -1):
        eye = head + side * s * .033 + front * .088 + up * .016
        o += [blob(eye - side * .006, eye + side * .006, .0078, .0078, (.96, .96, .95), .5), blob(eye + front * .004, eye + front * .006, .0065, .0065, (.08, .06, .05), .6),
              blob(eye + up * .022 - side * .014, eye + up * .023 + side * .014, .0045, .0045, HAIR), blob(head + side * s * .083 - up * .01, head + side * s * .085 + up * .02, .013, .015, SKIN)]
    mouth = head + front * .088 - up * .045; o.append(blob(mouth - side * .018, mouth + side * .018, .0055, .0055, (.62, .30, .27)))
    for s, hk, fk in ((1, "lh", "lf"), (-1, "rh", "rf")):
        sh = chest + up * .055 + side * s * .185; el, wr = bend(sh, sh + R @ q[hk], .285, .255, R @ V(s * .5, -.6, -.6)); d = unit(wr - el)
        o += [blob(sh, sh + (el - sh) * .55, .062, .054, SHIRT), blob(sh + (el - sh) * .5, el, .044, .038, SKIN), blob(el, wr, .038, .027, SKIN), blob(wr + d * .03, wr + d * .105, .036, .026, SKIN, .5), blob(wr + d * .03, wr + d * .07 + side * -s * .035 + front * .01, .016, .012, SKIN)]
        hj = hip + side * s * .088; ft = R @ q[fk] + V(0, .085, 0); kn, an = bend(hj, ft, .425, .425, R @ V(s * .12, 0, 1)); toe = R @ V(s * .12, 0, 1)
        o += [blob(hj, kn, .088, .060, PANTS), blob(kn, an, .058, .044, PANTS), blob(an - V(0, .035, 0) - toe * .03, an - V(0, .045, 0) + toe * .13, .046, .038, SHOE, 1), blob(an - V(0, .070, 0) - toe * .03, an - V(0, .070, 0) + toe * .135, .040, .036, SOLE, 1)]
    return o, V(hip[0], 5.0, .02)


def ball(t):
    """A striped ball rolls in, bounces across the room and comes back. One continuous shot."""
    u = t / 8; x = -.72 + 1.44 * (u * 2 if u < .5 else 2 - u * 2); r = .17; b = (t * 1.15) % 1; y = r + .62 * 4 * b * (1 - b) * (.55 + .45 * math.cos(u * 2 * math.pi) ** 2)
    c = V(x, y, .25 * math.sin(t)); a = -x / r * .55; ax, ay = V(math.cos(a), math.sin(a), 0), V(-math.sin(a), math.cos(a), 0)
    m = blob(c - ay * 1e-4, c + ay * 1e-4, r, r, (.95, .42, .12), 1, ax, 48, 24); rel = (m[:, :3] - c) @ ay
    m[np.abs(rel) < .045, 6:9] = (.98, .96, .90); m[np.abs(rel) < .018, 6:9] = (.12, .30, .62)
    box = [blob(V(.62, .02, -.75), V(.62, .30, -.75), .13, .15, (.36, .55, .45)), blob(V(.62, .34, -.75), V(.62, .74, -.75), .06, .20, (.20, .50, .28))]
    return [m, *box], V(x, 9.0 / (1 + 2 * y), .02)


def render(scene, seconds, path, eye, look, zoom):
    ctx = moderngl.create_standalone_context(); ctx.enable(moderngl.DEPTH_TEST)
    ms = ctx.framebuffer([ctx.renderbuffer((W, H), samples=8)], ctx.depth_renderbuffer((W, H), samples=8)); out = ctx.simple_framebuffer((W, H))
    prog = ctx.program(vertex_shader=VS, fragment_shader=FS); buf = ctx.buffer(reserve=60_000_000); vao = ctx.vertex_array(prog, [(buf, "3f 3f 3f", "p", "n", "c")])
    f = unit(look - eye); s = unit(np.cross(f, V(0, 1, 0))); u = np.cross(s, f); n, r = .1, 30.; view = np.eye(4); view[:3, :3] = [s, u, -f]; view[:3, 3] = -view[:3, :3] @ eye
    proj = np.zeros((4, 4)); proj[0, 0] = zoom * H / W; proj[1, 1] = zoom; proj[2, 2] = (r + n) / (n - r); proj[2, 3] = 2 * r * n / (n - r); proj[3, 2] = -1
    prog["M"].write((proj @ view).T.astype("f4").tobytes()); prog["eye"].value = tuple(eye)
    wall, floor = (.80, .85, .84), (.70, .58, .44)
    room = np.r_[quad((-6, 0, 6), (6, 0, 6), (6, 0, -1.6), (-6, 0, -1.6), (0, 1, 0), floor), quad((-6, 0, -1.6), (6, 0, -1.6), (6, 6, -1.6), (-6, 6, -1.6), (0, 0, 1), wall), quad((-6, .0, -1.58), (6, .0, -1.58), (6, .10, -1.58), (-6, .10, -1.58), (0, 0, 1), (.95, .95, .93))]
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", "vflip", "-c:v", "libx264", "-crf", "23", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-metadata", "copyright=(c) 2026 Anergy Academy, MIT License", str(path)], stdin=subprocess.PIPE)
    for i in range(int(seconds * FPS)):
        parts, foot = scene(i / FPS); ms.use(); ms.clear(.8, .85, .84)
        for mesh, plain in ((room, 1.), (np.vstack(parts), 0.)):
            prog["plain"].value = plain; prog["foot"].value = tuple(foot); d = mesh.astype("f4"); buf.orphan(); buf.write(d.tobytes()); vao.render(moderngl.TRIANGLES, vertices=len(d))
        ctx.copy_framebuffer(out, ms); ff.stdin.write(out.read(components=3, alignment=1))
    ff.stdin.close(); assert ff.wait() == 0; ctx.release(); print(path)


if __name__ == "__main__":
    dest = Path(sys.argv[1] if len(sys.argv) > 1 else "."); dest.mkdir(parents=True, exist_ok=True)
    render(performer, 10, dest / "sample_exercise.mp4", V(0, 1.15, 4.6), V(0, .98, 0), 2.55)
    render(ball, 8, dest / "sample_ball.mp4", V(0, 1.1, 4.2), V(0, .62, 0), 2.35)
