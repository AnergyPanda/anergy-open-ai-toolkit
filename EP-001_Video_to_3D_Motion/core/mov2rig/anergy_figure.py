"""Anergy Figure: an original, plain mannequin for motion demos. (c) 2026 Anergy Academy, MIT License.

It replaces the MOV2RIG demo robot, whose artwork the MOV2RIG licence does not let others reuse.
Only the MIT-licensed mesh Builder is used from MOV2RIG. All shapes, proportions and colours here are ours.
"""
import importlib.util, os
from pathlib import Path
import numpy as np

_spec = importlib.util.spec_from_file_location("_m2r_builder", Path(os.environ["MOV2RIG_HOME"]) / "scripts" / "robot.py")
_m2r = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m2r)
mat = _m2r.mat

BODY = mat("F4F1E8", 0.55, 0.02)
JOINT = mat("19382A", 0.60, 0.02)
COLOURS = ["187B42", "F9CF36", "4E5CE5", "D9572B", "2F9FB3", "8A5BB8"]


def create(index):
    b = _m2r.Builder()
    tint = COLOURS[index % len(COLOURS)]
    top, accent = mat(tint, 0.5, 0.02), mat("F9CF36" if index % 6 != 1 else "187B42", 0.45, 0.02)
    ball = lambda at, r, c: b.orb(at, (r, r, r), c, k=28, l=20)
    b.joint("head"); b.orb((0, 0.090, 0.005), (0.102, 0.135, 0.110), BODY, k=40, l=34)
    b.can((0, 0.142, 0.005), (0.102, 0.028, 0.110), accent, k=40)          # headband shows which way the head turns
    b.orb((0, 0.080, 0.113), (0.014, 0.018, 0.014), JOINT)                 # small nose marks the front
    b.joint("neck"); b.can((0, 0.075, 0), (0.040, 0.21, 0.040), JOINT, b=0.014)
    b.joint("chest"); b.orb((0, 0.015, 0), (0.150, 0.145, 0.098), top, k=40, l=34, sq=0.85)
    b.joint("core"); b.orb((0, 0.06, 0), (0.112, 0.175, 0.082), BODY, k=32, l=28)
    b.joint("pelvis"); b.orb((0, 0.015, 0), (0.132, 0.098, 0.092), top, k=36, l=28, sq=0.85)
    for s in ("1", "-1"):
        b.joint("arm" + s); ball((0, 0, 0), 0.046, JOINT)
        b.loft((0, 0, 0), [(-0.235, 0.004, 0.004), (-0.225, 0.028, 0.028), (-0.12, 0.037, 0.037), (-0.03, 0.040, 0.040), (-0.015, 0.004, 0.004)], top)
        b.joint("fore" + s); ball((0, 0, 0), 0.034, JOINT)
        b.loft((0, 0, 0), [(-0.215, 0.004, 0.004), (-0.205, 0.021, 0.021), (-0.08, 0.032, 0.032), (-0.02, 0.028, 0.028), (-0.01, 0.004, 0.004)], BODY)
        b.joint("hand" + s); ball((0, 0, 0), 0.024, JOINT)
        b.orb((0, -0.075, 0), (0.037, 0.062, 0.020), BODY, k=24, l=20)
        b.joint("thigh" + s); ball((0, 0, 0), 0.060, JOINT)
        b.loft((0, 0, 0), [(-0.350, 0.004, 0.004), (-0.335, 0.040, 0.042), (-0.16, 0.060, 0.062), (-0.04, 0.066, 0.066), (-0.02, 0.004, 0.004)], BODY)
        b.joint("shin" + s); ball((0, 0, 0), 0.046, JOINT)
        b.loft((0, 0, 0), [(-0.320, 0.004, 0.004), (-0.308, 0.028, 0.030), (-0.10, 0.046, 0.050), (-0.03, 0.041, 0.043), (-0.015, 0.004, 0.004)], top)
        b.joint("boot" + s); ball((0, 0, 0), 0.032, JOINT)
        b.orb((0, -0.062, 0.052), (0.046, 0.040, 0.112), accent, k=28, l=20, sq=0.9)
    return np.vstack(b.verts), np.vstack(b.tris), b.bones, tint
