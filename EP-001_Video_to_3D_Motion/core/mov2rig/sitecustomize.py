"""Loaded only while MOV2RIG runs: uses the Anergy Figure in place of the demo robot. MOV2RIG's own files are not edited."""
import os, sys
if os.environ.get("ANERGY_FIGURE") == "1":
    import anergy_figure
    sys.modules["robot"] = anergy_figure
if os.name == "nt":   # lets us test on Windows; Colab skips this
    import subprocess
    try:
        import moderngl
        _ctx = moderngl.create_standalone_context
        moderngl.create_standalone_context = lambda *a, **k: _ctx(*a, **{x: y for x, y in k.items() if x != "backend"})
    except ImportError:
        pass
    _init = subprocess.Popen.__init__
    def _popen(self, args, *a, **k):
        if isinstance(args, (list, tuple)) and str(args[0]).replace("\\", "/").endswith(".bin/esbuild"):
            root = os.path.dirname(os.path.dirname(str(args[0])))
            args = [os.path.join(root, "@esbuild", "win32-x64", "esbuild.exe"), *args[1:]]
        return _init(self, args, *a, **k)
    subprocess.Popen.__init__ = _popen
