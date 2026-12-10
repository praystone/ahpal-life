# -*- coding: utf-8 -*-
"""
ahpal_life_video_hub.py
雅寶生活智慧網｜12 秒短影音、YouTube ID 探針、錨點同步與提示詞互動總控臺
可持續擴充模組，避免一次性腳本散落。
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path

LIFE_ROOT = Path(r"C:\Users\User\ahpal-life")
SCRIPTS_DIR = LIFE_ROOT / "scripts"
PROMPTS_DIR = LIFE_ROOT / "LIFE_站長專用" / "life-video_prompts"
PROD_DIR = PROMPTS_DIR / "生產線專用批次"
GUIDES_DIR = LIFE_ROOT / "guides"
BACKUP_BASE = Path(r"C:\Users\User\ahpal-life-backup\hub")
PROBE_MAP_PATH = LIFE_ROOT / "yt_probe_map.json"
PROBE_SCRIPT_PATH = SCRIPTS_DIR / "yt_life_probe_inject.py"

DEFAULT_CHANNEL_ID = "UC5tmPGcez6ZRlSc1QtQGpqw"
RSS_URL_TEMPLATE = "https://www.youtube.com/feeds/videos.xml?channel_id={channel_id}"
ANCHOR_START = "<!-- YT-SHORTS-ANCHOR:START -->"
ANCHOR_END = "<!-- YT-SHORTS-ANCHOR:END -->"
YT_ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")

STRICT_RULES = [
    ("life-01", ["衣櫃", "垂直分區"]),
    ("life-02", ["抽屜", "格抽分區", "襪子內衣"]),
    ("life-03", ["廚房檯面", "調味罐"]),
    ("life-31", ["過碳酸鈉", "抽油煙機", "重油污"]),
    ("life-32", ["浴室磁磚", "矽利康", "去黴"]),
    ("life-33", ["紗窗", "窗溝"]),
    ("life-61", ["多肉", "修根", "換盆"]),
    ("life-62", ["香草", "摘心"]),
    ("life-63", ["綠植", "黃葉", "掉葉"]),
]


def atomic_write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=str(path.parent),
            prefix=f".{path.name}.",
            suffix=".tmp",
            delete=False,
        ) as tf:
            tmp_path = Path(tf.name)
            tf.write(text)
            tf.flush()
            os.fsync(tf.fileno())
        os.replace(str(tmp_path), str(path))
        tmp_path = None
    finally:
        if tmp_path is not None and tmp_path.exists():
            try:
                tmp_path.unlink()
            except Exception:
                pass


def backup_file(src: Path) -> Path | None:
    if not src.exists():
        return None
    day_dir = BACKUP_BASE / datetime.now().strftime("%Y%m%d")
    day_dir.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    bak = day_dir / f"{src.name}.bak_{ts}"
    shutil.copy2(src, bak)
    return bak


def copy_to_clipboard_win(text: str) -> bool:
    try:
        cmd = ["powershell", "-NoProfile", "-Command", "Set-Clipboard -Value ([Console]::In.ReadToEnd())"]
        proc = subprocess.run(cmd, input=text, text=True, encoding="utf-8", check=False)
        return proc.returncode == 0
    except Exception:
        return False


def discover_slugs() -> list[str]:
    slugs = {
        m.group(1)
        for p in PROMPTS_DIR.rglob("life-*")
        if p.is_file() and (m := re.search(r"^(life-\d+)", p.name))
    }
    if not slugs:
        slugs = {k for k, _ in STRICT_RULES}
    return sorted(slugs)


def get_dola_file(slug: str) -> Path | None:
    for cand in [PROD_DIR / slug / f"{slug}-dola-12s.txt", PROMPTS_DIR / f"{slug}-dola-12s.txt"]:
        if cand.exists():
            return cand
    return None


def get_pack_file(slug: str) -> Path | None:
    for cand in [PROD_DIR / slug / f"{slug}-video-pack.md", PROMPTS_DIR / f"{slug}-video-pack.md"]:
        if cand.exists():
            return cand
    return None


def list_prompts_and_status() -> None:
    slugs = discover_slugs()
    probe_map = {}
    if PROBE_MAP_PATH.exists():
        try:
            probe_map = json.loads(PROBE_MAP_PATH.read_text(encoding="utf-8"))
        except Exception:
            probe_map = {}

    print(f"\n================ 生活短影音清單（共 {len(slugs)} 篇）================")
    for s in slugs:
        dola = get_dola_file(s)
        pack = get_pack_file(s)
        vid = probe_map.get(s, {}).get("video_id", "") if isinstance(probe_map, dict) else ""
        print(
            f"  {s} | YT ID: {vid or '無'} | Dola: {'有' if dola else '缺'} | Pack: {'有' if pack else '缺'}"
        )


def copy_dola_prompt() -> None:
    slug = input("請輸入篇目代號（例如 life-01、life-03）：").strip().lower()
    dola = get_dola_file(slug)
    if not dola:
        print(f"[!] 找不到 {slug} 的 Dola 提示詞檔案")
        return
    content = dola.read_text(encoding="utf-8").strip()
    if copy_to_clipboard_win(content):
        print(f"[OK] 已複製 {slug} Dola 提示詞至剪貼簿（{dola}）")
    else:
        print(content)


def copy_youtube_section() -> None:
    slug = input("請輸入篇目代號（例如 life-01、life-03）：").strip().lower()
    pack = get_pack_file(slug)
    if not pack:
        print(f"[!] 找不到 {slug} 的 video-pack.md")
        return
    txt = pack.read_text(encoding="utf-8")
    m = re.search(r"## 3\. YouTube Shorts 發布文案與導流模板.*?(?=\n## |\Z)", txt, re.S)
    block = m.group(0).strip() if m else txt.strip()
    if copy_to_clipboard_win(block):
        print(f"[OK] 已複製 {slug} YouTube 發布文案至剪貼簿")
    else:
        print(block)


def run_probe_and_sync(dry_run: bool = False, channel_id: str = DEFAULT_CHANNEL_ID) -> None:
    videos: dict[str, str] = {}
    try:
        req = urllib.request.Request(
            RSS_URL_TEMPLATE.format(channel_id=channel_id),
            headers={"User-Agent": "Mozilla/5.0 ahpal-life-hub/1.0"},
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            xml_data = resp.read()
        root_xml = ET.fromstring(xml_data)
        ns = {
            "atom": "http://www.w3.org/2005/Atom",
            "yt": "http://www.youtube.com/xml/schemas/2015",
        }
        for entry in root_xml.findall("atom:entry", ns):
            vid_el = entry.find("yt:videoId", ns)
            title_el = entry.find("atom:title", ns)
            if vid_el is not None and title_el is not None and vid_el.text and title_el.text:
                vid = vid_el.text.strip()
                if YT_ID_RE.fullmatch(vid):
                    videos[vid] = title_el.text.strip()
    except Exception as exc:
        print(f"[警告] RSS 讀取異常：{exc}")

    try:
        shorts_url = f"https://www.youtube.com/channel/{channel_id}/shorts"
        req2 = urllib.request.Request(
            shorts_url,
            headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "zh-TW,zh;q=0.9"},
        )
        html_shorts = urllib.request.urlopen(req2, timeout=20).read().decode("utf-8", errors="ignore")
        for m in re.finditer(r'"videoId":"([A-Za-z0-9_-]{11})".{0,400}?"text":"([^"]+)"', html_shorts):
            vid, title = m.group(1), m.group(2)
            if vid not in videos:
                videos[vid] = title
    except Exception as exc:
        print(f"[警告] Shorts 頁面讀取異常：{exc}")

    matched: dict[str, dict[str, str]] = {}
    for vid, title in videos.items():
        if "食譜實戰" in title or "電鍋" in title:
            continue
        for slug, kws in STRICT_RULES:
            if slug not in matched and any(k in title for k in kws):
                matched[slug] = {"video_id": vid, "title": title}
                break

    print(f"[探針] 抓到 {len(videos)} 支影片，精準配對 {len(matched)} 支生活短影音")
    for k, v in matched.items():
        print(f"  - {k}: {v['video_id']} | {v['title']}")

    if not dry_run:
        backup_file(PROBE_MAP_PATH)
        atomic_write_text(PROBE_MAP_PATH, json.dumps(matched, ensure_ascii=False, indent=2) + "\n")
        json_path = LIFE_ROOT / "data" / "life_wisdom.json"
        if json_path.exists():
            life_data = json.loads(json_path.read_text(encoding="utf-8"))
            n_json = 0
            for _item in life_data.get("items", []):
                _vid = matched.get(_item.get("slug"), {}).get("video_id", "")
                if _item.get("youtube_id") != _vid:
                    _item["youtube_id"] = _vid
                    n_json += 1
            if n_json:
                backup_file(json_path)
                atomic_write_text(json_path, json.dumps(life_data, ensure_ascii=False, indent=2) + "\n")
            print(f"[JSON] youtube_id 已寫回 life_wisdom.json，更新 {n_json} 篇")

    updated_html = 0
    for hf in sorted(LIFE_ROOT.rglob("life-*.html")):
        m_slug = re.search(r"(life-\d+)", hf.name)
        if not m_slug:
            continue
        slug = m_slug.group(1)
        info = matched.get(slug)
        if info and info.get("video_id"):
            vid = info["video_id"]
            vtitle = info.get("title", slug).replace('"', "&quot;")
            block = (
                f"{ANCHOR_START}\n"
                f'<section id="yt-shorts-anchor" data-life-slug="{slug}" data-video-id="{vid}" style="margin:24px 0;">\n'
                f"  <h2>12 秒實戰短影音示範</h2>\n"
                f'  <div id="yt-shorts-player" style="max-width:420px;aspect-ratio:9/16;margin:12px auto;">\n'
                f'    <iframe src="https://www.youtube.com/embed/{vid}" title="{vtitle}" '
                f'style="width:100%;height:100%;border:0;border-radius:12px;" '
                f'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>\n'
                f"  </div>\n"
                f"</section>\n"
                f"{ANCHOR_END}"
            )
        else:
            block = (
                f"{ANCHOR_START}\n"
                f'<section id="yt-shorts-anchor" data-life-slug="{slug}" data-video-id="" style="margin:24px 0;">\n'
                f'  <div id="yt-shorts-player" data-pending-slug="{slug}"></div>\n'
                f"</section>\n"
                f"{ANCHOR_END}"
            )

        raw = hf.read_text(encoding="utf-8", errors="ignore")
        if "12 秒重點短片示範" in raw:
            continue
        if ANCHOR_START in raw and ANCHOR_END in raw:
            new_html = re.sub(
                re.escape(ANCHOR_START) + r".*?" + re.escape(ANCHOR_END),
                block,
                raw,
                count=1,
                flags=re.S,
            )
        elif "</main>" in raw:
            new_html = raw.replace("</main>", f"\n{block}\n</main>", 1)
        elif "</body>" in raw:
            new_html = raw.replace("</body>", f"\n{block}\n</body>", 1)
        else:
            new_html = raw + "\n" + block + "\n"

        if new_html != raw:
            updated_html += 1
            if not dry_run:
                backup_file(hf)
                atomic_write_text(hf, new_html)
            print(f"  [{'DRY-RUN' if dry_run else 'SYNC'}] {hf.relative_to(LIFE_ROOT)}")

    print(f"[完成] {'預覽' if dry_run else '寫入'}更新 {updated_html} 個 life-*.html 錨點")


def check_git_status() -> None:
    print("\n--- git status -s ---")
    subprocess.run(["git", "status", "-s"], cwd=str(LIFE_ROOT), check=False)


def open_prompts_folder() -> None:
    target = PROD_DIR if PROD_DIR.exists() else PROMPTS_DIR
    if target.exists():
        os.startfile(str(target))
        print(f"[OK] 已開啟資料夾：{target}")
    else:
        print(f"[!] 找不到資料夾：{target}")


def interactive_menu() -> None:
    while True:
        print("\n========================================================")
        print("  雅寶生活智慧網｜短影音、探針與錨點互動總控臺")
        print("========================================================")
        print("  1. 總體檢：列出篇目、提示詞檔案與目前配對 ID 狀態")
        print("  2. 跑 YouTube 探針（先乾跑預覽，不改檔）")
        print("  3. 跑 YouTube 探針（正式寫入 yt_probe_map.json 並同步網頁錨點）")
        print("  4. 複製指定篇目 Dola 12s 提示詞到剪貼簿")
        print("  5. 複製指定篇目 YouTube 發布文案到剪貼簿")
        print("  6. 開啟生活短影音提示詞資料夾")
        print("  7. 查看 git status -s")
        print("  q. 離開")

        sel = input("\n請選擇功能編號：").strip().lower()
        if sel == "q":
            print("已離開總控臺。")
            break
        elif sel == "1":
            list_prompts_and_status()
        elif sel == "2":
            run_probe_and_sync(dry_run=True)
        elif sel == "3":
            run_probe_and_sync(dry_run=False)
        elif sel == "4":
            copy_dola_prompt()
        elif sel == "5":
            copy_youtube_section()
        elif sel == "6":
            open_prompts_folder()
        elif sel == "7":
            check_git_status()
        else:
            print("請輸入 1～7 或 q。")


def main() -> None:
    parser = argparse.ArgumentParser(description="雅寶生活智慧網短影音互動總控臺")
    parser.add_argument("--probe-dry-run", action="store_true", help="非互動乾跑探針")
    parser.add_argument("--probe-sync", action="store_true", help="非互動執行探針並同步網頁錨點")
    parser.add_argument("--audit", action="store_true", help="非互動列出總體檢狀態")
    args = parser.parse_args()

    if args.audit:
        list_prompts_and_status()
        return
    if args.probe_dry_run:
        run_probe_and_sync(dry_run=True)
        return
    if args.probe_sync:
        run_probe_and_sync(dry_run=False)
        return

    interactive_menu()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n已中斷。")