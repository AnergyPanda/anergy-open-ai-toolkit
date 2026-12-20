# Video to 3D motion: technical guide

For learners who can read simple Python. Read it beside the Tutorial notebook. Tool version 1.4.0, MOV2RIG `5cd7514`.

## The whole process

| Step | Program | Input | Output | Runs on |
|---|---|---|---|---|
| Prepare | FFmpeg | Your video | 30 pictures a second, 720 wide, sound at 48 kHz | CPU |
| Detect | MediaPipe person detector | Pictures | Where the person is | CPU |
| Landmarks | MediaPipe Pose, full model | The area around the person | 33 points with a confidence value | CPU |
| Solve | MOV2RIG | Points over time | Position and rotation of each body part | CPU |
| Draw | moderngl (OpenGL) | Motion and the figure | Pictures | CPU or GPU |
| Save | FFmpeg, H.264 | Pictures, original video, sound | `motion.mp4` | CPU or GPU |
| View | three.js | Motion and a light copy of the video | `motion_3d_viewer.html` | Your browser |

Open `mov2rig_tool.py` and find `prepare_video`, `choose_mode`, `make_motion` and `package`. Each one is a step in the Tutorial.

## 1. Pose estimation

The model gives each landmark an x and y position, an estimated depth and a visibility value. Visibility shows how sure the model is. It is not proof that the point is right.

One camera cannot measure depth. A hand moving towards the camera and a hand getting shorter look almost the same. The depth value is therefore an estimate.

## 2. From landmarks to skeleton

Landmarks are positions. A skeleton needs **rotations**. The solver:

1. takes the hips as the centre of the body and builds axes from hips, shoulders and spine,
2. keeps every bone at one length,
3. finds elbows and knees from the two ends of the limb (two-bone inverse kinematics),
4. finds when a foot is on the floor and reduces sliding,
5. fills short gaps between good pictures and marks them as estimated.

Rotations are stored as **quaternions**, four numbers that avoid the sudden jumps of ordinary angles.

## 3. From skeleton to 3D figure

Our figure is made of rigid parts: head, chest, upper arm, forearm and so on. Each part takes the position and rotation of one body part, picture by picture. Nothing about the person's face or clothes is copied.

## 4. CPU and GPU

The same 10-second sample on the same Colab T4 computer, without installation:

| Step | CPU Mode | GPU Mode |
|---|---|---|
| Read the video | 4.9 s | 5.5 s |
| Find the person and 33 points | 8.9 s | 9.5 s |
| Solve the motion | 0.2 s | 0.2 s |
| Draw and save the video | 37.7 s | 7.9 s |
| 3D viewer | 0.4 s | 0.4 s |
| **Total** | **57.5 s** | **29.2 s** |

The total is slightly longer than the sum, because starting the programs also takes time. CPU Mode draws 810 pixels high and GPU Mode 1080, so the GPU also does more work.

The biggest gain is in the slowest step. This is the first rule of making software faster: measure first.

`choose_mode` does not trust the name of the GPU. It draws one small test picture first. If that fails, the tool uses the CPU.

## 5. Sound and picture together

- One FFmpeg command cuts sound and picture with the same start and length.
- The picture rate is fixed at 30, so picture *n* belongs to time *n* / 30.
- The finished video copies the prepared sound without encoding it again.
- The tool stops with an error if sound and picture differ by more than 0.05 seconds.

We tested this with a flash and a beep at the same moment, in 11 different cases. The largest difference was 17 ms, half a picture.

## 6. Quality notes

| Note | Meaning | What to do |
|---|---|---|
| Hidden, too fast or blurred | The model was unsure, so the position was estimated | Compare both sides at that second. Film with more light |
| The hand goes into the body | The figure's body is wider than yours, or depth is slightly wrong | Usually acceptable. Film with arms further away |
| The whole person was not found | Nobody was detected for a moment | Film the whole body, without cuts |

`quality_notes.json` in the result holds the full data.

## 7. Technical exercises

1. Run the Tutorial in CPU Mode and GPU Mode. Put both time tables side by side. Which step changed most?
2. Set `show_points=True` and `False`. How many seconds does drawing the points cost?
3. Film the same move from the front and the side. Count the notes. Explain the difference.
4. Open `quality_notes.json`. Find one estimated moment and look at it in the 3D viewer.
5. Set `start=2.5`. Check that a clap in your video still matches the sound. Which lines in `prepare_video` make this work?
6. Discussion: why does the tool mark uncertain moments instead of hiding them?

## Further reading

- MOV2RIG: https://github.com/dextune/mov2rig
- MediaPipe: https://github.com/google-ai-edge/mediapipe
- three.js: https://threejs.org
