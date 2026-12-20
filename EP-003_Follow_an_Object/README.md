# Follow an object

[繁體中文](README.zh-Hant.md) · [简体中文](README.zh-Hans.md) · English

**Open in Google Colab**

| | QuickStart | Tutorial |
|---|---|---|
| 繁體中文 | [![Open QuickStart in Colab, 繁體中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-003-v0.3.0/EP-003_Follow_an_Object/notebooks/Follow_an_Object_QuickStart_zh-Hant.ipynb) | [![Open Tutorial in Colab, 繁體中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-003-v0.3.0/EP-003_Follow_an_Object/notebooks/Follow_an_Object_Tutorial_zh-Hant.ipynb) |
| 简体中文 | [![Open QuickStart in Colab, 简体中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-003-v0.3.0/EP-003_Follow_an_Object/notebooks/Follow_an_Object_QuickStart_zh-Hans.ipynb) | [![Open Tutorial in Colab, 简体中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-003-v0.3.0/EP-003_Follow_an_Object/notebooks/Follow_an_Object_Tutorial_zh-Hans.ipynb) |
| English | [![Open QuickStart in Colab, English](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-003-v0.3.0/EP-003_Follow_an_Object/notebooks/Follow_an_Object_QuickStart_en.ipynb) | [![Open Tutorial in Colab, English](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-003-v0.3.0/EP-003_Follow_an_Object/notebooks/Follow_an_Object_Tutorial_en.ipynb) |
Draw a box around one object in a short video. Get back a video that follows it, and a table with its position in every picture.

## How to use it

1. Open the QuickStart and sign in with your own Google account. Colab may warn that Google did not write the notebook. Choose **Run anyway**.
2. Press **Run**. The first run uses our sample video of a bouncing ball.
3. For your own video, set `video_source` to *My own video*. Draw a box around the object with your mouse or finger, and press the button.
4. Press **Download results** to save the ZIP.
5. Choose **Runtime > Disconnect and delete runtime**.

## How it works

The tracker (CSRT from OpenCV) remembers the colours and edges inside your box. It looks for the same pattern nearby in the next picture. It needs no AI model and no GPU.

On a Google Colab CPU, the 8-second sample took about 1 minute with installation (19 December 2026).

## Limits

- Use one uncut clip. After a cut, the tool follows the wrong thing.
- It cannot find an object again after it leaves the picture.
- A red box with a question mark means: please check. It is a hint, not proof.
- We tested with a paid Colab account on a standard CPU computer. A completely free account is not tested yet.
- Do not use it to follow or watch people.

## Try in class

1. Draw a height graph from `positions.csv`. How many times does the ball bounce?
2. Draw the box too large. What changes?

## More

- [Case Study Pack (ZIP)](https://github.com/AnergyPanda/anergy-open-ai-toolkit/releases/download/ep-003-v0.3.0/Follow_an_Object_v0.3.0.zip)
- [Sources and licences](THIRD_PARTY_NOTICES.md)
