# 影片轉 3D 動作：使用指引

繁體中文 · [简体中文](README.zh-Hans.md) · [English](README.md)

![](teaching/pictures/three_steps.jpg)

**在 Google Colab 開啟**

| | QuickStart | Tutorial |
|---|---|---|
| 繁體中文 | [![Open QuickStart in Colab, 繁體中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-001-v1.4.0/EP-001_Video_to_3D_Motion/notebooks/Video_to_3D_Motion_QuickStart_zh-Hant.ipynb) | [![Open Tutorial in Colab, 繁體中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-001-v1.4.0/EP-001_Video_to_3D_Motion/notebooks/Video_to_3D_Motion_Tutorial_zh-Hant.ipynb) |
| 简体中文 | [![Open QuickStart in Colab, 简体中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-001-v1.4.0/EP-001_Video_to_3D_Motion/notebooks/Video_to_3D_Motion_QuickStart_zh-Hans.ipynb) | [![Open Tutorial in Colab, 简体中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-001-v1.4.0/EP-001_Video_to_3D_Motion/notebooks/Video_to_3D_Motion_Tutorial_zh-Hans.ipynb) |
| English | [![Open QuickStart in Colab, English](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-001-v1.4.0/EP-001_Video_to_3D_Motion/notebooks/Video_to_3D_Motion_QuickStart_en.ipynb) | [![Open Tutorial in Colab, English](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-001-v1.4.0/EP-001_Video_to_3D_Motion/notebooks/Video_to_3D_Motion_Tutorial_en.ipynb) |

版本 1.4.0。工具在你自己的 Google Colab 執行，Anergy Academy 不會收到任何資料。

## 使用方法

1. 用自己的 Google 帳戶，在 Google Colab 開啟 QuickStart Notebook。如果你只有檔案，請開啟 https://colab.research.google.com ，再選 **Upload notebook**。
2. 按 **Run**。第一次使用示範影片，並需要約 1 分鐘安裝。Google 會先提示這個 Notebook 並非由 Google 編寫，這是 GitHub Notebook 的正常提示，請選 **Run anyway**（仍要執行）。
3. 按預覽下面的**「播放」**。
4. 把 **video_source** 改為*我的影片*，再執行一次，選擇檔案。
5. 按**「下載結果」**，然後解壓縮 ZIP。
6. 選 **Runtime > Disconnect and delete runtime**。

## 設定

| 設定 | 意思 | 預設 |
|---|---|---|
| video_source | 示範影片，或者你的影片 | 示範影片 |
| start_second | 由影片第幾秒開始 | 0 |
| seconds | 使用多少秒，2 至 10 | 10 |
| keep_original_audio | 保留聲音 | 開 |
| show_body_points | 在原片上畫出身體位置 | 關 |
| processing_mode | 自動、CPU 模式或 GPU 模式 | 自動 |
| copy_to_my_drive | 同時儲存到自己的 Google Drive，Google 會要求你批准 | 關 |

**使用 GPU 模式前，** 先選 **Runtime > Change runtime type > T4 GPU**。免費 GPU 時間有限。付費 Colab 計劃用 GPU 時，compute units 會用得較快。

## 你會得到

| 檔案 | 用途 |
|---|---|
| `motion.mp4` | 左邊原片，右邊 3D 人偶，有聲音 |
| `motion_3d_viewer.html` | 用瀏覽器打開，不需要網絡。拖動可轉動人偶 |
| `quality_notes.json` | 給進階使用者的詳細資料 |
| `licences/` | 授權文件 |

3D 檢視器內含你的原片和聲音。只有在你可以分享它們時才分享。

## 限制

- 只拍一個人，拍到全身，距離不超過 4 米，沒有剪接，最多 10 秒。
- 深度是估算。被遮住或動得快的部分可能出錯，提示會列出時刻。
- 不會捕捉手指和表情。
- 不可用於監視、辨認他人、醫療或準確量度。
- 已在 Windows 的 Chrome、Edge 和 Firefox 測試。未測試 Safari 和 iPhone。

## 遇到問題時

| 問題 | 解決方法 |
|---|---|
| 按 Run 後沒有反應 | 再按一次 Run |
| *No backends available* | 等幾分鐘。Google 暫時沒有空閒的電腦 |
| *Too many sessions* | 選 **Manage sessions**，結束舊的工作階段 |
| 找不到清楚的人 | 只拍一個人，拍到全身，光線充足 |
| 沒有聲音 | 按「開啟聲音」，並確認原片有聲音 |
| 下載沒有反應 | 打開左邊的資料夾圖示，ZIP 在 `mov2rig-tool/jobs` |

## 更多

- [案例包（ZIP）](https://github.com/AnergyPanda/anergy-open-ai-toolkit/releases/download/ep-001-v1.4.0/Video_to_3D_Motion_v1.4.0.zip)
- [入門課](teaching/lessons/1_Beginner_Lesson.zh-Hant.md)
- [技術指引](teaching/lessons/2_Technical_Guide.zh-Hant.md)
- [導師指引](teaching/lessons/3_Teacher_Guide.zh-Hant.md)
- [版本紀錄（英文）](VERSION_HISTORY.md)
- [來源與授權（英文）](THIRD_PARTY_NOTICES.md)
