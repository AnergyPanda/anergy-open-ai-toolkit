# Video to 3D motion: user guide

[繁體中文](README.zh-Hant.md) · [简体中文](README.zh-Hans.md) · English

![](teaching/pictures/three_steps.jpg)

**Open in Google Colab**

| | QuickStart | Tutorial |
|---|---|---|
| 繁體中文 | [![Open QuickStart in Colab, 繁體中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-001-v1.4.0/EP-001_Video_to_3D_Motion/notebooks/Video_to_3D_Motion_QuickStart_zh-Hant.ipynb) | [![Open Tutorial in Colab, 繁體中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-001-v1.4.0/EP-001_Video_to_3D_Motion/notebooks/Video_to_3D_Motion_Tutorial_zh-Hant.ipynb) |
| 简体中文 | [![Open QuickStart in Colab, 简体中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-001-v1.4.0/EP-001_Video_to_3D_Motion/notebooks/Video_to_3D_Motion_QuickStart_zh-Hans.ipynb) | [![Open Tutorial in Colab, 简体中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-001-v1.4.0/EP-001_Video_to_3D_Motion/notebooks/Video_to_3D_Motion_Tutorial_zh-Hans.ipynb) |
| English | [![Open QuickStart in Colab, English](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-001-v1.4.0/EP-001_Video_to_3D_Motion/notebooks/Video_to_3D_Motion_QuickStart_en.ipynb) | [![Open Tutorial in Colab, English](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-001-v1.4.0/EP-001_Video_to_3D_Motion/notebooks/Video_to_3D_Motion_Tutorial_en.ipynb) |

Version 1.4.0. The tool runs in your own Google Colab. Anergy Academy receives nothing.

## Use it

1. Open a QuickStart notebook in Google Colab with your own Google account. If you have the file only, open https://colab.research.google.com and choose **Upload notebook**.
2. Press **Run**. The first run uses our sample video and needs about 1 minute to install. Google first shows "This notebook was not authored by Google". This is normal for notebooks from GitHub. Choose **Run anyway**.
3. Press **Play** under the preview.
4. Set **video_source** to *My own video*. Run again and choose your file.
5. Press **Download results** and unpack the ZIP.
6. Choose **Runtime > Disconnect and delete runtime**.

## Settings

| Setting | Meaning | Start value |
|---|---|---|
| video_source | Our sample, or your own video | Sample |
| start_second | Where to begin in your video | 0 |
| seconds | How much to use, 2 to 10 | 10 |
| keep_original_audio | Keep the sound | On |
| show_body_points | Draw the body points on the original | Off |
| processing_mode | Auto, CPU Mode or GPU Mode | Auto |
| copy_to_my_drive | Also save to your own Google Drive. Google asks for permission | Off |

**For GPU Mode,** first choose **Runtime > Change runtime type > T4 GPU**. Free GPU time is limited. On a paid Colab plan it uses compute units faster.

## What you get

| File | Use |
|---|---|
| `motion.mp4` | Original on the left, 3D figure on the right, with sound |
| `motion_3d_viewer.html` | Open in a browser, also without internet. Drag to turn the figure |
| `quality_notes.json` | Details for advanced users |
| `licences/` | Licence texts |

The 3D viewer contains your original video and sound. Share it only if you may share them.

## Limits

- One person, whole body, not more than 4 metres away, no cuts, up to 10 seconds.
- Depth is an estimate. Hidden or fast parts can be wrong. The notes name the moments.
- Fingers and face are not captured.
- Not for surveillance, identifying people, medical use or exact measurement.
- Tested with Chrome, Edge and Firefox on Windows. Safari and iPhone were not tested.

## Problems

| Problem | Fix |
|---|---|
| Nothing happens after Run | Press Run again |
| *No backends available* | Wait a few minutes. Google has no free computer now |
| *Too many sessions* | Choose **Manage sessions** and end the old one |
| No clear person was found | Whole body, good light, one person |
| No sound | Press **Sound on**. Check that your file has sound |
| Download does nothing | Open the folder icon on the left. The ZIP is in `mov2rig-tool/jobs` |

## More

- [Case Study Pack (ZIP)](https://github.com/AnergyPanda/anergy-open-ai-toolkit/releases/download/ep-001-v1.4.0/Video_to_3D_Motion_v1.4.0.zip)
- [Beginner lesson](teaching/lessons/1_Beginner_Lesson.en.md)
- [Technical guide](teaching/lessons/2_Technical_Guide.en.md)
- [Teacher guide](teaching/lessons/3_Teacher_Guide.en.md)
- [Version history](VERSION_HISTORY.md)
- [Sources and licences](THIRD_PARTY_NOTICES.md)
