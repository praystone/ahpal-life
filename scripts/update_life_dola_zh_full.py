# -*- coding: utf-8 -*-
import json
import re
from pathlib import Path

life_root = Path(r"C:\Users\User\ahpal-life")
data_path = life_root / "data" / "life_wisdom.json"
out_dir = life_root / "LIFE_站長專用" / "life-video_prompts"
prompts_dir = out_dir / "prompts"
subs_dir = out_dir / "subtitles"

out_dir.mkdir(parents=True, exist_ok=True)
prompts_dir.mkdir(parents=True, exist_ok=True)
subs_dir.mkdir(parents=True, exist_ok=True)

data = json.loads(data_path.read_text(encoding="utf-8-sig"))
items = data.get("items") or []

def srt_ts(sec_start, sec_end):
    def fmt(s):
        ms = int(round((s - int(s)) * 1000))
        tot = int(s)
        hh = tot // 3600
        mm = (tot % 3600) // 60
        ss = tot % 60
        return f"{hh:02d}:{mm:02d}:{ss:02d},{ms:03d}"
    return f"{fmt(sec_start)} --> {fmt(sec_end)}"

def clean_tw(txt):
    s = (txt or "").strip()
    replacements = {
        "小物": "小東西",
        "一格一種": "一格放一樣",
        "視頻": "影片",
        "用戶": "使用者",
        "質量": "品質",
        "信息": "資訊",
        "默認": "預設",
        "文件": "檔案",
    }
    for k, v in replacements.items():
        s = s.replace(k, v)
    return s

def build_full_zh_pack(item, idx):
    slug = (item.get("slug") or f"life-{idx:02d}").strip()
    title = clean_tw(item.get("title") or slug)
    module_label = clean_tw(item.get("module_label") or "生活智慧")
    hook = clean_tw(item.get("hook") or title)
    canonical = (item.get("canonical_path") or f"https://life.ahpal.com/guides/{slug}.html").strip()
    steps = [clean_tw(x) for x in (item.get("steps") or [])]

    s1_raw = steps[0] if len(steps) > 0 else ""
    s2_raw = steps[1] if len(steps) > 1 else ""
    s3_raw = steps[2] if len(steps) > 2 else ""
    s4_raw = steps[3] if len(steps) > 3 else ""

    if slug == "life-02":
        sc1 = "特寫台灣公寓裡雜亂的抽屜，襪子與小東西混成一團，抽屜卡住只能拉開一半。"
        l1 = "拉開抽屜就卡住，襪子還少一隻？"
        sc2 = "雙手清空抽屜，用捲尺量抽屜內徑長寬，再放進整齊的分格盒。"
        l2 = "先清空再量尺寸，放進分格盒。"
        sc3 = "雙手把襪子捲好直立放，小東西一格放一樣分開擺。"
        l3 = "襪子捲好直立放，一格放一樣。"
        sc4 = "完成畫面，整齊抽屜貼上小標籤，一隻手順手拉開抽屜，滑順不卡，光線溫暖、畫面整齊。"
        l4 = "收好又好拿，教學看生活智慧網。"
    elif "收納" in module_label:
        sc1 = f"特寫台灣居家收納痛點，{s1_raw[:36] if s1_raw else '衣物與雜物堆疊混亂'}，拿取不便。"
        l1 = "衣櫃抽屜老是亂，拿東西卡半天？"
        sc2 = f"雙手整理準備工具，{s2_raw[:36] if s2_raw else '先分類再量好尺寸與分區'}。"
        l2 = "先分好類別，量好空間尺寸。"
        sc3 = f"雙手俐落實作，{s3_raw[:36] if s3_raw else '依高度與頻率整齊擺放'}。"
        l3 = "照著分區擺好，拿取一目了然。"
        sc4 = f"完成畫面，{s4_raw[:36] if s4_raw else '空間清爽整齊，順手開關不卡'}，微水泥牆面與暖光映照，畫面乾淨。"
        l4 = "清爽不反彈，教學看生活智慧網。"
    elif "清潔" in module_label:
        sc1 = f"特寫台灣居家清潔痛點，{s1_raw[:36] if s1_raw else '局部髒污與水垢明顯'}，日常不好清。"
        l1 = "頑強髒污刷不掉，到底怎麼清？"
        sc2 = f"雙手準備清潔工具，{s2_raw[:36] if s2_raw else '先擦乾或備妥對應清潔劑'}。"
        l2 = "先處理表面，再上對的清潔劑。"
        sc3 = f"雙手耐心清潔，{s3_raw[:36] if s3_raw else '靜置後沖洗或擦拭乾淨'}。"
        l3 = "等一下再擦洗，髒污輕鬆帶走。"
        sc4 = f"完成畫面，{s4_raw[:36] if s4_raw else '表面潔淨透亮並保持通風乾燥'}，微水泥質感與自然光線整齊。"
        l4 = "乾淨又乾爽，教學看生活智慧網。"
    else:
        sc1 = f"特寫台灣室內盆栽狀況，{s1_raw[:36] if s1_raw else '葉片出現發黃或垂落'}，讓人擔心。"
        l1 = "室內盆栽一直黃葉，先別亂澆水？"
        sc2 = f"雙手檢查盆栽，{s2_raw[:36] if s2_raw else '先看土壤濕度並修剪黃葉'}。"
        l2 = "先摸土看濕度，剪掉發黃葉片。"
        sc3 = f"雙手調整位置，{s3_raw[:36] if s3_raw else '移到窗邊明亮通風處避直吹'}。"
        l3 = "放明亮通風處，避開冷氣直吹。"
        sc4 = f"完成畫面，{s4_raw[:36] if s4_raw else '盆栽枝葉精神，底盤不積水'}，微水泥牆面與暖光映照，畫面清爽。"
        l4 = "養護不悶根，教學看生活智慧網。"

    prompt_zh = "\n".join([
        "9:16 直式短影片，總長 12 秒，共 4 個場景，每個場景 3 秒。台灣居家室內，微水泥牆面，暖色極簡生活空間，真實居家生活風格，溫暖自然室內光，清晰對焦，輕柔背景音樂，不要浮水印，不要出現其他文字。",
        "",
        "人聲：親切自然的台灣國語旁白，語速適中，每句在 3 秒內講完，不要趕拍。",
        "字幕：繁體中文大字，放在畫面下方，字幕與口白逐字相同，每個場景只出現該場景那一句，不要提前、不要延後，不要簡體字，不要中國大陸用語，不要出現英文。",
        "",
        f"場景 1（0–3 秒）：{sc1}",
        f"口白：「{l1}」",
        f"字幕：「{l1}」",
        "",
        f"場景 2（3–6 秒）：{sc2}",
        f"口白：「{l2}」",
        f"字幕：「{l2}」",
        "",
        f"場景 3（6–9 秒）：{sc3}",
        f"口白：「{l3}」",
        f"字幕：「{l3}」",
        "",
        f"場景 4（9–12 秒）：{sc4}",
        f"口白：「{l4}」",
        f"字幕：「{l4}」",
    ])

    voice_txt = "\n".join([
        f"[00-03s] {l1}",
        f"[03-06s] {l2}",
        f"[06-09s] {l3}",
        f"[09-12s] {l4}",
    ]) + "\n"

    srt_txt = (
        f"1\n{srt_ts(0.0, 2.9)}\n{l1}\n\n"
        f"2\n{srt_ts(3.0, 5.9)}\n{l2}\n\n"
        f"3\n{srt_ts(6.0, 8.9)}\n{l3}\n\n"
        f"4\n{srt_ts(9.0, 11.9)}\n{l4}\n"
    )

    fence = chr(96) * 3
    pack_lines = [
        f"# {title}（12 秒 Dola Shorts 完整製作包｜台灣國語口白＋繁中字幕）",
        "",
        f"- **所屬模組**：{module_label}",
        f"- **原文連結**：{canonical}",
        f"- **吸睛開場（Hook）**：{hook}",
        "",
        "## 1. Dola AI 12 秒直式提示詞（畫面＋台灣國語口白＋繁中字幕一次到位）",
        "",
        f"{fence}text",
        prompt_zh,
        fence,
        "",
        "## 2. 4 分鏡時間軸對照表（每段 3 秒，合計 12 秒）",
        "",
        "| 秒數 | 畫面重點 | 台灣國語口白 | 繁體中文字幕 |",
        "| :--- | :--- | :--- | :--- |",
        f"| 00–03s | {sc1} | {l1} | {l1} |",
        f"| 03–06s | {sc2} | {l2} | {l2} |",
        f"| 06–09s | {sc3} | {l3} | {l3} |",
        f"| 09–12s | {sc4} | {l4} | {l4} |",
        "",
        "## 3. YouTube Shorts 發布文案",
        "",
        f"- **標題**：{title}｜12秒實戰懶人包 #生活智慧 #居家技巧",
        f"- **說明**：完整圖文步驟與避坑重點請看雅寶生活智慧網：{canonical}",
        "",
    ]

    return {
        "slug": slug,
        "title": title,
        "module_label": module_label,
        "prompt_zh": prompt_zh + "\n",
        "voice_txt": voice_txt,
        "srt_txt": srt_txt,
        "pack_txt": "\n".join(pack_lines),
    }

index_lines = [
    "# 雅寶生活智慧網（life.ahpal.com）12 秒 Dola Shorts 批次總表（台灣國語口白＋繁中字幕版）",
    "",
    f"- 來源資料：`data/life_wisdom.json`（共 {len(items)} 篇）",
    "- 規格標準：9:16 直式短影音、12 秒（4 段 × 3 秒）、微水泥台灣居家風格、台灣國語旁白與繁中字幕逐字同步",
    "",
    "| 編號 | 模組 | 標題 | 製作包 | 提示詞檔 | 字幕檔 |",
    "| :--- | :--- | :--- | :--- | :--- | :--- |",
]

for idx, item in enumerate(items, 1):
    res = build_full_zh_pack(item, idx)
    slug = res["slug"]
    (prompts_dir / f"{slug}-dola-12s.txt").write_text(res["prompt_zh"], encoding="utf-8")
    (subs_dir / f"{slug}-voice.txt").write_text(res["voice_txt"], encoding="utf-8")
    (subs_dir / f"{slug}-12s.srt").write_text(res["srt_txt"], encoding="utf-8")
    (out_dir / f"{slug}-video-pack.md").write_text(res["pack_txt"], encoding="utf-8")
    index_lines.append(
        f"| {idx:02d} | {res['module_label']} | {res['title']} | `{slug}-video-pack.md` | `prompts/{slug}-dola-12s.txt` | `subtitles/{slug}-12s.srt` |"
    )

(out_dir / "00-life-index.md").write_text("\n".join(index_lines) + "\n", encoding="utf-8")
print(f"[OK] 已批量更新 {len(items)} 篇完整中文提示詞、口白稿、SRT 字幕與製作包")