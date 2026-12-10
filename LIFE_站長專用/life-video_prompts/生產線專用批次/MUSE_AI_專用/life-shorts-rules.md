# life Shorts 修正基準（小黑記牢版，2026-12-10 定版）

## Dola 提示詞

- 中文一次到位版：9:16 直式、12 秒、4 幕各 3 秒，畫面、台灣國語口白、繁中字幕同步對齊。
- 每句口白 11–14 字，3 秒內講完，口白＝字幕逐字相同，每幕只出現該幕那一句，不提前、不延後。
- 繁體中文、台灣日常用語，不要簡體字、不要中國大陸用語、不要多餘文字、不要浮水印、不要英文。
- 安全提醒不塞進 12 秒時間軸或最後 3 秒，一律放說明欄與原文。life-31 過碳酸鈉、life-32 除黴劑都是這個規則。

## YouTube Shorts 文案

- 主推標題格式：指南標題｜12秒生活實戰懶人包 #生活智慧 #模組標籤 #雅寶生活智慧網
- 收納：#收納整理；清潔：#居家清潔；盆栽：#盆栽綠化
- 另有備選標題，每篇見各自製作包第 4 段。
- 完整說明欄格式：
- https://life.ahpal.com/guides/life-XX.html
- https://life.ahpal.com/
- 三句摘要
- 安全提醒（life-31、life-32 要有，本機模板原本漏了，製作包已補）
- 頻道主頁：https://www.youtube.com/channel/UC5tmPGcez6ZRlSc1QtQGpqw
- 雅寶首頁：https://www.ahpal.com/
- Hashtag 行
- 置頂留言：指南連結＋life 首頁連結。
- 標題不能有錯字：life-02 是「小物件」，不是錯字版。
- life-01 語種標示：本機模板主推標題沒有寫台語，現有 YouTube 標題寫「12秒台語實戰」，以站長確認音軌是台語還是國語為準，沒確認前不亂改也不亂標。

## 工具防呆

- PowerShell 腳本統一存成 UTF-8 with BOM，避免跨版本或右鍵執行出現亂碼。交接包死命令補充：.ps1 有 BOM、.json/.py/.md 無 BOM。
- 多機同步與檔案盤點以實際看到、確認過的內容為準，不自行腦補。
- 餵 Dola 時每篇只貼該篇製作包第 3 段提示詞，不要把多篇合輯一次餵進去。
- 新版產出後先驗收，通過再覆蓋本機舊檔，舊的 voice.txt / srt 先留著當備份。

## 交接包對照（2026-12-10_04-49-46）

- 交接包裡完全沒有 Dola、Shorts、life-01～63、每三天週報；上面 life 規格的來源是站長 2026-12-10 定版，不是交接包。
- 可共用的兩條：UTF-8 區分（.ps1 有 BOM、其他無 BOM）；VideoObject 參考寫法來自圖書館食譜模式，有 youtube_id 才產生 youtube-nocookie embed＋「前往 YouTube 觀看」連結，欄位 name／description／embedUrl／contentUrl／url。
