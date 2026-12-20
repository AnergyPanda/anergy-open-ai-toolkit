# 追踪物体

[繁體中文](README.zh-Hant.md) · 简体中文 · [English](README.md)

**在 Google Colab 打开**

| | QuickStart | Tutorial |
|---|---|---|
| 繁體中文 | [![Open QuickStart in Colab, 繁體中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-003-v0.3.0/EP-003_Follow_an_Object/notebooks/Follow_an_Object_QuickStart_zh-Hant.ipynb) | [![Open Tutorial in Colab, 繁體中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-003-v0.3.0/EP-003_Follow_an_Object/notebooks/Follow_an_Object_Tutorial_zh-Hant.ipynb) |
| 简体中文 | [![Open QuickStart in Colab, 简体中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-003-v0.3.0/EP-003_Follow_an_Object/notebooks/Follow_an_Object_QuickStart_zh-Hans.ipynb) | [![Open Tutorial in Colab, 简体中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-003-v0.3.0/EP-003_Follow_an_Object/notebooks/Follow_an_Object_Tutorial_zh-Hans.ipynb) |
| English | [![Open QuickStart in Colab, English](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-003-v0.3.0/EP-003_Follow_an_Object/notebooks/Follow_an_Object_QuickStart_en.ipynb) | [![Open Tutorial in Colab, English](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-003-v0.3.0/EP-003_Follow_an_Object/notebooks/Follow_an_Object_Tutorial_en.ipynb) |
在短视频中圈出一件物体，就会得到一段跟着它的视频，以及每一帧画面的位置表。

## 使用方法

1. 打开 QuickStart，用你自己的 Google 账户登录。Colab 可能提示 Notebook 并非由 Google 编写，请选 **Run anyway**。
2. 按 **Run**。第一次会使用皮球弹跳的示范视频。
3. 用自己的视频时，把 `video_source` 改为“我的视频”，用鼠标或手指在物体周围画一个方框，再按按钮。
4. 按“下载结果”保存 ZIP。
5. 选 **Runtime > Disconnect and delete runtime**。

## 工作原理

追踪器（OpenCV 的 CSRT）记住方框内的颜色和边缘，再在下一帧画面的附近寻找相同的图案。不需要 AI 模型，也不需要 GPU。

在 Google Colab 的 CPU 上，8 秒示范视频连安装约需 1 分钟（2026 年 12 月 19 日）。

## 限制

- 请用一镜到底的视频。一有剪辑，工具就会跟错。
- 物体离开画面后再出现，工具不能认出它。
- 方框变红并出现问号，表示请你检查。这只是提示，不是证明。
- 我们使用付费 Colab 账户，在标准 CPU 电脑上测试。完全免费的账户尚未测试。
- 请不要用来跟踪或监视他人。

## 课堂练习

1. 用 `positions.csv` 画一幅高度图。皮球弹了多少次？
2. 把方框画得太大，结果有什么改变？

## 更多

- [案例包（ZIP）](https://github.com/AnergyPanda/anergy-open-ai-toolkit/releases/download/ep-003-v0.3.0/Follow_an_Object_v0.3.0.zip)
- [来源与许可（英文）](THIRD_PARTY_NOTICES.md)
