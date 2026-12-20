# 视频转 3D 动作：使用指引

[繁體中文](README.zh-Hant.md) · 简体中文 · [English](README.md)

![](teaching/pictures/three_steps.jpg)

**在 Google Colab 打开**

| | QuickStart | Tutorial |
|---|---|---|
| 繁體中文 | [![Open QuickStart in Colab, 繁體中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-001-v1.4.0/EP-001_Video_to_3D_Motion/notebooks/Video_to_3D_Motion_QuickStart_zh-Hant.ipynb) | [![Open Tutorial in Colab, 繁體中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-001-v1.4.0/EP-001_Video_to_3D_Motion/notebooks/Video_to_3D_Motion_Tutorial_zh-Hant.ipynb) |
| 简体中文 | [![Open QuickStart in Colab, 简体中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-001-v1.4.0/EP-001_Video_to_3D_Motion/notebooks/Video_to_3D_Motion_QuickStart_zh-Hans.ipynb) | [![Open Tutorial in Colab, 简体中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-001-v1.4.0/EP-001_Video_to_3D_Motion/notebooks/Video_to_3D_Motion_Tutorial_zh-Hans.ipynb) |
| English | [![Open QuickStart in Colab, English](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-001-v1.4.0/EP-001_Video_to_3D_Motion/notebooks/Video_to_3D_Motion_QuickStart_en.ipynb) | [![Open Tutorial in Colab, English](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-001-v1.4.0/EP-001_Video_to_3D_Motion/notebooks/Video_to_3D_Motion_Tutorial_en.ipynb) |

版本 1.4.0。工具在你自己的 Google Colab 运行，Anergy Academy 不会收到任何数据。

## 使用方法

1. 用自己的 Google 账户，在 Google Colab 打开 QuickStart Notebook。如果你只有文件，请打开 https://colab.research.google.com ，再选 **Upload notebook**。
2. 按 **Run**。第一次使用示范视频，并需要约 1 分钟安装。Google 会先提示这个 Notebook 并非由 Google 编写，这是 GitHub Notebook 的正常提示，请选 **Run anyway**（仍要运行）。
3. 按预览下面的**“播放”**。
4. 把 **video_source** 改为*我的视频*，再运行一次，选择文件。
5. 按**“下载结果”**，然后解压缩 ZIP。
6. 选 **Runtime > Disconnect and delete runtime**。

## 设置

| 设置 | 意思 | 默认 |
|---|---|---|
| video_source | 示范视频，或者你的视频 | 示范视频 |
| start_second | 由视频第几秒开始 | 0 |
| seconds | 使用多少秒，2 至 10 | 10 |
| keep_original_audio | 保留声音 | 开 |
| show_body_points | 在原视频上画出身体位置 | 关 |
| processing_mode | 自动、CPU 模式或 GPU 模式 | 自动 |
| copy_to_my_drive | 同时保存到自己的 Google Drive，Google 会要求你批准 | 关 |

**使用 GPU 模式前，** 先选 **Runtime > Change runtime type > T4 GPU**。免费 GPU 时间有限。付费 Colab 计划用 GPU 时，compute units 会用得较快。

## 你会得到

| 文件 | 用途 |
|---|---|
| `motion.mp4` | 左边原视频，右边 3D 人偶，有声音 |
| `motion_3d_viewer.html` | 用浏览器打开，不需要网络。拖动可转动人偶 |
| `quality_notes.json` | 给进阶使用者的详细数据 |
| `licences/` | 授权文件 |

3D 查看器内含你的原视频和声音。只有在你可以分享它们时才分享。

## 限制

- 只拍一个人，拍到全身，距离不超过 4 米，没有剪接，最多 10 秒。
- 深度是估算。被遮住或动得快的部分可能出错，提示会列出时刻。
- 不会捕捉手指和表情。
- 不可用于监视、辨认他人、医疗或准确测量。
- 已在 Windows 的 Chrome、Edge 和 Firefox 测试。未测试 Safari 和 iPhone。

## 遇到问题时

| 问题 | 解决方法 |
|---|---|
| 按 Run 后没有反应 | 再按一次 Run |
| *No backends available* | 等几分钟。Google 暂时没有空闲的电脑 |
| *Too many sessions* | 选 **Manage sessions**，结束旧的会话 |
| 找不到清楚的人 | 只拍一个人，拍到全身，光线充足 |
| 没有声音 | 按“打开声音”，并确认原视频有声音 |
| 下载没有反应 | 打开左边的文件夹图标，ZIP 在 `mov2rig-tool/jobs` |

## 更多

- [案例包（ZIP）](https://github.com/AnergyPanda/anergy-open-ai-toolkit/releases/download/ep-001-v1.4.0/Video_to_3D_Motion_v1.4.0.zip)
- [入门课](teaching/lessons/1_Beginner_Lesson.zh-Hans.md)
- [技术指引](teaching/lessons/2_Technical_Guide.zh-Hans.md)
- [老师指引](teaching/lessons/3_Teacher_Guide.zh-Hans.md)
- [版本记录（英文）](VERSION_HISTORY.md)
- [来源与许可（英文）](THIRD_PARTY_NOTICES.md)
