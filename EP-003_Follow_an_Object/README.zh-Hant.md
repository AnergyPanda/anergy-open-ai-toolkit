# 追蹤物件

繁體中文 · [简体中文](README.zh-Hans.md) · [English](README.md)

**在 Google Colab 開啟**

| | QuickStart | Tutorial |
|---|---|---|
| 繁體中文 | [![Open QuickStart in Colab, 繁體中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-003-v0.3.0/EP-003_Follow_an_Object/notebooks/Follow_an_Object_QuickStart_zh-Hant.ipynb) | [![Open Tutorial in Colab, 繁體中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-003-v0.3.0/EP-003_Follow_an_Object/notebooks/Follow_an_Object_Tutorial_zh-Hant.ipynb) |
| 简体中文 | [![Open QuickStart in Colab, 简体中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-003-v0.3.0/EP-003_Follow_an_Object/notebooks/Follow_an_Object_QuickStart_zh-Hans.ipynb) | [![Open Tutorial in Colab, 简体中文](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-003-v0.3.0/EP-003_Follow_an_Object/notebooks/Follow_an_Object_Tutorial_zh-Hans.ipynb) |
| English | [![Open QuickStart in Colab, English](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-003-v0.3.0/EP-003_Follow_an_Object/notebooks/Follow_an_Object_QuickStart_en.ipynb) | [![Open Tutorial in Colab, English](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AnergyPanda/anergy-open-ai-toolkit/blob/ep-003-v0.3.0/EP-003_Follow_an_Object/notebooks/Follow_an_Object_Tutorial_en.ipynb) |
在短片中圈出一件物件，就會得到一段跟住它的影片，以及每一格畫面的位置表。

## 使用方法

1. 開啟 QuickStart，用你自己的 Google 帳戶登入。Colab 可能提示 Notebook 並非由 Google 編寫，請選 **Run anyway**。
2. 按 **Run**。第一次會使用皮球彈跳的示範影片。
3. 用自己的影片時，把 `video_source` 改為「我的影片」，用滑鼠或手指在物件周圍畫一個方框，再按按鈕。
4. 按「下載結果」儲存 ZIP。
5. 選 **Runtime > Disconnect and delete runtime**。

## 運作原理

追蹤器（OpenCV 的 CSRT）記住方框內的顏色和邊緣，再在下一格畫面的附近尋找相同的圖案。不需要 AI 模型，也不需要 GPU。

在 Google Colab 的 CPU 上，8 秒示範影片連安裝約需 1 分鐘（2026 年 12 月 19 日）。

## 限制

- 請用一鏡到底的影片。一有剪接，工具就會跟錯。
- 物件離開畫面後再出現，工具不能認出它。
- 方框變紅並出現問號，表示請你檢查。這只是提示，不是證明。
- 我們使用付費 Colab 帳戶，在標準 CPU 電腦上測試。完全免費的帳戶尚未測試。
- 請不要用來跟蹤或監視他人。

## 課堂練習

1. 用 `positions.csv` 畫一幅高度圖。皮球彈了多少次？
2. 把方框畫得太大，結果有甚麼改變？

## 更多

- [案例包（ZIP）](https://github.com/AnergyPanda/anergy-open-ai-toolkit/releases/download/ep-003-v0.3.0/Follow_an_Object_v0.3.0.zip)
- [來源與授權（英文）](THIRD_PARTY_NOTICES.md)
