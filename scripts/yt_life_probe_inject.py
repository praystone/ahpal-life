# -*- coding: utf-8 -*-
"""
yt_life_probe_inject.py
雅寶生活智慧網 YouTube Shorts Video ID 探針與網頁錨點自動植入工具（可重複執行）
"""
import argparse
import json
import os
import re
import tempfile
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

DEFAULT_CHANNEL_ID = "UC5tmPGcez6ZRlSc1QtQGpqw"
DEFAULT_LIFE_ROOT = Path(r"C:\Users\User\ahpal-life")

STRICT_RULES = [
    ("life-01", ["衣櫃", "垂直分區"]),
    ("life-02", ["抽屜", "格抽分區", "襪子內衣"]),
    ("life-03", ["廚房檯面", "調味罐"]),
    ("life-31", ["過碳酸鈉", "抽油煙機", "重油污", "12秒生活實戰"]),
    ("life-32", ["浴室磁磚", "矽利康", "去黴", "12秒生活實戰"]),
    ("life-33", ["紗窗", "窗溝", "12秒生活實戰"]),
    ("life-61", ["多肉", "修根", "換盆", "12秒生活實戰"]),
    ("life-62", ["香草", "摘心", "12秒生活實戰"]),
    ("life-63", ["綠植", "黃葉", "掉葉", "12秒生活實戰"]),
]


def atomic_write_text(target_path: Path, content: str, encoding: str = "utf-8") -> None:
    target_path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=str(target_path.parent), prefix=".tmp_", suffix=".part")
    try:
        with os.fdopen(fd, "w", encoding=encoding, newline="\n") as f:
            f.write(content)
        os.replace(tmp_name, str(target_path))
    except Exception:
        if os.path.exists(tmp_name):
            os.remove(tmp_name)
        raise


def fetch_channel_videos(channel_id: str) -> dict[str, str]:
    videos: dict[str, str] = {}

    rss_url = f"https://www.youtube.com/feeds/videos.xml?channel_id={channel_id}"
    try:
        req = urllib.request.Request(rss_url, headers={"User-Agent": "Mozilla/5.0"})
        xml_data = urllib.request.urlopen(req, timeout=15).read()
        root_xml = ET.fromstring(xml_data)
        ns = {
            "atom": "http://www.w3.org/2005/Atom",
            "yt": "http://www.youtube.com/xml/schemas/2015",
        }
        for entry in root_xml.findall("atom:entry", ns):
            vid_el = entry.find("yt:videoId", ns)
            title_el = entry.find("atom:title", ns)
            if vid_el is not None and title_el is not None and vid_el.text and title_el.text:
                videos[vid_el.text.strip()] = title_el.text.strip()
    except Exception as exc:
        print(f"[!] RSS 讀取異常：{exc}")

    shorts_url = f"https://www.youtube.com/channel/{channel_id}/shorts"
    try:
        req2 = urllib.request.Request(
            shorts_url,
            headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "zh-TW,zh;q=0.9"},
        )
        html_shorts = urllib.request.urlopen(req2, timeout=15).read().decode("utf-8", errors="ignore")
        for m in re.finditer(r'"videoId":"([A-Za-z0-9_-]{11})".{0,400}?"text":"([^"]+)"', html_shorts):
            vid, title = m.group(1), m.group(2)
            if vid not in videos:
                videos[vid] = title
    except Exception as exc:
        print(f"[!] Shorts 頁面探測異常：{exc}")

    return videos


def match_life_videos(videos: dict[str, str]) -> dict[str, dict[str, str]]:
    matched: dict[str, dict[str, str]] = {}
    for vid, title in videos.items():
        if "食譜實戰" in title or "電鍋" in title:
            continue
        for slug, kws in STRICT_RULES:
            if slug not in matched and any(k in title for k in kws):
                matched[slug] = {"video_id": vid, "title": title}
                break
    return matched


def build_anchor_block(slug: str, info: dict[str, str] | None) -> str:
    if info and info.get("video_id"):
        vid = info["video_id"]
        vtitle = info.get("title", slug).replace('"', "&quot;")
        return (
            "<!-- YT-SHORTS-ANCHOR:START -->\n"
            f'<section id="yt-shorts-anchor" data-life-slug="{slug}" data-video-id="{vid}" style="margin:24px 0;">\n'
            "  <h2>12 秒實戰短影音示範</h2>\n"
            '  <div id="yt-shorts-player" style="max-width:420px;aspect-ratio:9/16;margin:12px auto;">\n'
            f'    <iframe src="https://www.youtube.com/embed/{vid}" title="{vtitle}" '
            'style="width:100%;height:100%;border:0;border-radius:12px;" '
            'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>\n'
            "  </div>\n"
            "</section>\n"
            "<!-- YT-SHORTS-ANCHOR:END -->"
        )
    return (
        "<!-- YT-SHORTS-ANCHOR:START -->\n"
        f'<section id="yt-shorts-anchor" data-life-slug="{slug}" data-video-id="" style="margin:24px 0;">\n'
        f'  <div id="yt-shorts-player" data-pending-slug="{slug}"></div>\n'
        "</section>\n"
        "<!-- YT-SHORTS-ANCHOR:END -->"
    )


def inject_into_html(life_root: Path, matched: dict[str, dict[str, str]], dry_run: bool = False) -> int:
    html_files = sorted(life_root.rglob("life-*.html"))
    updated = 0
    for hf in html_files:
        m = re.search(r"(life-\d+)", hf.name)
        if not m:
            continue
        slug = m.group(1)
        block = build_anchor_block(slug, matched.get(slug))
        html = hf.read_text(encoding="utf-8", errors="ignore")

        if "<!-- YT-SHORTS-ANCHOR:START -->" in html and "<!-- YT-SHORTS-ANCHOR:END -->" in html:
            new_html = re.sub(
                r"<!-- YT-SHORTS-ANCHOR:START -->.*?<!-- YT-SHORTS-ANCHOR:END -->",
                block,
                html,
                count=1,
                flags=re.S,
            )
        elif "</main>" in html:
            new_html = html.replace("</main>", f"\n{block}\n</main>", 1)
        elif "</body>" in html:
            new_html = html.replace("</body>", f"\n{block}\n</body>", 1)
        else:
            new_html = html + "\n" + block + "\n"

        if new_html != html:
            updated += 1
            if not dry_run:
                atomic_write_text(hf, new_html, encoding="utf-8")
            print(f"  [{'DRY-RUN' if dry_run else 'OK'}] {hf.name} -> {matched.get(slug, {}).get('video_id', '待機錨點')}")
    return updated


def main() -> None:
    parser = argparse.ArgumentParser(description="探測 YouTube Shorts ID 並植入 life-*.html 錨點")
    parser.add_argument("--channel-id", default=DEFAULT_CHANNEL_ID, help="YouTube 頻道 ID")
    parser.add_argument("--life-root", default=str(DEFAULT_LIFE_ROOT), help="ahpal-life 專案根目錄")
    parser.add_argument("--dry-run", action="store_true", help="僅預覽比對與更新項目，不寫入檔案")
    args = parser.parse_args()

    life_root = Path(args.life_root)
    videos = fetch_channel_videos(args.channel_id)
    matched = match_life_videos(videos)

    map_path = life_root / "yt_probe_map.json"
    if not args.dry_run:
        atomic_write_text(map_path, json.dumps(matched, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"[INFO] 頻道抓到 {len(videos)} 支影片，精準配對 {len(matched)} 支生活短影音")
    updated = inject_into_html(life_root, matched, dry_run=args.dry_run)
    print(f"[DONE] {'預覽' if args.dry_run else '完成'}更新 {updated} 個 life-*.html 檔案")


if __name__ == "__main__":
    main()