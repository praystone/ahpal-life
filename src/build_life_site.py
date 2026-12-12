# -*- coding: utf-8 -*-
import html
import json
import os
import tempfile
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "life_wisdom.json"
GUIDES_DIR = ROOT / "guides"
INDEX_PATH = ROOT / "index.html"
SITEMAP_PATH = ROOT / "sitemap.xml"


def atomic_write_utf8(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="\n",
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


BASE_CSS = """
:root {
  --bg: #0f1318;
  --surface: #171d24;
  --surface-2: #1f2730;
  --border: #2c3744;
  --text: #eef2f6;
  --muted: #9aa7b8;
  --accent: #38bdf8;
  --accent-2: #f472b6;
  --sage: #6ee7b7;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: "Noto Sans TC", "Microsoft JhengHei", system-ui, -apple-system, sans-serif;
  background: radial-gradient(circle at 15% 10%, rgba(56,189,248,0.10), transparent 35%),
              radial-gradient(circle at 85% 15%, rgba(244,114,182,0.09), transparent 35%),
              var(--bg);
  color: var(--text);
  line-height: 1.75;
}
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
.wrap { max-width: 1040px; margin: 0 auto; padding: 0 20px; }
header.topbar {
  border-bottom: 1px solid var(--border);
  background: rgba(15,19,24,0.88);
  backdrop-filter: blur(10px);
  position: sticky;
  top: 0;
  z-index: 20;
}
.topbar-inner {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 14px 0;
}
.brand {
  font-weight: 800;
  font-size: 1.15rem;
  letter-spacing: 0.04em;
  color: var(--text);
}
.brand span { color: var(--sage); }
nav.navlinks { display: flex; flex-wrap: wrap; gap: 16px; font-size: 0.92rem; }
nav.navlinks a { color: var(--muted); }
nav.navlinks a:hover { color: var(--text); }
.hero {
  padding: 48px 0 32px;
  border-bottom: 1px solid var(--border);
}
.badge {
  display: inline-block;
  padding: 4px 12px;
  border-radius: 999px;
  font-size: 0.82rem;
  font-weight: 700;
  background: rgba(56,189,248,0.14);
  color: var(--accent);
  border: 1px solid rgba(56,189,248,0.35);
}
.hero h1 { margin: 14px 0 10px; font-size: clamp(1.7rem, 3.2vw, 2.4rem); line-height: 1.3; }
.hero p { margin: 0; color: var(--muted); max-width: 720px; }
.grid-3 {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 18px;
  margin: 28px 0;
}
.card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 20px;
  transition: transform 0.15s ease, border-color 0.15s ease;
}
.card:hover { transform: translateY(-2px); border-color: var(--accent); }
.card-tag {
  display: inline-block;
  font-size: 0.78rem;
  font-weight: 700;
  color: var(--sage);
  background: rgba(110,231,183,0.12);
  padding: 2px 10px;
  border-radius: 999px;
  margin-bottom: 10px;
}
.card h3 { margin: 4px 0 8px; font-size: 1.12rem; }
.card p { margin: 0 0 14px; color: var(--muted); font-size: 0.94rem; }
.meta { font-size: 0.84rem; color: var(--muted); display: flex; gap: 14px; flex-wrap: wrap; }
.btn {
  display: inline-block;
  margin-top: 12px;
  padding: 8px 14px;
  border-radius: 8px;
  background: linear-gradient(135deg, rgba(56,189,248,0.22), rgba(244,114,182,0.20));
  border: 1px solid rgba(56,189,248,0.45);
  color: var(--text);
  font-weight: 700;
  font-size: 0.88rem;
}
.section-title { margin: 36px 0 12px; font-size: 1.35rem; }
.detail-box {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 22px;
  margin: 20px 0;
}
table.mat-table { width: 100%; border-collapse: collapse; margin-top: 10px; }
table.mat-table th, table.mat-table td {
  text-align: left;
  padding: 10px 12px;
  border-bottom: 1px solid var(--border);
  font-size: 0.94rem;
}
table.mat-table th { color: var(--sage); font-weight: 700; }
ol.steps-list, ul.tips-list { padding-left: 22px; margin: 10px 0 0; }
ol.steps-list li, ul.tips-list li { margin-bottom: 10px; }
.pager {
  display: flex;
  justify-content: space-between;
  gap: 12px;
  flex-wrap: wrap;
  margin: 28px 0;
}
footer {
  margin-top: 52px;
  padding: 26px 0 38px;
  border-top: 1px solid var(--border);
  color: var(--muted);
  font-size: 0.88rem;
}
footer .flinks { display: flex; flex-wrap: wrap; gap: 18px; margin-bottom: 10px; }
"""


HEAD_EXTRA = """
    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-8637791667872348" crossorigin="anonymous"></script>
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-XXGG1VTGPB"></script>
<script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){dataLayer.push(arguments);}
    gtag('js', new Date());
    gtag('config', 'G-XXGG1VTGPB');
</script>
"""

def render_header(active: str = "") -> str:
    return f"""
<header class="topbar">
  <div class="wrap topbar-inner">
    <a class="brand" href="/">雅寶<span>生活智慧網</span></a>
    <nav class="navlinks">
      <a href="/#module-storage">收納整理</a>
      <a href="/#module-cleaning">居家清潔</a>
      <a href="/#module-gardening">盆栽綠化</a>
      <a href="/#module-green-home">綠色生活家居</a>
      <a href="https://library.ahpal.com/" target="_blank" rel="noopener">雅寶圖書館</a>
      <a href="https://tools.ahpal.com/" target="_blank" rel="noopener">雅寶工具箱</a>
      <a href="https://www.ahpal.com/" target="_blank" rel="noopener">雅寶主站</a>
    </nav>
  </div>
</header>
"""


def render_footer() -> str:
    return """
<footer>
  <div class="wrap">
    <div class="flinks">
      <a href="https://life.ahpal.com/">生活智慧網首頁</a>
      <a href="https://library.ahpal.com/">雅寶圖書館（食譜與專業教學）</a>
      <a href="https://tools.ahpal.com/">雅寶實用工具箱</a>
      <a href="https://www.ahpal.com/">雅寶社區主站</a>
    </div>
    <div>© 2026 雅寶生活智慧網 (life.ahpal.com) · 頂客工作室 AHPAL OFFICE</div>
  </div>
</footer>
"""


def build_index(book: dict) -> str:
    modules = book.get("modules", [])
    items = book.get("items", [])

    mod_cards = []
    for m in modules:
        mod_cards.append(f"""
        <div class="card" id="module-{html.escape(m['id'])}">
          <div class="card-tag">{html.escape(m['range'])} 篇規劃</div>
          <h3>{html.escape(m['name'])}</h3>
          <p>{html.escape(m['tagline'])}</p>
          <div class="meta"><span>顧問設定：{html.escape(m['persona'])}</span></div>
        </div>
        """)

    item_cards = []
    for it in items:
        item_cards.append(f"""
        <article class="card">
          <div class="card-tag">{html.escape(it['module_label'])} · {html.escape(it['slug'].upper())}</div>
          <h3><a href="/guides/{html.escape(it['slug'])}.html">{html.escape(it['title'])}</a></h3>
          <p>{html.escape(it['hook'])}</p>
          <div class="meta">
            <span>耗時：約 {int(it['duration_minutes'])} 分鐘</span>
            <span>難度：{html.escape(it['difficulty'])}</span>
          </div>
          <a class="btn" href="/guides/{html.escape(it['slug'])}.html">查看完整圖文步驟 →</a>
        </article>
        """)

    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(book['site_title'])}｜收納整理・居家清潔・盆栽綠化・綠色生活家居</title>
  <meta name="description" content="{html.escape(book['site_subtitle'])}">
  <link rel="canonical" href="https://life.ahpal.com/">
  <style>{BASE_CSS}</style>{HEAD_EXTRA}
</head>
<body>
{render_header("home")}
<main class="wrap">
  <section class="hero">
    <span class="badge">LIFE.AHPAL.COM · 12 秒短影音同步知識庫</span>
    <h1>{html.escape(book['site_title'])}</h1>
    <p>{html.escape(book['site_subtitle'])}。用極簡工具、精準比例與可複製 SOP，把租屋空間、廚房浴室、陽台植栽與食材保存一次理順。</p>
  </section>

  <h2 class="section-title">四大核心內容模組</h2>
  <section class="grid-3">
    {''.join(mod_cards)}
  </section>

  <h2 class="section-title">最新上線實戰指南（共 {len(items)} 篇）</h2>
  <section class="grid-3">
    {''.join(item_cards)}
  </section>
</main>
{render_footer()}
</body>
</html>
"""


def build_detail(it: dict) -> str:
    mat_rows = []
    for m in it.get("materials", []):
        mat_rows.append(
            f"<tr><td>{html.escape(m['item'])}</td>"
            f"<td>{html.escape(m['amount'])}</td>"
            f"<td>{html.escape(m['note'])}</td></tr>"
        )

    step_lis = [f"<li>{html.escape(s)}</li>" for s in it.get("steps", [])]
    tip_lis = [f"<li>{html.escape(t)}</li>" for t in it.get("pro_tips", [])]

    yt_block = ""
    yt_id = (it.get("youtube_id") or "").strip()
    if len(yt_id) == 11:
        yt_block = f"""
        <div class="detail-box">
          <h2>12 秒重點短片示範</h2>
          <div style="max-width:420px;aspect-ratio:9/16;margin:12px auto;overflow:hidden;border-radius:10px;">
            <iframe src="https://www.youtube.com/embed/{html.escape(yt_id)}"
              title="{html.escape(it['title'])}"
              style="width:100%;height:100%;border:0;"
              allowfullscreen loading="lazy"></iframe>
          </div>
        </div>
        """

    prev_html = "<span></span>"
    if isinstance(it.get("prev_item"), dict):
        prev_html = f'<a class="btn" href="{html.escape(it["prev_item"]["url"])}">← 上一篇：{html.escape(it["prev_item"]["title"])}</a>'

    next_html = "<span></span>"
    if isinstance(it.get("next_item"), dict):
        next_html = f'<a class="btn" href="{html.escape(it["next_item"]["url"])}">下一篇：{html.escape(it["next_item"]["title"])} →</a>'


    explain_block = ""
    if it.get("explain_points"):
        pts = "".join(f"<li>{html.escape(t)}</li>" for t in it["explain_points"])
        explain_block = f"""
  <section class="detail-box">
    <h2>{html.escape(it.get("explain_title", "先搞懂原理"))}</h2>
    <ul class="tips-list">{pts}</ul>
  </section>
"""

    cta = it.get("tool_cta") or {"label": "前往雅寶工具箱", "url": "https://tools.ahpal.com/"}

    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(it['title'])}｜雅寶生活智慧網</title>
  <meta name="description" content="{html.escape(it['summary'])}">
  <link rel="canonical" href="{html.escape(it['canonical_path'])}">
  <style>{BASE_CSS}</style>{HEAD_EXTRA}
</head>
<body>
{render_header("detail")}
<main class="wrap">
  <section class="hero">
    <span class="badge">{html.escape(it['module_label'])} · {html.escape(it['slug'].upper())}</span>
    <h1>{html.escape(it['title'])}</h1>
    <p>{html.escape(it['summary'])}</p>
    <div class="meta" style="margin-top:12px;">
      <span>預估耗時：{int(it['duration_minutes'])} 分鐘</span>
      <span>難度：{html.escape(it['difficulty'])}</span>
      <span>拍攝／實作場景：{html.escape(it['scene'])}</span>
    </div>
  </section>

  {yt_block}
{explain_block}

  <section class="detail-box">
    <h2>工具與材料清單</h2>
    <table class="mat-table">
      <thead><tr><th>項目</th><th>建議數量／比例</th><th>實戰備註</th></tr></thead>
      <tbody>{''.join(mat_rows)}</tbody>
    </table>
  </section>

  <section class="detail-box">
    <h2>四步驟實作流程</h2>
    <ol class="steps-list">{''.join(step_lis)}</ol>
  </section>

  <section class="detail-box">
    <h2>站長防雷秘訣</h2>
    <ul class="tips-list">{''.join(tip_lis)}</ul>
    <a class="btn" href="{html.escape(cta['url'])}" target="_blank" rel="noopener">{html.escape(cta['label'])} ↗</a>
  </section>

  <div class="pager">
    {prev_html}
    <a class="btn" href="/">回生活智慧網首頁</a>
    {next_html}
  </div>
</main>
{render_footer()}
</body>
</html>
"""


def main() -> int:
    book = json.loads(DATA_PATH.read_text(encoding="utf-8-sig"))
    items = book.get("items", [])
    total = len(items)

    for i, it in enumerate(items):
        it["canonical_path"] = f"https://life.ahpal.com/guides/{it['slug']}.html"
        it["prev_item"] = (
            {"title": items[i - 1]["title"], "url": f"/guides/{items[i - 1]['slug']}.html"}
            if i > 0 else None
        )
        it["next_item"] = (
            {"title": items[i + 1]["title"], "url": f"/guides/{items[i + 1]['slug']}.html"}
            if i < total - 1 else None
        )

    atomic_write_utf8(DATA_PATH, json.dumps(book, ensure_ascii=False, indent=2) + "\n")
    atomic_write_utf8(INDEX_PATH, build_index(book))

    for it in items:
        out_html = GUIDES_DIR / f"{it['slug']}.html"
        atomic_write_utf8(out_html, build_detail(it))

    today = datetime.now().strftime("%Y-%m-%d")
    urls = ["https://life.ahpal.com/", "https://life.ahpal.com/brain-teasers/"] + [it["canonical_path"] for it in items]
    sm_entries = "\n".join(
        f"  <url><loc>{html.escape(u)}</loc><lastmod>{today}</lastmod></url>" for u in urls
    )
    sitemap_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{sm_entries}\n"
        "</urlset>\n"
    )
    atomic_write_utf8(SITEMAP_PATH, sitemap_xml)

    print(f"[OK] 已建立首頁 index.html、{total} 篇詳解頁與 sitemap.xml（共 {len(urls)} 筆 URL）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())