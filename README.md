# Freshguard-AIoT# Freshguard - AIoT 智慧冰箱管理食材系統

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
  👉[https://freshguard-aiott.netlify.app]([https://freshduardfinal.netlify.app](https://freshduardfinal.netlify.app))](https://freshguard-aiott.netlify.app)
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
