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

def clean_phrase(txt, fallback, max_len=11):
    parts = re.split(r"[？?！!。，、；：：「」『』（）\(\)\s]+", (txt or "").strip())
    for p in parts:
        p = p.strip()
        if len(p) >= 3:
            if len(p) <= max_len:
                return p
            # 盡量在標點或詞邊界截斷，避免半個詞
            return p[:max_len].rstrip("的與和及或把讓用")
    fb = (fallback or "生活小撇步").strip()
    return fb[:max_len]

# 依模組建立自然口白、字幕與 Dola 英文分鏡提示詞
def build_assets(item, idx):
    slug = (item.get("slug") or f"life-{idx:02d}").strip()
    title = (item.get("title") or slug).strip()
    module_label = (item.get("module_label") or "生活智慧").strip()
    hook = (item.get("hook") or title).strip()
    canonical = (item.get("canonical_path") or f"https://life.ahpal.com/guides/{slug}.html").strip()
    steps = item.get("steps") or []
    tips = item.get("tips") or item.get("pro_tips") or []

    s1 = steps[0] if len(steps) > 0 else "痛點現場特寫"
    s2 = steps[1] if len(steps) > 1 else "準備工具材料"
    s3 = steps[2] if len(steps) > 2 else "執行核心步驟"
    s4 = steps[3] if len(steps) > 3 else "完成整齊收尾"
    tip1 = tips[0] if len(tips) > 0 else "養成順手好習慣"

    if "收納" in module_label:
        v1 = f"{clean_phrase(hook, '抽屜衣櫃總是亂', 11)}，先看這一步！"
        v2 = "先把分類工具與尺寸量好。"
        v3 = "照著分區與直立擺放整理。"
        v4 = "這樣收最順手，完整教學看生活智慧網。"
        c1 = clean_phrase(hook, "痛點一次看懂", 10)
        c2 = "量好尺寸與分格"
        c3 = "分區直立好拿取"
        c4 = clean_phrase(tip1, "清爽不反彈", 10)
        style_hint = "organized home storage with micro-cement wall and warm minimalist interior, neat wardrobe or drawer system"
    elif "清潔" in module_label:
        v1 = f"{clean_phrase(hook, '頑強污垢刷不掉', 11)}，關鍵在這裡！"
        v2 = "先擦乾水分再上清潔劑。"
        v3 = "靜置後沖洗並刮除多餘水氣。"
        v4 = "保持通風更乾爽，完整步驟看生活智慧網。"
        c1 = clean_phrase(hook, "清潔痛點直擊", 10)
        c2 = "擦乾後精準敷用"
        c3 = "沖淨刮水不殘留"
        c4 = clean_phrase(tip1, "通風防霉收尾", 10)
        style_hint = "clean modern home surface with subtle micro-cement texture, bright natural lighting, hygienic cleaning action"
    else:
        v1 = f"{clean_phrase(hook, '盆栽黃葉掉葉怎麼救', 12)}？"
        v2 = "先看土壤濕度並修剪黃葉。"
        v3 = "移到明亮通風處避免直吹。"
        v4 = "乾透再澆透，更多技巧看生活智慧網。"
        c1 = clean_phrase(hook, "綠植養護關鍵", 10)
        c2 = "看土濕度剪黃葉"
        c3 = "明亮通風避直吹"
        c4 = clean_phrase(tip1, "乾透澆透不悶根", 10)
        style_hint = "indoor potted plants near bright window with warm minimalist room and micro-cement accent wall"

    dola_prompt = (
        f"9:16 vertical short video, 12 seconds total, 4 scenes of 3 seconds each, "
        f"{style_hint}, realistic home life photography, warm natural light, sharp focus, no text, no watermark. "
        f"Scene 1 (0-3s): close-up showing the daily problem clearly in a tidy yet realistic room ({s1[:45]}). "
        f"Scene 2 (3-6s): hands preparing tools and neat organizers ({s2[:45]}). "
        f"Scene 3 (6-9s): smooth step-by-step action arranging or cleaning with precision ({s3[:45]}). "
        f"Scene 4 (9-12s): clean finished result with balanced lighting and calm order ({s4[:45]})."
    )

    return {
        "slug": slug,
        "title": title,
        "module_label": module_label,
        "hook": hook,
        "canonical": canonical,
        "s1": s1, "s2": s2, "s3": s3, "s4": s4,
        "v1": v1, "v2": v2, "v3": v3, "v4": v4,
        "c1": c1, "c2": c2, "c3": c3, "c4": c4,
        "dola_prompt": dola_prompt,
    }

index_lines = [
    "# 雅寶生活智慧網（life.ahpal.com）12 秒 Shorts 完整製作總表（v2 精修版）",
    "",
    f"- 來源資料：`data/life_wisdom.json`（共 {len(items)} 篇）",
    "- 規格標準：9:16 直式短影音、12 秒（4 鏡 × 3 秒）、自然口白逐字稿、完整繁中短字幕與 Dola 一次到位提示詞",
    "",
    "| 編號 | 模組 | 標題 | 製作包 | 字幕檔 |",
    "| :--- | :--- | :--- | :--- | :--- |",
]

for idx, item in enumerate(items, 1):
    a = build_assets(item, idx)
    slug = a["slug"]

    srt_text = (
        f"1\n{srt_ts(0.0, 2.8)}\n{a['c1']}\n\n"
        f"2\n{srt_ts(3.0, 5.8)}\n{a['c2']}\n\n"
        f"3\n{srt_ts(6.0, 8.8)}\n{a['c3']}\n\n"
        f"4\n{srt_ts(9.0, 11.8)}\n{a['c4']}\n"
    )
    (subs_dir / f"{slug}-12s.srt").write_text(srt_text, encoding="utf-8")

    voice_script_text = (
        f"[00-03s] {a['v1']}\n"
        f"[03-06s] {a['v2']}\n"
        f"[06-09s] {a['v3']}\n"
        f"[09-12s] {a['v4']}\n"
    )
    (subs_dir / f"{slug}-voice.txt").write_text(voice_script_text, encoding="utf-8")
    (prompts_dir / f"{slug}-dola-12s.txt").write_text(a["dola_prompt"] + "\n", encoding="utf-8")

    fence = chr(96) * 3
    pack_lines = [
        f"# {a['title']}（12 秒 Shorts 完整製作包｜v2 精修版）",
        "",
        f"- **所屬模組**：{a['module_label']}",
        f"- **原文連結**：{a['canonical']}",
        f"- **吸睛開場（Hook）**：{a['hook']}",
        "",
        "## 1. 12 秒口白逐字稿（自然短句，可直接上 TTS 或錄音）",
        "",
        f"{fence}text",
        voice_script_text.strip(),
        fence,
        "",
        "## 2. 4 分鏡畫面＋口白＋繁中字幕對照表",
        "",
        "| 秒數 | 畫面重點 | 口白逐字稿 | 繁中字幕 |",
        "| :--- | :--- | :--- | :--- |",
        f"| 00–03s | {a['s1']} | {a['v1']} | {a['c1']} |",
        f"| 03–06s | {a['s2']} | {a['v2']} | {a['c2']} |",
        f"| 06–09s | {a['s3']} | {a['v3']} | {a['c3']} |",
        f"| 09–12s | {a['s4']} | {a['v4']} | {a['c4']} |",
        "",
        "## 3. Dola AI 12 秒直式提示詞（微水泥極簡生活風格・一次到位版）",
        "",
        f"{fence}text",
        a["dola_prompt"],
        fence,
        "",
        "## 4. YouTube Shorts 發布文案",
        "",
        f"- **標題**：{a['title']}｜12秒實戰懶人包 #生活智慧 #居家技巧",
        f"- **說明**：完整圖文步驟與避坑重點請看雅寶生活智慧網：{a['canonical']}",
        "",
    ]
    (out_dir / f"{slug}-video-pack.md").write_text("\n".join(pack_lines), encoding="utf-8")
    index_lines.append(f"| {idx:02d} | {a['module_label']} | {a['title']} | `{slug}-video-pack.md` | `subtitles/{slug}-12s.srt` |")

(out_dir / "00-life-index.md").write_text("\n".join(index_lines) + "\n", encoding="utf-8")
print(f"[OK] 已完成 v2 精修重產：{len(items)} 篇製作包、口白稿、SRT 字幕與 Dola 提示詞")