"""Anergy Open AI Toolkit: the screens both tools share in Google Colab. (c) 2026 Anergy Academy, MIT License.

Upload, draw a box on a picture, preview, save, and messages in the reader's language.
"""
import base64, re
from pathlib import Path

LANG = "en"
# English message -> Chinese message. Groups such as (.+) are copied across.
ZH = [
    (r"Computer: (\d+) CPU cores, ([\w.]+) GB memory\. (.*)", r"電腦：\1 個處理器核心，\2 GB 記憶體。\3"),
    (r"GPU: (.+)\.", r"GPU：\1。"), (r"No GPU\.", "沒有 GPU。"),
    (r"The GPU did not pass its test, so the tool uses CPU Mode\.", "GPU 未能通過測試，所以會用 CPU 模式。"),
    (r"No GPU, and none is needed\.", "沒有 GPU，也不需要。"),
    (r"A GPU is attached but not needed\. Choose Runtime > Change runtime type > CPU\.", "已連接 GPU，但不需要。請選 Runtime > Change runtime type > CPU。"),
    (r"Step (\d) of (\d): get the video", r"第 \1 步，共 \2 步：取得影片"),
    (r"Step (\d) of (\d): install \(about one minute the first time\)", r"第 \1 步，共 \2 步：安裝（第一次約一分鐘）"),
    (r"Step (\d) of (\d): make the motion", r"第 \1 步，共 \2 步：製作動作"),
    (r"GPU Mode: (.+)\. The GPU draws the video\.", r"GPU 模式：\1。由 GPU 繪製影片。"),
    (r"CPU Mode: this works on every account\. A 10-second video takes about 1 to 2 minutes\.", "CPU 模式：所有帳戶都可以使用。10 秒的影片約需 1 至 2 分鐘。"),
    (r"No GPU is connected, so the tool uses CPU Mode\. For GPU Mode, choose Runtime > Change runtime type > T4 GPU, then run again\.", "沒有連接 GPU，所以會用 CPU 模式。想用 GPU 模式，請選 Runtime > Change runtime type > T4 GPU，然後再執行。"),
    (r"The GPU could not draw this video\. Trying again on the processor\.", "GPU 未能繪製這段影片，現在改用處理器再試。"),
    (r"This video has no sound, so the result has no sound\.", "這段影片沒有聲音，所以結果也沒有聲音。"),
    (r"The sound in this video could not be read, so the result has no sound\.", "讀不到這段影片的聲音，所以結果沒有聲音。"),
    (r"Step (\d) of (\d): mark the object", r"第 \1 步，共 \2 步：圈出物件"),
    (r"Step (\d) of (\d): follow the object", r"第 \1 步，共 \2 步：追蹤物件"),
    (r"Step (\d) of (\d): preview and save", r"第 \1 步，共 \2 步：預覽和儲存"),
    (r"1/5  Graphics library", "1/5  繪圖程式庫"), (r"2/5  Python 3\.12 workspace", "2/5  Python 3.12 工作區"),
    (r"3/5  Motion libraries", "3/5  動作程式庫"), (r"4/5  MOV2RIG (.+)", r"4/5  MOV2RIG \1"), (r"5/5  3D viewer", "5/5  3D 檢視器"),
    (r"Ready\.", "準備好了。"), (r"Installing the tracker \(about one minute\)", "正在安裝追蹤器（約一分鐘）"),
    (r"( *\d+)s  Finding the body in each frame", r"\1 秒  在每一格畫面找出身體"), (r"( *\d+)s  Solving the 3D motion", r"\1 秒  計算 3D 動作"),
    (r"( *\d+)s  Reading the video", r"\1 秒  讀取影片"), (r"( *\d+)s  Drawing the body points", r"\1 秒  繪製身體位置"),
    (r"( *\d+)s  Building the 3D viewer", r"\1 秒  製作 3D 檢視器"), (r"( *\d+)s  Drawing the video", r"\1 秒  繪製影片"),
    (r"Following the object", "正在追蹤物件"), (r"The ball in the sample is already marked\.", "示範影片的皮球已經圈好。"),
    (r"Finished in (\d+) seconds\. Press Download results to save the ZIP\. It has the video and the 3D viewer\. Open the viewer in any browser\.", r"完成，用了 \1 秒。按「下載結果」儲存 ZIP。內有影片和 3D 檢視器，用任何瀏覽器都可以開啟檢視器。"),
    (r"Finished in (\d+) seconds\. The box is in (\d+) of (\d+) frames\. Watch the video to see whether it stayed on your object, then press Download results to save the ZIP\.", r"完成，用了 \1 秒。\3 格畫面中有 \2 格有方框。請看影片，確認方框一直跟住你的物件，然後按「下載結果」儲存 ZIP。"),
    (r"Lost sight of the object in (\d+) of (\d+) frames\. Those frames have no box\.", r"\2 格畫面中有 \1 格看不到物件，這些畫面沒有方框。"),
    (r"The video seems to change scene at (.+)\. The tracker cannot follow an object across a cut\. Choose a part without one\.", r"影片似乎在 \1 轉換場景。追蹤器不能跨越剪接，請選沒有剪接的一段。"),
    (r"The box may be on the wrong thing from ([\d.]+) s \((\d+) frames\)\. It is drawn in red there\. Please check\.", r"由 \1 秒開始，方框可能跟錯了東西（\2 格）。那裏的方框是紅色，請檢查。"),
    (r"Saved a copy in your Drive: (.+)", r"已在你的 Drive 儲存副本：\1"),
    (r"Stopped: (.+)", r"已停止：\1"),
    (r"No file was uploaded\. Run this cell again and choose one video\.", "沒有上載檔案。請再執行這一格，然後選一段影片。"),
    (r"No video found at (.+)\. Upload a video first\.", r"找不到影片：\1。請先上載影片。"),
    (r"(.+) is not a video this tool can read\. Use an MP4 or MOV file\.", r"工具讀不到 \1。請用 MP4 或 MOV 影片。"),
    (r"(.+) is a picture or is shorter than one second\. Upload a video of at least one second\.", r"\1 是圖片，或者短於一秒。請上載最少一秒的影片。"),
    (r"(.+) is not a video of at least one second\. Use an MP4 or MOV file\.", r"\1 不是一秒以上的影片。請用 MP4 或 MOV 影片。"),
    (r"Choose a start inside the video\. It is ([\d.]+) seconds long\.", r"開始時間要在影片之內。影片長 \1 秒。"),
    (r"The box must be inside the picture: .+", "方框要在畫面之內：左加闊、上加高都不能超過 100，而且每邊最少是 2。"),
    (r"No box was drawn\. Run this cell again and draw a box around your object\.", "沒有畫出方框。請再執行這一格，在物件周圍畫一個方框。"),
    (r"Missing programs: (.+)\. In Colab, choose Runtime > Disconnect and delete runtime, then run again\.", r"欠缺程式：\1。請選 Runtime > Disconnect and delete runtime，然後再執行。"),
    (r"(.+) is missing\. In Colab, delete the runtime and run again\.", r"欠缺 \1。請刪除 runtime，然後再執行。"),
    (r"This step failed(.*)", r"這一步失敗\1"), (r"The motion step failed\.", "動作步驟失敗。"),
    (r"No clear person was found\. Use a steady, full-body video with both feet visible\.", "找不到清楚的人。請用鏡頭穩定、拍到全身和雙腳的影片。"),
    (r"Stopped after 25 minutes to protect your free Colab time\. Try a shorter clip\.", "已執行 25 分鐘，為節省你的 Colab 時間而停止。請用較短的影片。"),
    (r"Stopped because this step took too long\. Try a shorter clip\.", "這一步太久，已停止。請用較短的影片。"),
    (r"The copy in Drive is incomplete\. Save the ZIP before you close the runtime\.", "Drive 內的副本不完整。關閉 runtime 前請先儲存 ZIP。"),
]
WORDS = {"Download results": "下載結果", "Drag on the picture to draw a tight box around your object. Then press the button.": "在畫面上拖動，緊貼物件畫一個方框，然後按按鈕。",
         "Use this box": "使用這個方框", "Left %": "左 %", "Top %": "上 %", "Width %": "闊 %", "Height %": "高 %", "Box used:": "已使用方框："}


def text(message):
    """The message in the notebook's language. Unknown lines, such as technical details, stay as they are."""
    if LANG == "en":
        return message
    out = []
    for line in str(message).split("\n"):
        for pattern, chinese in ZH:
            m = re.fullmatch(pattern, line)
            if m:
                parts = [text(g) for g in m.groups()]
                line = re.sub(r"\\(\d)", lambda k: parts[int(k[1]) - 1], chinese); break
        out.append(line)
    return "\n".join(out)


def say(message=""):
    lines = text(message)
    if len(lines) > (70 if LANG == "en" else 34):   # one sentence per line, so nothing runs off a narrow screen
        lines = re.sub(r"(?<=[a-z\d)][.]) (?=[A-Z\d])|(?<=[。])(?=[^\n])", "\n", lines)
    print(lines, flush=True)


def word(w):
    return w if LANG == "en" else WORDS[w]


def computer(env):
    if "gpu_ready" in env:   # a tool that can use both
        return say(f"Computer: {env['cpu_count']} CPU cores, {env['ram_gb']} GB memory. " + (f"GPU: {env['gpu']}." if env["gpu_ready"] else "No GPU."))
    say(f"Computer: {env['cpu_count']} CPU cores, {env['ram_gb']} GB memory. " + ("No GPU, and none is needed." if env["gpu"].startswith("none") else "A GPU is attached but not needed. Choose Runtime > Change runtime type > CPU."))


def mode(chosen, wanted, gpu_ready):
    """Say which mode runs and why."""
    if chosen["mode"] == "gpu":
        return say(f"GPU Mode: {chosen['gpu_name']}. The GPU draws the video.")
    if wanted == "gpu" and not gpu_ready:
        say("No GPU is connected, so the tool uses CPU Mode. For GPU Mode, choose Runtime > Change runtime type > T4 GPU, then run again.")
    elif wanted != "cpu" and gpu_ready:
        say("The GPU did not pass its test, so the tool uses CPU Mode.")
    say("CPU Mode: this works on every account. A 10-second video takes about 1 to 2 minutes.")


def friendly(*errors):
    """In the Tutorial, show our own problems as one clear sentence instead of a long report."""
    def show(shell, kind, problem, trace, tb_offset=None):
        say(f"\nStopped: {problem}")
    try:
        get_ipython().set_custom_exc(errors, show)
    except NameError:
        pass


def get_video(own, sample, error):
    if not own:
        return Path(sample)
    from google.colab import files
    uploaded = files.upload()
    if not uploaded:
        raise error("No file was uploaded. Run this cell again and choose one video.")
    return Path(next(iter(uploaded))).resolve()


PICK = r"""
window.anergyPick = () => new Promise(done => {
  const root = document.createElement('div');
  root.style.cssText = 'font:16px/1.5 sans-serif;max-width:480px;color:#19382A;background:#fff;padding:12px;border-radius:8px';
  root.innerHTML = `<p style="margin:0 0 8px">__HELP__</p><div style="position:relative;display:inline-block;touch-action:none;cursor:crosshair"><img alt="" draggable="false" style="display:block;max-width:100%;max-height:440px;user-select:none" src="data:image/jpeg;base64,__IMG__"><div style="position:absolute;border:3px solid #187B42;background:rgba(249,207,54,.25);pointer-events:none;display:none"></div></div><div style="display:flex;flex-wrap:wrap;gap:8px;margin:8px 0">` +
    ['__L__', '__T__', '__W__', '__H__'].map(n => `<label style="font-size:14px">${n}<br><input type="number" min="0" max="100" style="width:64px;min-height:44px;font-size:16px;color:#19382A;background:#fff;border:1px solid #187B42;border-radius:6px;padding:0 6px"></label>`).join('') +
    `</div><button disabled style="min-height:44px;padding:0 20px;font-size:16px;font-weight:700;border:0;border-radius:8px;background:#187B42;color:#fff;opacity:.5">__USE__</button>`;
  (document.querySelector('#output-area') || document.body).appendChild(root);
  const pic = root.children[1], mark = pic.children[1], inputs = [...root.querySelectorAll('input')], button = root.querySelector('button');
  let start = null;
  const value = () => inputs.map(i => parseFloat(i.value));
  const show = () => { const [l, t, w, h] = value(), ok = l >= 0 && t >= 0 && w >= 2 && h >= 2 && l + w <= 100 && t + h <= 100;
    button.disabled = !ok; button.style.opacity = ok ? 1 : .5; if (w > 0 && h > 0) Object.assign(mark.style, {display: 'block', left: l + '%', top: t + '%', width: w + '%', height: h + '%', boxSizing: 'border-box'}); };
  const at = e => { const r = pic.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * 100, (e.clientY - r.top) / r.height * 100].map(v => Math.min(100, Math.max(0, v))); };
  const draw = e => { const p = at(e), l = Math.min(p[0], start[0]), t = Math.min(p[1], start[1]); [l, t, Math.abs(p[0] - start[0]), Math.abs(p[1] - start[1])].forEach((v, i) => inputs[i].value = Math.floor(v * 10) / 10); show(); };
  pic.addEventListener('pointerdown', e => { e.preventDefault(); start = at(e); try { pic.setPointerCapture(e.pointerId); } catch (x) {} });
  pic.addEventListener('pointermove', e => { if (start) draw(e); });
  pic.addEventListener('pointerup', e => { if (start) draw(e); start = null; });
  inputs.forEach(i => i.addEventListener('input', show));
  button.addEventListener('click', () => { const v = value(); root.innerHTML = '__USED__ ' + v.join(', '); done(v); });
});
"""


def box_script(picture):
    s = PICK
    for k, v in {"__HELP__": word("Drag on the picture to draw a tight box around your object. Then press the button."), "__USE__": word("Use this box"), "__USED__": word("Box used:"),
                 "__L__": word("Left %"), "__T__": word("Top %"), "__W__": word("Width %"), "__H__": word("Height %"), "__IMG__": base64.b64encode(Path(picture).read_bytes()).decode()}.items():
        s = s.replace(k, v)
    return s


def choose_box(picture, error):
    """Draw a box with a mouse or finger, or type the four numbers. Returns left, top, width, height in percent."""
    from google.colab import output
    box = output.eval_js(box_script(picture) + "\nwindow.anergyPick()", timeout_sec=1800)
    if not box or len(box) != 4:
        raise error("No box was drawn. Run this cell again and draw a box around your object.")
    return [float(v) for v in box]


PART = {"head": "頭部", "shoulders": "肩膊", "left arm": "左手臂", "right arm": "右手臂", "hips": "臀部", "left leg": "左腿", "right leg": "右腿"}


def check_notes(rows):
    """Quality warnings in plain words: what happened, where, and what to do."""
    if not rows:
        return []
    zh = LANG != "en"
    def when(r):
        times = [f"{a:g}–{b:g}" for a, b in r["when"][:4]]
        more = len(r["when"]) > 4
        return ("第 " + "、".join(times) + " 秒" + ("等" if more else "")) if zh else (", ".join(times) + " s" + (" and more" if more else ""))
    def parts(kind):
        return "\n".join((f"     {PART[r['part']]}：{when(r)}" if zh else f"     {r['part'].capitalize()}: {when(r)}") for r in rows if r["kind"] == kind)
    kinds = {r["kind"]: r for r in rows}
    out = ["請看看以下時刻。結果仍然可以使用。" if zh else "Please look at these moments. You can still use the result."]
    if "hidden" in kinds:
        out.append(("  •  被遮住、太快或模糊，所以工具估算了位置：\n" if zh else "  •  Hidden, too fast or blurred, so the tool estimated the position:\n") + parts("hidden"))
    if "touch" in kinds:
        out.append(("  •  人偶的手輕微碰進身體。常見於雙手貼近身體的動作：\n" if zh else "  •  The figure's hand goes slightly into its body. This is common when hands are close to the body:\n") + parts("touch"))
    if "lost" in kinds:
        out.append(("  •  找不到整個人：" if zh else "  •  The whole person was not found: ") + when(kinds["lost"]))
    if "spin" in kinds:
        out.append(("  •  有部分轉動得不自然地快：" if zh else "  •  A part turned unnaturally fast: ") + when(kinds["spin"]))
    if "floor" in kinds:
        out.append("  •  有一隻腳稍微低於地面。" if zh else "  •  A foot goes slightly below the floor.")
    if "other" in kinds:
        out.append("  •  工具對部分動作沒有把握，請從頭到尾看一次。" if zh else "  •  The tool was unsure about part of the motion. Please watch all of it once.")
    out.append("     左右是指影片中那個人的左右。想更準確，可用更多光線、較貼身的衣服，並把鏡頭放遠一點。" if zh else "     Left and right are the person's own. For a better result, use more light and closer-fitting clothes, and film from a little further away.")
    return out


def preview(path, sound=True):
    """A large preview with clear buttons for play, pause and sound. It never starts by itself."""
    from IPython.display import HTML, display
    zh = LANG != "en"; play, pause, off, on, again = ("播放", "暫停", "關閉聲音", "開啟聲音", "從頭播放") if zh else ("Play", "Pause", "Sound off", "Sound on", "Start again")
    data = base64.b64encode(Path(path).read_bytes()).decode()
    css = "min-height:44px;padding:0 20px;margin:8px 8px 0 0;border:0;border-radius:8px;font:700 16px/1.4 sans-serif;cursor:pointer;"
    display(HTML(f'<div id="anergy-view" style="max-width:1200px"><video controls playsinline preload="auto" style="display:block;width:100%;max-height:820px;background:#19382A;border-radius:8px"></video>'
                 f'<button data-b="play" style="{css}background:#187B42;color:#fff">{play}</button><button data-b="again" style="{css}background:#EDF7EF;color:#19382A">{again}</button>'
                 + (f'<button data-b="sound" style="{css}background:#EDF7EF;color:#19382A">{off}</button>' if sound else "") + '</div>'
                 f'<script>(() => {{ const root = document.getElementById("anergy-view"); root.removeAttribute("id"); const v = root.querySelector("video"), b = n => root.querySelector(`[data-b=${{n}}]`);'
                 f'const raw = atob("{data}"), u = new Uint8Array(raw.length); for (let i = 0; i < raw.length; i++) u[i] = raw.charCodeAt(i); v.src = URL.createObjectURL(new Blob([u], {{type: "video/mp4"}}));'
                 f'const show = () => {{ b("play").textContent = v.paused ? "{play}" : "{pause}"; if (b("sound")) b("sound").textContent = v.muted ? "{on}" : "{off}"; }};'
                 f'b("play").onclick = () => v.paused ? v.play() : v.pause(); b("again").onclick = () => {{ v.currentTime = 0; v.play(); }}; if (b("sound")) b("sound").onclick = () => {{ v.muted = !v.muted; }};'
                 f'["play", "pause", "ended", "volumechange"].forEach(e => v.addEventListener(e, show)); }})()</script>'))


def show_video(path):
    from IPython.display import Video, display
    display(Video(str(path), embed=True, height=480))


def save_button(zip_file):
    """A button, because many browsers block a download that starts by itself a few minutes after the last click."""
    from IPython.display import HTML, display
    data, name = base64.b64encode(Path(zip_file).read_bytes()).decode(), Path(zip_file).name
    display(HTML(f'<a id="anergy-save" download="{name}" style="display:inline-block;margin:12px 0;padding:12px 20px;border-radius:8px;background:#187B42;color:#fff;font:700 16px/1.4 sans-serif;text-decoration:none">{word("Download results")} ({Path(zip_file).stat().st_size / 1e6:.1f} MB)</a>'
                 f'<script>(() => {{ const raw = atob("{data}"), b = new Uint8Array(raw.length); for (let i = 0; i < raw.length; i++) b[i] = raw.charCodeAt(i); document.getElementById("anergy-save").href = URL.createObjectURL(new Blob([b], {{type: "application/zip"}})); }})()</script>'))


def drive_folder(wanted, folder):
    if not wanted:
        return None
    from google.colab import drive
    drive.mount("/content/drive")
    return "/content/drive/MyDrive/Anergy_Open_AI_Toolkit/" + folder
