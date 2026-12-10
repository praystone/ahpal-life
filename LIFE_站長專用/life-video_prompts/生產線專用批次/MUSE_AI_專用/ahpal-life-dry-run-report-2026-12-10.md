# ahpal-life 倉庫唯讀乾跑報告

- 日期：2026-12-10（週四）21:45（台北時間）
- 倉庫：praystone/ahpal-life（HEAD `9f9771b3`）
- 方式：全程唯讀，只看不動，倉庫零更動
- 目的：小黑上線第一天，先把倉庫結構、檔案與現況摸熟

## 一、倉庫總覽

- README.md 只有三行：雅寶生活智慧網，三大模組——臥室與廚房收納整理、居家清潔、盆栽綠化。
- 根目錄：README.md、index.html、sitemap.xml、yt_probe_map.json、data／、guides／、scripts／、src／、LIFE_站長專用／。
- 提交共 7 筆，皆由 praystone 提交，2026-12-09 建立；最新一筆是 2026-12-10 13:42「Update: Lenovo」（git-manager 同步提交）。13:42 之後沒有新提交。

## 二、各目錄檔案清單

- **data／**（1 檔）：life_wisdom.json（22,041 bytes）。
- **guides／**（9 篇指南詳解頁）：life-01、02、03、31、32、33、61、62、63（各約 7,869–8,106 bytes）。
- **scripts／**（8 支 Python 腳本）：ahpal_life_video_hub.py、apply_life_shorts_spec.py、expand_initial_guides.py、gen_life_dola_12s_packs.py、init_seed_data.py、sync_life_packs.py、update_life_dola_zh_full.py、yt_life_probe_inject.py。
- **src／**（1 檔）：build_life_site.py（13,358 bytes）。
- **LIFE_站長專用／**：LIFE_站長專用_README.md、life-batch-menu.ps1、life-video_prompts／（內含 00-life-index.md、9 篇 life-XX-dola-12s.txt、9 篇 life-XX-video-pack.md、life-shorts-menu.ps1、prompts／、subtitles／、生產線專用批次／）。

## 三、yt_probe_map.json 完整內容

```json
{
  "life-03": {"video_id": "B1pBj9Iijbo", "title": "60 公分廚房檯面塞爆？垂直層架與調味罐集中收納法｜12秒生活實戰懶人包 #生活智慧 #收納整理 #雅寶生活智慧網"},
  "life-02": {"video_id": "xpbYsred4sI", "title": "抽屜永遠亂成一團？小東西件與襪子內衣的格抽分區術｜12秒生活實戰懶人包 #生活智慧 #收納整理 #雅寶生活智慧網"},
  "life-01": {"video_id": "FxqjdW06HLM", "title": "衣櫃不再亂炸開！微水泥極簡收納分區法｜12秒台語實戰 #生活智慧 #收納整理 #雅寶生活智慧網"}
}
```

與已知事實完全一致。life-02 標題的「小東西件」錯字與 life-01 標題的「12秒台語實戰」都原樣記錄在內。

## 四、build_life_site.py 在做什麼

- 輸入只有一個：data/life_wisdom.json；輸出三種：首頁 index.html、9 篇 guides/life-XX.html 詳解頁、sitemap.xml。
- 讀 JSON 後，先為每篇算出 canonical_path、上一篇／下一篇連結，然後把算好的欄位寫回 life_wisdom.json 本身（原子寫入：先寫暫存檔再取代）。
- 首頁：三個模組卡片＋9 篇指南卡片；詳解頁：工具材料表、四步驟流程、防雷秘訣、工具箱 CTA、上一篇／下一篇導覽。
- YouTube 嵌入：只有該篇的 youtube_id 剛好是 11 碼，才會嵌一段「12 秒重點短片示範」YouTube iframe。
- Sitemap：首頁＋9 篇指南，lastmod 一律寫當天日期。
- 專案根目錄寫死本機路徑 `C:\Users\User\ahpal-life`，只能在站長的 Windows 本機跑，不能在雲端或 CI 跑，這也是為什麼要靠 git-manager 同步。
- 網站風格是深色賽博朋克：背景 #0f1318、青色 #38bdf8、粉紅 #f472b6、鼠尾草綠 #6ee7b7。

## 五、life_wisdom.json 結構

- 頂層四個鍵：site_title（雅寶生活智慧網）、site_subtitle、base_url（https://life.ahpal.com）、modules（3 個）、items（9 篇）。
- 三個模組：storage 收納整理（01–30）、cleaning 居家清潔（31–60）、gardening 盆栽綠化（61–90）。
- 9 篇指南：life-01、02、03、31、32、33、61、62、63。每篇欄位相同：slug、module、module_label、title、hook、scene、duration_minutes、difficulty、canonical_path、summary、materials[]、steps[]（4 步）、pro_tips[]（2 條）、tool_cta、youtube_id、prev_item、next_item。
- **有 youtube_id 欄位，但 9 篇全部都是空字串 ""**，包括 life-01／02／03 這三篇影片已經上線的。

## 六、sitemap.xml 內容

共 10 個網址（首頁＋9 篇指南），lastmod 全部是 2026-12-10。沒有影片 Sitemap、沒有 VideoObject，與先前週報「video 0」的判斷一致。

## 七、探針腳本 yt_life_probe_inject.py 的設計

- 用 YouTube RSS（videos.xml）＋ Shorts 頁面抓影片清單，依關鍵字嚴格配對（例如 life-02 要含「抽屜」「格抽分區」「襪子內衣」，自動跳過含「食譜實戰」「電鍋」的影片）。
- 產出 yt_probe_map.json，並把 9:16 直式 iframe 錨點（max-width 420px、aspect-ratio 9/16）植入 life-*.html，沒有影片的篇目先放待機錨點；支援 --dry-run。
- **不會回寫 life_wisdom.json 的 youtube_id**，所以「探針 → JSON → 建站嵌入」這條路是斷的；「探針 → 直接改 HTML」是另一條路，兩條路目前都還沒走完。
- 實測讀了 guides/life-01.html：沒有 YT-SHORTS-ANCHOR 錨點、沒有 youtube embed iframe、沒有 VideoObject JSON-LD。影片 ID 雖然探測到了，也寫進了 yt_probe_map.json，但已提交的指南頁目前完全沒有影片。

## 八、與已知事實比對

**一致的部分：**

- 指南共 9 篇，sitemap、guides 目錄、life_wisdom.json 三處完全對得上。
- 三支 Shorts 的影片 ID 與已知事實一致，且 yt_probe_map.json 已經在倉庫裡。
- 網站是 life.ahpal.com，canonical、sitemap、base_url 全部統一。

**最大的缺口——影片根本還沒串進網站：**

- life_wisdom.json 裡 9 篇的 youtube_id 全部是空字串，所以建站腳本的 YouTube 嵌入區塊永遠不會出現。
- 指南頁也沒有錨點、沒有嵌入、沒有 VideoObject。

**另外兩個小出入：**

- 建站腳本的 YouTube 嵌入是 16:9 容器（padding-bottom 56.25%），但 Shorts 是 9:16 直式；如果哪天把 youtube_id 填上去了，嵌入框會是橫的，與探針腳本的 9:16 做法不一致。
- LIFE_站長專用/life-video_prompts/ 裡的 9 篇製作包是舊版（約 4,307–4,544 bytes），比 2026-12-10 修好的最新版（4,805–5,274 bytes）小，尚未同步進倉庫；倉庫裡也沒有 MUSE_AI_專用目錄。
- 網站是深色賽博朋克風，與影片製作包的微水泥極簡風不一致（交接摘要裡提過的風格出入，從程式碼得到證實）。

## 九、下一步（等站長決定）

1. 把 yt_probe_map.json 的三個影片 ID 填進 life_wisdom.json 的 youtube_id，或跑一次探針注入腳本，讓指南頁真正嵌上 9:16 Shorts。
2. 同時決定嵌入要用 9:16 還是維持建站腳本的 16:9。
3. 決定後由站長在本機跑（建站腳本只能在本機跑），或等後期小黑取得寫入授權後再動。

---

小黑首日乾跑完畢，倉庫零更動，報告如上。
