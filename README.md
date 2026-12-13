# Freshguard - AIoT 智慧冰箱管理食材系統

## 課程與學生資訊
* **課號與課程名稱**：[BA5077 AIoT產品發展與實作]
* **學號與姓名**：[113401509林沛潁]
* **指導老師**：[陳炫碩、劉書銘]

---

## 作品說明
本專案開發一套結合虛擬 IoT 溫度監控、食材保存期限追蹤與生成式 AI 料理推薦的智慧冰箱管理網頁系統（Freshguard），協助使用者即時掌握冷藏狀態、優先消耗即將到期食材，減少食物浪費。

### 系統架構說明（無金鑰安全設計）
為遵守公開程式碼庫的資訊安全規範（不在程式碼中寫入任何 API Key），本系統採用「雙模式推薦架構」：
1. **離線演示模式（預設）**：無需外部金鑰即可展示食譜生成介面與流程。
2. **即時生成式 AI 模式（BYOK 自行帶入金鑰）**：使用者可於網頁介面自行輸入個人 API Key（僅暫存於本機瀏覽器 `localStorage`，絕不上傳至公開 Repository），即可即時連線雲端 AI 模型針對任意食材組合生成客製化食譜。

---

## 執行方式
* **線上展示網址（無需安裝，點擊即可操作）**：
  👉[https://freshduardfinal.netlify.app](https://freshduardfinal.netlify.app)
* **本機執行方式**：
  1. 下載本 Repository 中的 `index.html`。
  2. 使用任一瀏覽器（Chrome、Safari、Edge）雙擊開啟即可執行。

---

## 成果證據
* **系統實際運作畫面**：
  ![系統運作畫面](demo.png)

---

## 與課程內容的關聯
本專案實際應用課堂所學之生成式 AI 應用與提示詞設計（Prompt Engineering），將非結構化的冰箱食材清單轉化為結構化的食譜建議；同時結合 AIoT 感測器數據監控概念與前端資料持久化儲存設計，完成從專題構想到實際部署上線的完整 AI 應用開發流程。

---

## 期末專案更新：Raspberry Pi 與 AI 食材辨識

本專案於期末進一步整合 Raspberry Pi 5、實體攝影機及 YOLO11n 物件辨識模型，將原本手動輸入食材名稱與數量的方式，改為 AI 自動拍照辨識。

### 新增功能

- 網頁遠端控制 Raspberry Pi 攝影機拍照。
- YOLO 自動辨識食材名稱及數量。
- Flask API 即時回傳辨識結果。
- 使用者設定保存日期後，即可新增至冰箱庫存。
- 保留原有溫度監控、到期提醒及料理推薦功能。

### 系統架構

FreshGuard 網頁 → HTTP API → Raspberry Pi → 攝影機拍照 → YOLO11n 辨識 → JSON 資料回傳 → 食材庫存管理

### 程式檔案說明

| 檔案 | 功能 |
|---|---|
| index.html | 智慧冰箱管理網頁 |
| api.py | 攝影機控制及 AI 辨識服務 |
| detect_food.py | YOLO 食材辨識測試 |
| run_web.py | 本機網頁伺服器及 API 轉接 |
| requirements.txt | Python 基本套件需求 |

### 硬體整合版執行方式

電腦與 Raspberry Pi 必須連接至相同且可互相通訊的區域網路。

在 Raspberry Pi 安裝 Picamera2，並於可使用系統套件的 Python 虛擬環境中安裝 requirements.txt 所列套件，準備 YOLO11n 模型權重 yolo11n.pt。

在 Raspberry Pi 終端機執行：

```bash
cd ~/FreshGuard
source venv/bin/activate
python api.py
```

確認 run_web.py 中的 Raspberry Pi IP 位址正確後，在 Mac 的專案資料夾中執行：

```bash
python3 run_web.py
```

使用瀏覽器開啟：

http://127.0.0.1:8000/index.html

### 實際測試成果

使用兩顆蘋果進行實體攝影機拍照測試，成功透過 YOLO11n 辨識食材名稱與數量，並將辨識結果回傳至 FreshGuard 網頁。

API 回傳結果：

```json
{
  "foods": [
    {"name": "蘋果", "quantity": 2}
  ],
  "success": true
}
```

### 與課程內容的關聯

本專案實際整合人工智慧、物聯網、邊緣運算、影像辨識、API 通訊及網頁介面設計，完成從硬體影像擷取、AI 模型推論到使用者介面呈現的完整 AIoT 產品原型。

### 目前系統限制

- 食材辨識種類受到預訓練模型限制。
- 保存日期仍需由使用者設定。
- 溫度監控目前使用模擬資料。
- 實體拍照辨識需要 Raspberry Pi 與攝影機。
- 原有 Netlify 線上展示版與本機硬體整合版為不同版本，線上展示版無法直接控制本機攝影機。

- ## 專案完成度與實作驗證

本專案已完成 Raspberry Pi 5、攝影機、YOLO11n 食材辨識模型、Flask API 與 FreshGuard 前端網頁之整合。

實際測試中，系統可透過攝影機拍攝食材，辨識食材名稱與數量，並將結果以 JSON 格式回傳至網頁。測試兩顆蘋果時，系統成功辨識並於前端顯示「蘋果 × 2」。

目前已完成的主要功能包含：

| 功能 | 狀態 |
|---|---|
| Raspberry Pi 攝影機拍照 | 完成 |
| YOLO 食材名稱辨識 | 完成 |
| 食材數量辨識 | 完成 |
| Flask API 資料回傳 | 完成 |
| 網頁新增食材 | 完成 |
| 到期日期管理 | 完成 |
| 模擬溫度監控 | 完成 |
| AI 料理推薦 | 完成 |

- ## 實體硬體與 AI 辨識成果

### 1. Raspberry Pi 硬體架構

使用 Raspberry Pi 5 搭配攝影機，進行實體食材影像擷取，並透過 YOLO 模型辨識食材種類及數量。

![實體硬體架構](hardware.jpeg)

### 2. YOLO AI 食材辨識結果

實際使用攝影機拍攝食材，成功辨識出兩顆蘋果，驗證 AI 物件辨識功能。

![YOLO 辨識結果](food_result.PNG)

### 3. AIoT 網頁與硬體整合成果

透過 Flask API 串接 Raspberry Pi 與前端網頁，使用者可在網頁上觸發拍照辨識，取得食材名稱及數量，並設定保存日期後加入冰箱管理清單。

<img width="1160" height="560" alt=" ai_demo" src="https://github.com/user-attachments/assets/daf3e2b6-131a-4ae5-8966-049facdbb90f" />


## 系統完整執行畫面與溫度變化

以下為 FreshGuard 系統完整網頁執行畫面。系統中的模擬溫度資料每 5 秒更新一次，用來展示 IoT 溫度監控與異常警示功能。

### 第一次截圖
<img width="2360" height="1656" alt="    temperature_before jpeg：第一次截圖" src="https://github.com/user-attachments/assets/4bd42b4e-b06a-4f0a-8165-2b7b47f160ef" />


### 5 秒後截圖
<img width="2366" height="1322" alt="    temperature_after_5s jpeg：約 5 秒後截圖" src="https://github.com/user-attachments/assets/cfefa8e9-779e-425a-8ac3-34e9315f4867" />


