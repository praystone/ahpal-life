# -*- coding: utf-8 -*-
import json
import shutil
from pathlib import Path

life_root = Path(r"C:\Users\User\ahpal-life")
data_path = life_root / "data" / "life_wisdom.json"
vid_dir = life_root / "LIFE_站長專用" / "life-video_prompts"
prod_dir = vid_dir / "生產線專用批次"

data = json.loads(data_path.read_text(encoding="utf-8-sig"))
items = data.get("items") or []

synced = 0
for idx, item in enumerate(items, 1):
    slug = (item.get("slug") or f"life-{idx:02d}").strip()
    item_dir = prod_dir / slug
    item_dir.mkdir(parents=True, exist_ok=True)
    for c in [
        vid_dir / f"{slug}-video-pack.md",
        vid_dir / "prompts" / f"{slug}-dola-12s.txt",
        vid_dir / "subtitles" / f"{slug}-voice.txt",
        vid_dir / "subtitles" / f"{slug}-12s.srt",
    ]:
        if c.exists():
            shutil.copy2(c, item_dir / c.name)
            synced += 1

print(f"[OK] 已同步 {synced} 份最新規範素材至各篇專屬資料夾")