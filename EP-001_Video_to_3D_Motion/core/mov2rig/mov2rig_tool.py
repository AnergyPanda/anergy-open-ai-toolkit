"""Anergy Open AI Toolkit: video to 3D motion, powered by MOV2RIG. (c) 2026 Anergy Academy, MIT License.

One core used by both notebooks (Tutorial and QuickStart). Standard library only.
MOV2RIG itself is downloaded from its author at a fixed version and is not changed.
"""
import importlib.util, json, os, shutil, subprocess, sys, threading, time, zipfile
from pathlib import Path

VERSION = "1.4.0"
REPO, COMMIT = "https://github.com/dextune/mov2rig.git", "5cd7514"
PACKAGES = ["numpy==2.5.5", "scipy==1.18.1", "opencv-python-headless==5.1.0.95", "ai-edge-litert==2.4.1", "moderngl==5.13.0"]
MEDIAPIPE = "mediapipe==0.10.21"
WEB = ["three@0.173.0", "esbuild@0.25.0"]
MAX_SECONDS, TIME_LIMIT = 10, 25 * 60
HERE = Path(__file__).resolve().parent
WINDOWS = os.name == "nt"


class ToolError(Exception):
    """A problem the user can act on. The message says what to do."""


def _run(cmd, **kw):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)
    if r.returncode:
        raise ToolError(f"This step failed: {' '.join(str(c) for c in cmd[:4])}\n{(r.stderr or r.stdout)[-1200:]}")
    return r.stdout


def check_environment(root="."):
    """Read the machine. Starts nothing and costs nothing beyond the runtime already open."""
    gpu = None
    if shutil.which("nvidia-smi"):
        r = subprocess.run(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"], capture_output=True, text=True)
        gpu = r.stdout.strip() or None
    ram = None
    try:
        ram = round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 2**30, 1)
    except (AttributeError, ValueError, OSError):
        pass
    return {"python": sys.version.split()[0], "cpu_count": os.cpu_count(), "ram_gb": ram, "gpu": gpu or "none (this tool does not need one)", "gpu_ready": bool(gpu),
            "disk_free_gb": round(shutil.disk_usage(root).free / 2**30, 1),
            "missing_programs": [p for p in ("git", "ffmpeg", "ffprobe", "node", "npm") if not shutil.which(p)]}


def _python(root):
    return root / ".venv" / ("Scripts/python.exe" if WINDOWS else "bin/python")


def install(root="/content/mov2rig-tool", log=print):
    """Install once per runtime. Running it again only repairs what is missing."""
    root = Path(root); root.mkdir(parents=True, exist_ok=True)
    missing = check_environment(root)["missing_programs"]
    log("1/5  Graphics library")
    if not WINDOWS and not Path("/usr/share/glvnd/egl_vendor.d/50_mesa.json").exists():
        _run(["apt-get", "-qq", "update"])
        _run(["apt-get", "-qq", "install", "-y", "libegl1", "libgl1", "libegl-mesa0", "libgl1-mesa-dri", *(["ffmpeg"] if "ffmpeg" in missing else [])])
    missing = check_environment(root)["missing_programs"]
    if missing:
        raise ToolError("Missing programs: " + ", ".join(missing) + ". In Colab, choose Runtime > Disconnect and delete runtime, then run again.")
    py = _python(root)
    log("2/5  Python 3.12 workspace")
    if not py.exists():
        if not importlib.util.find_spec("uv"):
            _run([sys.executable, "-m", "pip", "install", "-q", "uv"])
        shutil.rmtree(root / ".venv", ignore_errors=True)
        _run([sys.executable, "-m", "uv", "venv", "--python", "3.12", "--seed", root / ".venv"])
    log("3/5  Motion libraries"); _run([py, "-m", "pip", "install", "-q", "--disable-pip-version-check", *PACKAGES])
    src = root / "mov2rig"
    log("4/5  MOV2RIG " + COMMIT)
    if not (src / "scripts/run.py").exists():
        shutil.rmtree(src, ignore_errors=True)
        _run(["git", "clone", "-q", REPO, src]); _run(["git", "-C", src, "checkout", "-q", COMMIT])
    if not list((root / "deps").glob("mediapipe-*.whl")):
        _run([py, "-m", "pip", "download", "-q", "--only-binary=:all:", "--no-deps", "--dest", root / "deps", MEDIAPIPE])
    log("5/5  3D viewer")
    if not (root / "web/node_modules/three").exists():
        _run([shutil.which("npm"), "install", "--prefix", root / "web", "--ignore-scripts", "--no-audit", "--no-fund", *WEB])
    log("Ready.")
    return root


def video_info(path):
    path = Path(path)
    if not path.is_file():
        raise ToolError(f"No video found at {path}. Upload a video first.")
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=codec_name,width,height,r_frame_rate:format=duration", "-of", "json", str(path)], capture_output=True, text=True)
    d = json.loads(r.stdout or "{}")
    if r.returncode or not d.get("streams"):
        raise ToolError(f"{path.name} is not a video this tool can read. Use an MP4 or MOV file.")
    s = d["streams"][0]
    if float(d.get("format", {}).get("duration", 0)) < 1:
        raise ToolError(f"{path.name} is a picture or is shorter than one second. Upload a video of at least one second.")
    return {"file": path.name, "width": s["width"], "height": s["height"], "codec": s["codec_name"], "seconds": round(float(d["format"]["duration"]), 2)}


def prepare_video(video, root, start=0, seconds=MAX_SECONDS, sound=True):
    """Cut a short copy: 30 pictures a second, 720 wide. Picture and sound are cut together, so they stay in step. The original file is not changed."""
    info = video_info(video)
    seconds = min(float(seconds), MAX_SECONDS)
    if seconds < 1 or start < 0 or start + 1 > info["seconds"]:
        raise ToolError(f"Choose a start inside the video. It is {info['seconds']} seconds long.")
    out = Path(root) / "clip.mp4"
    def cut(audio):
        _run(["ffmpeg", "-y", "-v", "error", "-ss", start, "-i", video, "-t", seconds, "-map", "0:v:0", "-vf", "fps=30:start_time=0,scale=720:-2,setsar=1", *audio, "-c:v", "libx264", "-preset", "veryfast", "-crf", "8", "-pix_fmt", "yuv420p", out])
    if sound and has_sound(video):
        try:
            cut(["-map", "0:a:0", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"])
            if has_sound(out):
                return out
        except ToolError:
            pass   # a sound format this computer cannot read: continue without sound
    cut(["-an"])
    return out


def has_sound(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=codec_name", "-of", "csv=p=0", str(path)], capture_output=True, text=True)
    return bool(r.stdout.strip())


MESA = Path("/usr/share/glvnd/egl_vendor.d/50_mesa.json")


def _graphics(root, gpu):
    """Linux can hold two graphics drivers. This names the one to use: the GPU maker's, or Mesa on the processor."""
    if WINDOWS:
        return {}
    nvidia = Path(root) / "nvidia_egl.json"
    if gpu:
        nvidia.write_text(json.dumps({"file_format_version": "1.0.0", "ICD": {"library_path": "libEGL_nvidia.so.0"}}))
    return {"__EGL_VENDOR_LIBRARY_FILENAMES": str(nvidia if gpu else MESA)}


def choose_mode(root, wanted="auto"):
    """auto, cpu or gpu. The GPU is used only after a short real test: it must draw a picture. Video encoding on the GPU is tested separately."""
    root = Path(root); mode = {"mode": "cpu", "encoder": "cpu", "gpu_name": None}
    if wanted == "cpu" or not check_environment(root)["gpu_ready"]:
        return mode
    test = "import moderngl; c=moderngl.create_standalone_context(backend='egl'); t=c.texture((8,8),4); f=c.framebuffer([t]); f.clear(1,0,0,1); assert f.read()[0]==255; print(c.info['GL_RENDERER'])"
    try:
        r = subprocess.run([str(_python(root)), "-c", test], capture_output=True, text=True, timeout=60, env={**os.environ, **_graphics(root, True), "PYTHONPATH": str(HERE), "MOV2RIG_HOME": str(root / "mov2rig")})
        name = r.stdout.strip()
        if r.returncode == 0 and any(k in name.upper() for k in ("NVIDIA", "TESLA")):
            mode.update(mode="gpu", gpu_name=name.split("/")[0])
            r = subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=s=640x360:d=0.2", "-pix_fmt", "yuv420p", "-c:v", "h264_nvenc", "-preset", "p5", "-f", "null", "-"], capture_output=True, timeout=60)
            mode["encoder"] = "gpu" if r.returncode == 0 else "cpu"
    except subprocess.TimeoutExpired:
        pass
    return mode


STAGES = {"read video": "Reading the video", "find person": "Finding the body in each frame", "solve motion": "Solving the 3D motion", "draw body points": "Drawing the body points",
          "draw video": "Drawing the video", "3D viewer": "Building the 3D viewer"}


def make_motion(clip, root, mode=None, show_points=False, height=None, language="en", name=None, log=print):
    """Track the dancer, solve the motion, then write the side-by-side video (MP4) and the 3D viewer (HTML) from the same motion.
    The video is 1080 pixels high on a GPU and 810 on a processor. The motion is the same."""
    root, clip = Path(root), Path(clip)
    mode = mode or choose_mode(root)
    job = root / "jobs" / (name or time.strftime("%Y%m%d-%H%M%S"))
    if job.exists():
        raise ToolError(f"{job.name} already exists. Choose another name.")
    job.parent.mkdir(exist_ok=True)
    t0 = time.time()
    code, text = _motion(clip, root, job, mode, show_points, height, language, log)
    if code and mode["mode"] == "gpu" and (job / "qa.json").exists():   # the motion was found, so only the GPU drawing failed
        log("The GPU could not draw this video. Trying again on the processor.")
        shutil.rmtree(job); mode = {"mode": "cpu", "encoder": "cpu", "gpu_name": None}
        code, text = _motion(clip, root, job, mode, show_points, height, language, log)
    (job if job.exists() else root).joinpath("run.log").write_text(text, encoding="utf-8")
    if code == "time":
        raise ToolError("Stopped after 25 minutes to protect your free Colab time. Try a shorter clip.")
    if code:
        if "performer" in text.lower() or "mostly unobserved" in text.lower():
            raise ToolError("No clear person was found. Use a steady, full-body video with both feet visible.\n\n" + text[-700:])
        raise ToolError("The motion step failed.\n\n" + text[-1200:])
    out = job / "output"
    qa = json.loads((out / "qa.json").read_text(encoding="utf-8"))
    return {"job": job, "html": out / "motion.html", "mp4": out / "motion.mp4", "seconds": round(time.time() - t0), "status": qa["status"], "notes": qa["toolkit_notes"],
            "sound": qa["toolkit_run"]["sound"], "mode": mode, "times": qa["toolkit_run"]["seconds"]}


def _motion(clip, root, job, mode, show_points, height, language, log):
    gpu = mode["mode"] == "gpu"
    cmd = [_python(root), HERE / "anergy_run.py", clip, job, "--web", root / "web", "--height", height or (1080 if gpu else 810), "--encoder", mode["encoder"], "--lang", language] + (["--points"] if show_points else [])
    env = {**os.environ, **_graphics(root, gpu), "PYTHONUTF8": "1", "PYTHONUNBUFFERED": "1", "MOV2RIG_HOME": str(root / "mov2rig"), "ANERGY_FIGURE": "1",
           "PYTHONPATH": str(HERE), "LP_NUM_THREADS": str(min(6, os.cpu_count() or 2))}
    t0, lines = time.time(), []
    p = subprocess.Popen([str(c) for c in cmd], cwd=root, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
    timer = threading.Timer(TIME_LIMIT, p.kill); timer.start()   # also stops a step that has gone silent
    for line in p.stdout:
        lines.append(line)
        if line.startswith("STAGE ") and line[6:].strip() in STAGES:
            log(f"{round(time.time() - t0):>4}s  {STAGES[line[6:].strip()]}")
    p.wait(); timer.cancel()
    return ("time" if time.time() - t0 >= TIME_LIMIT else p.returncode), "".join(lines)


def package(result, root, save_to=None, notes=()):
    """One ZIP with the results, the quality notes and the licences. Optionally copy it to your own Drive folder."""
    job, lic = result["job"], Path(root) / "mov2rig"
    z = job / f"mov2rig_{job.name}.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
        f.write(result["mp4"], "motion.mp4"); f.write(result["html"], "motion_3d_viewer.html"); f.write(job / "output/qa.json", "quality_notes.json")
        f.write(lic / "LICENSE", "licences/MOV2RIG_LICENSE.txt"); f.write(lic / "THIRD_PARTY_NOTICES.md", "licences/MOV2RIG_THIRD_PARTY_NOTICES.md")
        f.writestr("README.txt", f"Made with Anergy Open AI Toolkit {VERSION} and MOV2RIG {COMMIT} ({REPO}).\nOpen motion_3d_viewer.html in a browser. It contains your source video and its sound, so share it only if you may share them.\n" + ("\n" + "\n".join(notes) + "\n" if notes else ""))
    if save_to:
        Path(save_to).mkdir(parents=True, exist_ok=True); shutil.copy2(z, save_to)
        if (Path(save_to) / z.name).stat().st_size != z.stat().st_size:
            raise ToolError("The copy in Drive is incomplete. Save the ZIP before you close the runtime.")
    return z
