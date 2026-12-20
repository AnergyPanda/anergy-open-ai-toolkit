"""Anergy Open AI Toolkit: runs MOV2RIG's own capture, then our faster picture and viewer steps. (c) 2026 Anergy Academy, MIT License.

MOV2RIG finds the body and solves the motion, unchanged. This file only replaces how the result is drawn:
- The smooth background is drawn at half size, and only the box around the figure is drawn in full, with four samples for each pixel. MOV2RIG drew everything at double size.
- The original video and the figure are placed side by side and encoded once, with the original sound.
Runs inside the Python 3.12 workspace. The same steps run on a CPU or a GPU, so both give the same motion.
"""
import argparse, json, os, shutil, subprocess as sp, sys, time
from argparse import Namespace
from fractions import Fraction
from pathlib import Path
HOME = Path(os.environ["MOV2RIG_HOME"]); sys.path.insert(0, str(HOME / "scripts"))
import numpy as np

TIMES = {}


def timed(name, fn, *a, **k):
    print("STAGE", name, flush=True); t = time.time(); r = fn(*a, **k)
    TIMES[name] = round(TIMES.get(name, 0) + time.time() - t, 2); return r


def use_threads(n):
    """MOV2RIG reads the body model with one thread. The result is the same with more."""
    import ai_edge_litert.interpreter as lite
    base = lite.Interpreter
    lite.Interpreter = lambda *a, **k: base(*a, **{**k, "num_threads": n})


def copy_clip(source):
    """Our clip already has the size and speed MOV2RIG wants, so its picture is copied instead of being encoded a second time."""
    def run(cmd, **k):
        if "-vf" in cmd and "libx264" in cmd:
            skip = ("-vf", "-c:v", "-preset", "-threads", "-crf", "-pix_fmt"); keep = []; i = 0
            while i < len(cmd):
                if cmd[i] in skip: i += 2
                else: keep.append(cmd[i]); i += 1
            cmd = keep[:-1] + ["-c:v", "copy", keep[-1]]
        return sp.run(cmd, **k)
    source.sp = Namespace(run=run, check_output=sp.check_output)


# ---------- the picture ----------
def swap(text, old, new):
    assert text.count(old) == 1, old   # MOV2RIG is a fixed version, so each place exists exactly once
    return text.replace(old, new)


def render(job, out, height, encoder, reference):
    import cv2, native
    keep = sys.argv; sys.argv = ["native", str(job), "--out", str(out), "--ss", "1", "--blink", "--width", "720"]
    native.configure(); sys.argv = keep
    m = native.m; figure = native.W / native.H; whole = m["width"] / m["height"] + figure
    H = min(height, int(1920 / whole)) // 2 * 2
    native.H, native.W = H, round(H * figure / 2) * 2
    W, frames = native.W, native.T
    stage = native.shader("stage.frag")
    back = swap(stage, "if(z<.9999){", "if(false){")
    # Each pixel of the figure keeps four samples, so edges are smooth, but its colour is worked out once.
    front = swap(stage, "uniform sampler2D scene,", "uniform sampler2D back;\nuniform sampler2DMS scene,")
    front = swap(front, "float zd=linearize(texture(depthbuf,t).r);", "float zd=linearize(texelFetch(depthbuf,ivec2(clamp(t,0.,.9999)*resolution),0).r);")
    start = front.index(" float z=texture(depthbuf,uv).r;"); end = front.index(" vec3 outcol=tonemap(col);")
    front = front[:start] + """ ivec2 at=ivec2(gl_FragCoord.xy);
 vec4 src=vec4(0.),nrm=vec4(0.);float z=1.;
 for(int k=0;k<4;k++){src+=texelFetch(scene,at,k);nrm+=texelFetch(normals,at,k);z=min(z,texelFetch(depthbuf,at,k).r);}
 vec3 behind=texture(back,uv).rgb;float cover=nrm.a*.25;
 if(cover==0.){color=vec4(behind,1.);return;}
 src/=nrm.a;
 float occ=occlusion(linearize(z),nrm.xyz/nrm.a*2.-1.,ray);
 vec3 col=src.rgb*mix(vec3(pow(occ,1.6),pow(occ,1.48),pow(occ,1.3)),vec3(1.),src.a*.97);
""" + front[end:]
    front = swap(front, "color=vec4(outcol+grain*.0038,1.);", "color=vec4(mix(behind,outcol+grain*.0038,cover),1.);")
    s = native.Studio(W, H); g = s.g
    hdr, normals, depth = g.texture((W, H), 4, samples=4, dtype="f2"), g.texture((W, H), 4, samples=4), g.depth_texture((W, H), samples=4)
    scene = g.framebuffer([hdr, normals], depth)

    def values(prog, pairs):
        for k, v in pairs.items():
            if k in prog:
                prog[k].write(v) if isinstance(v, bytes) else prog.__setitem__(k, v)
    bw, bh = W // 2, H // 2   # the background has no fine detail
    both = {"scene": 1, "depthbuf": 2, "normals": 3, "pitch": -1.0, "count": 1, "swatches": np.zeros(4, "i4").tobytes(), "proj": native.mat(native.P), "view": native.mat(native.V), "cam": tuple(native.posCam)}
    fprog, bprog = (g.program(vertex_shader=native.shader("screen.vert"), fragment_shader=f) for f in (front, back))
    values(fprog, {**both, "back": 4, "resolution": (W, H)}); values(bprog, {**both, "resolution": (bw, bh)})
    plate = g.texture((bw, bh), 3); plate.filter = (g.LINEAR, g.LINEAR); plate.repeat_x = plate.repeat_y = False
    bfbo, bscreen, fscreen = g.framebuffer([plate]), g.vertex_array(bprog, []), g.vertex_array(fprog, [])
    shape = native.robot.create(native.ids[0])[0]; link = shape[:, 12].astype(int)
    corners = np.c_[shape[:, :3], np.ones(len(shape))].astype("f4"); PV = (native.P @ native.V).T.astype("f4")

    def box(i):
        """The smallest part of the picture that holds the whole figure, on whole output pixels."""
        c = np.einsum("ni,nij->nj", corners, s.pose[0][i][link]) @ PV; xy = (c[:, :2] / c[:, 3:] + 1) / 2 * [W, H]
        lo = (xy.min(0) - 2).astype(int).clip(0, [W - 2, H - 2]); hi = np.ceil(xy.max(0) + 2).astype(int).clip(lo + 2, [W, H])
        return [int(v) for v in (*lo, *(hi - lo))]

    def picture(i):
        x, y, w, h = box(i); area = (x, y, w, h)
        for k, b in s.ss.items():
            v = np.zeros((bprog[k].array_length if k in bprog else 0, 3), "f4")
            if len(v):
                v[:b.shape[1]] = b[i]; bprog[k].write(v)
        g.disable(g.DEPTH_TEST); g.scissor = None; bfbo.use(); bscreen.render(g.TRIANGLES, vertices=3)
        im = np.frombuffer(bfbo.read(components=3, alignment=1), np.uint8).reshape(bh, bw, 3); im = cv2.resize(im, (W, H), interpolation=cv2.INTER_LINEAR)
        g.enable(g.DEPTH_TEST); scene.scissor = None; scene.use(); scene.clear(0, 0, 0, 0, depth=1); scene.scissor = area   # a processor clears the whole buffer faster than a part
        s.shadow.use(); s.shadow.clear(depth=1)
        move = np.eye(4); move[:3, 3] = [0, 0.83, 0] - s.ss["anchor"][i, 0]
        light = native.mat(np.frombuffer(s.LS[0], dtype="f").reshape(4, 4).T @ move)
        s.sh["vp"].write(light); s.sh["bones"].write(s.pose[0][i]); s.silhouette[0].render()
        scene.use(); ch = s.ch; ch["bones"].write(s.pose[0][i])
        values(ch, {"face": native.face(i, 0), "tint": native.eyeLight[native.ids[0]], "lightspace": light})
        g.enable(g.CULL_FACE); s.sdepth.use(0); s.model[0].render(); g.disable(g.CULL_FACE)   # the inside of the figure is never seen
        g.disable(g.DEPTH_TEST); s.out.scissor = area; s.out.use(); hdr.use(1); depth.use(2); normals.use(3); plate.use(4)
        fscreen.render(g.TRIANGLES, vertices=3)
        im[y:y + h, x:x + w] = np.frombuffer(s.out.read(viewport=area, components=3, alignment=1), np.uint8).reshape(h, w, 3)
        return im[::-1]

    def output(stream, smaller):
        """The finished video, and a lighter copy of the original for the 3D viewer."""
        video = ["-c:v", "h264_nvenc", "-preset", "p5", "-rc", "vbr", "-cq", str(24 + smaller), "-b:v", "0", "-maxrate", "20M", "-bufsize", "20M"] if encoder == "gpu" else ["-c:v", "libx264", "-preset", "veryfast", "-crf", str(18 + smaller)]
        return ["-map", stream, "-map", "1:a:0?", "-map_metadata", "-1", *video, "-profile:v", "high", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart"]

    mix = f"[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1[r];[1:v]split[a][light];[a]scale=-2:{H},setsar=1,format=yuv420p[s];[s][r]hstack=shortest=1[v]"
    cmd = ["ffmpeg", "-v", "error", "-y", "-nostdin", "-f", "rawvideo", "-pixel_format", "rgb24", "-video_size", f"{W}x{H}", "-framerate", m["rate"], "-i", "pipe:0", "-i", str(job / (reference + ".mp4")),
           "-filter_complex", mix, *output("[v]", 0), "-color_primaries", "bt709", "-colorspace", "bt709", "-color_trc", "bt709", str(out), *output("[light]", 5), str(job / "light.mp4")]
    p = sp.Popen(cmd, stdin=sp.PIPE); draw = 0
    try:
        for i in range(frames):
            t = time.time(); im = np.ascontiguousarray(picture(i)); draw += time.time() - t
            p.stdin.write(memoryview(im))
    finally:
        p.stdin.close(); code = p.wait()
    if code:
        raise RuntimeError("Encoding failed")
    TIMES["picture only"] = round(draw, 2)
    from source import probe
    st = probe(out)["streams"]
    assert int(st[0]["nb_frames"]) == frames, "Missing frames"
    if m["audio"]:
        assert abs(float(st[0]["duration"]) - float(st[1]["duration"])) < 0.05, "Sound and picture differ in length"
    return g.info["GL_RENDERER"]


# ---------- the 3D viewer ----------
ZH = {"Play": "播放", "Pause": "暫停", "Sound off": "關閉聲音", "Sound on": "開啟聲音", "Reset view": "重設視角", "Previous moment": "上一個要檢查的位置", "Next moment": "下一個要檢查的位置", "Frame": "格", "Seen clearly": "看得清楚",
      "estimated": "估算：", "not seen": "看不到：", "please check": "請檢查：", "fast turn": "轉動很快", "person not found": "找不到人", "Drag to turn  ·  Scroll to zoom": "拖動可以轉動  ·  滾動可以縮放", "Loading motion…": "正在載入動作…", "Original and 3D motion": "原片和 3D 動作",
      "Green: seen clearly. Amber: hidden for a moment, so estimated. Red: please check.": "綠色：看得清楚。橙色：短暫看不到，所以是估算。紅色：請檢查。",
      "nose": "鼻", "left": "左", "right": "右", "shoulder": "肩", "elbow": "手肘", "wrist": "手腕", "hip": "臀部", "knee": "膝", "ankle": "腳踝", "heel": "腳跟", "toe": "腳尖", "little finger": "尾指", "index": "食指", "thumb": "拇指"}


def viewer_assets(folder, lang):
    """MOV2RIG's viewer with a sound button, plain words and, on a wide screen, both pictures side by side."""
    shutil.copytree(HOME / "assets", folder, dirs_exist_ok=True)
    words = ZH if lang == "zh" else {}; tr = lambda t: words.get(t, t)
    js = (folder / "viewer.js").read_text("utf-8")
    state = {"interpolated": "estimated", "missing": "not seen", "review": "please check", "rotation": "fast turn", "detection gap": "person not found"}
    js = "const TR=" + json.dumps({**words, **{k: tr(v) for k, v in state.items()}}, ensure_ascii=False) + ",tr=s=>TR[s]||s,part=s=>TR.nose?s.split(/ (.+)/).filter(Boolean).map(tr).join(''):s;\n" + js
    js = swap(js, "button.textContent='Play'", "button.textContent=tr('Play')"); js = swap(js, "button.textContent='Pause'", "button.textContent=tr('Pause')")
    js = swap(js, ".add(joints[k])", ".add(part(joints[k]))"); js = swap(js, "state+' '+[...labels]", "tr(state)+' '+[...labels]"); js = swap(js, "bar.title=state+", "bar.title=tr(state)+")
    js = swap(js, "'Pose '+sourceLabel(review.pose)+' · Rig '+sourceLabel(review.rig)+' · '+(words.join(' / ')||'Observed')", "words.join(' / ')||tr('Seen clearly')")
    js = swap(js, "'Drag to orbit  ·  Scroll to zoom  ·  Seek by frame'", "tr('Drag to turn  ·  Scroll to zoom')")
    js = swap(js, "actors.map(a=>a.name).join('  ·  ')+'     /     '+(Math.round(rate*100)/100)+' FPS'", "tr('Original and 3D motion')")
    js = swap(js, "(data.mime==='video/mp4'?.405:.73)", "(data.mime==='video/mp4'&&innerWidth<=760?.405:.7)")
    js = swap(js, " get('home').onclick=home;", " get('home').onclick=home;\n const mute=get('mute');mute.hidden=!data.sound||!media;mute.onclick=()=>{media.muted=!media.muted;mute.textContent=tr(media.muted?'Sound on':'Sound off')};")
    (folder / "viewer.js").write_text(js, "utf-8")
    h = (folder / "viewer.html").read_text("utf-8")
    for old in ("Play", "Reset view"):
        h = swap(h, f">{old}</button>", f">{tr(old)}</button>" + (f'<button id="mute" hidden>{tr("Sound off")}</button>' if old == "Play" else ""))
    h = swap(h, "Previous issue", tr("Previous moment")); h = swap(h, "Next issue", tr("Next moment")); h = swap(h, "<label>Frame ", f"<label>{tr('Frame')} ")
    h = swap(h, "Green observed or accepted · Blue edited or protected · Amber interpolated · Red needs review · Violet fallback. Visibility is a model signal.", tr("Green: seen clearly. Amber: hidden for a moment, so estimated. Red: please check."))
    h = swap(h, "Loading motion…", tr("Loading motion…")); h = swap(h, '<html lang="en">', '<html lang="zh">' if lang == "zh" else '<html lang="en">')
    h = swap(h, "</style>", "button,select{min-height:44px}#track{display:none}@media(min-width:761px){main{display:grid;grid-template-columns:auto minmax(0,1fr);align-items:center}header,footer,#qa,#notice{grid-column:1/-1}#media video{height:70dvh;max-height:none;width:auto;max-width:48vw}#stage{height:70dvh;display:grid;align-items:center}}\n</style>")
    (folder / "viewer.html").write_text(h, "utf-8")
    return folder


# ---------- what a person should check ----------
PARTS = {"head": (0,), "shoulders": (11, 12), "left arm": (13, 15), "right arm": (14, 16), "hips": (23, 24), "left leg": (25, 27), "right leg": (26, 28)}


def moments(masks, rate, shortest=1):
    """Frames to [start, end] seconds. Moments less than a quarter second apart are joined."""
    rows = []
    for a, b in sorted(masks):
        if b - a + 1 < shortest: continue
        if rows and a - rows[-1][1] <= rate / 4: rows[-1][1] = max(rows[-1][1], b)
        else: rows.append([a, b])
    return [[round(a / rate, 1), round(max(b + 1, a + rate / 10) / rate, 1)] for a, b in rows]


def notes(job, report):
    """MOV2RIG's warnings as facts: which part, when. The notebook turns them into words in the reader's language."""
    from capture import spans
    from constraints import BONES, SIDES, clearance
    rate = float(Fraction(report["rate"])); rows = []; text = " ".join(report["warnings"]); known = 0
    for name, t in report["tracks"].items():
        if "unresolved landmark interval" in text:
            known += 1
            for part, joints in PARTS.items():
                when = moments([s for k in joints for s in t["review"].get(str(k), [])], rate, rate * 0.15)
                if when: rows.append({"kind": "hidden", "part": part, "when": when})
        if "extended detection gap" in text:
            known += 1; rows.append({"kind": "lost", "when": moments(report["detection"]["tracks"][name]["missed_intervals"], rate, rate * 0.28)})
        if "needs a physical check" in text:
            known += 1; after = t["rig"]["after"]
            with np.load(job / (name + ".npz")) as d: keys = {k: d[k] for k in BONES}
            for part, s in (("left arm", "1"), ("right arm", "-1")):
                hit = np.any([clearance(keys, keys[b + s][:, :3])[0] > 0.035 for b in ("fore", "hand")], axis=0)
                if hit.any(): rows.append({"kind": "touch", "part": part, "when": moments(spans(hit), rate)})
            if after["flip_frames"]: rows.append({"kind": "spin", "when": moments(t["angular_alerts"], rate)})
            if after["floor_mm"] > 8: rows.append({"kind": "floor"})
            if after["length_range_mm"] > 1: rows.append({"kind": "other"})
    if len(report["warnings"]) > known: rows.append({"kind": "other"})
    return rows


def main():
    p = argparse.ArgumentParser(); p.add_argument("clip", type=Path); p.add_argument("job", type=Path); p.add_argument("--web", type=Path, required=True)
    p.add_argument("--height", type=int, default=1080); p.add_argument("--encoder", choices=("cpu", "gpu"), default="cpu"); p.add_argument("--points", action="store_true"); p.add_argument("--lang", default="en")
    a = p.parse_args(); use_threads(max(1, min(4, os.cpu_count() or 1)))
    import run, detect, capture, quality, source, overlay, build, viewer
    copy_clip(source)
    for mod, fn, name in ((source, "run", "read video"), (detect, "detect", "find person"), (capture, "run", "body points"), (quality, "motion", "solve motion")):
        setattr(mod, fn, (lambda f, n: lambda *x, **k: timed(n, f, *x, **k))(getattr(mod, fn), name))
    sys.argv = ["run", str(a.clip), str(a.job), "--count", "1", "--formation", "--retry", "--format", "both"]
    args = run.options(); report = run.process(args); job = a.job
    if report.get("regressions"): raise SystemExit("The motion was rejected.")
    out = job / "output"; out.mkdir(); m = source.load(job); ref = "overlay" if a.points else "source"
    if a.points: timed("draw body points", overlay.run, job)
    renderer = timed("draw video", render, job, out / "motion.mp4", a.height, a.encoder, ref)

    def view():
        names = list(report["tracks"])
        for i, n in enumerate(names): build.build(job, n, i, m)
        viewer.assets = viewer_assets(job / "viewer", a.lang); dump = json.dumps
        viewer.json = Namespace(**{k: getattr(json, k) for k in ("loads", "load")}, dumps=lambda d, **k: dump({**d, "sound": m["audio"]} if "actors" in d else d, **k))
        big, light, encoded = (job / (ref + ".mp4")).read_bytes(), (job / "light.mp4").read_bytes(), viewer.encoded
        viewer.encoded = lambda b: encoded(light if b == big else b)
        viewer.main(Namespace(job=job, actors=[job / (n + ".glb") for n in names], out=out / "motion.html", formation=True, web=a.web, compare=ref, mute=False))
    timed("3D viewer", view)
    report["toolkit_notes"] = notes(job, report); report["toolkit_run"] = {"renderer": renderer, "encoder": a.encoder, "sound": m["audio"], "seconds": TIMES}
    (out / "qa.json").write_text(json.dumps(report, indent=2, allow_nan=False)); print("RUN", json.dumps(report["toolkit_run"]), flush=True)


if __name__ == "__main__":
    main()
