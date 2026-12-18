"""works.json から紹介ページ index.html を作る。

新作を追加するとき:
  1. works.json に作品を足す(id=商品ID, n=個数, first=1個目のスタンプID)
  2. img/<商品ID>/ に main.png と 01.png〜 を入れる
  3. python build.py
"""
import json
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
SITE_URL = "https://nyannyan-stamps.github.io/"
AUTHOR_URL = "https://store.line.me/stickershop/author/2554650/ja"
store = lambda pid: f"https://store.line.me/stickershop/product/{pid}/ja"
works = json.loads((HERE / "works.json").read_text(encoding="utf-8"))
novels = json.loads((HERE / "novels.json").read_text(encoding="utf-8"))
novel_url = lambda nid: f"https://www.alphapolis.co.jp/novel/668521870/{nid}"


def stickers(w, limit=None):
    n = w["n"] if limit is None else min(limit, w["n"])
    return "".join(
        f'<img src="img/{w["id"]}/{k:02d}.png" alt="" loading="lazy">' for k in range(1, n + 1)
    )


def tag(w):
    return f'<span class="tag">{w["tag"]}</span>' if w.get("tag") else ""


feature, rest = works[0], works[1:]
cats = ["すべて"] + sorted({w["cat"] for w in rest}, key=["猫", "犬", "花火", "お花", "ごはん"].index)

cards = "\n".join(f'''
    <article class="card" data-cat="{escape(w["cat"])}">
      {tag(w)}
      <img class="main" src="img/{w["id"]}/main.png" alt="{escape(w["name"])}" loading="lazy">
      <h3>{escape(w["name"])}</h3>
      <p class="meta">{escape(w["cat"])} ・ {w["n"]}個入り</p>
      <p class="desc">{escape(w["desc"])}</p>
      <details>
        <summary>スタンプを全部見る</summary>
        <div class="grid">{stickers(w)}</div>
      </details>
      <a class="btn" href="{store(w["id"])}" target="_blank" rel="noopener">LINE STOREで見る</a>
    </article>''' for w in rest)

def cover(n):
    if n.get("cover"):
        return f'<img class="cover" src="{n["cover"]}" alt="{escape(n["title"])}" loading="lazy">'
    return f'<div class="cover blank"><span>{escape(n["title"])}</span></div>'


ncards = "\n".join(f'''
    <a class="ncard" href="{novel_url(n["id"])}" target="_blank" rel="noopener">
      {cover(n)}
      <h3>{escape(n["title"])}</h3>
      <p class="meta">{escape(n["genre"])}</p>
      <p class="desc">{escape(n["desc"])}</p>
      <span class="more">読んでみる →</span>
    </a>''' for n in novels["works"])

chips = "".join(
    f'<button class="chip{" on" if i == 0 else ""}" data-cat="{escape(c)}">{escape(c)}</button>'
    for i, c in enumerate(cats)
)

html = f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>nyannyan の写真LINEスタンプ</title>
<meta name="description" content="実際に出会った猫・花火・お花をLINEスタンプにしました。nyannyan のスタンプ一覧です。">
<meta property="og:title" content="nyannyan の写真LINEスタンプ">
<meta property="og:description" content="実際に出会った猫・花火・お花をLINEスタンプにしました。">
<meta property="og:image" content="{SITE_URL}catalog.png">
<meta property="og:url" content="{SITE_URL}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="img/{rest[0]["id"]}/main.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700&display=swap" rel="stylesheet">
<style>
  :root {{ --bg:#FFF6E9; --ink:#4A3B2F; --sub:#8A6E57; --line:#F0DCC2; --pink:#E8546B; --green:#06C755; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--bg); color:var(--ink);
    font-family:"Zen Maru Gothic","Hiragino Maru Gothic ProN","Yu Gothic",sans-serif; line-height:1.7; }}
  .wrap {{ max-width:1040px; margin:0 auto; padding:0 20px; }}
  header {{ text-align:center; padding:56px 0 28px; }}
  header h1 {{ font-size:clamp(28px,5vw,44px); margin:0; }}
  header h1 span {{ display:inline-block; }}
  header p {{ color:var(--sub); margin:8px 0 22px; }}
  .btn {{ display:inline-block; background:var(--green); color:#fff; text-decoration:none; font-weight:700;
    padding:12px 26px; border-radius:999px; transition:transform .15s, box-shadow .15s; }}
  .btn:hover {{ transform:translateY(-2px); box-shadow:0 6px 14px rgba(6,199,85,.3); }}
  .tag {{ position:absolute; top:14px; left:14px; background:var(--pink); color:#fff; font-weight:700;
    font-size:14px; padding:2px 14px; border-radius:999px; }}
  .feature {{ position:relative; background:#fff; border:3px solid #F3C9A8; border-radius:28px;
    padding:28px; display:grid; grid-template-columns:240px 1fr; gap:28px; align-items:center; }}
  .feature .catch {{ color:var(--pink); font-weight:700; margin:0; }}
  .feature h2 {{ margin:2px 0 6px; font-size:clamp(22px,3.4vw,30px); }}
  .feature .strip {{ display:grid; grid-template-columns:repeat(8,1fr); gap:6px; margin:14px 0 18px; }}
  .feature .strip img {{ width:100%; }}
  .feature .main {{ width:100%; }}
  h2.section {{ text-align:center; margin:56px 0 14px; font-size:26px; }}
  .chips {{ display:flex; gap:8px; justify-content:center; flex-wrap:wrap; margin-bottom:22px; }}
  .chip {{ font:inherit; border:2px solid var(--line); background:#fff; color:var(--ink); border-radius:999px;
    padding:4px 18px; cursor:pointer; }}
  .chip.on {{ background:var(--ink); border-color:var(--ink); color:#fff; }}
  .cards {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(290px,1fr)); gap:20px; }}
  .card {{ position:relative; background:#fff; border:2px solid var(--line); border-radius:22px; padding:22px;
    text-align:center; display:flex; flex-direction:column; }}
  .card .main {{ width:180px; height:180px; object-fit:contain; margin:6px auto 4px; }}
  .card h3 {{ margin:6px 0 0; font-size:21px; }}
  .meta {{ color:var(--sub); font-size:14px; margin:0; }}
  .desc {{ margin:8px 0 12px; }}
  details {{ margin:0 0 16px; text-align:left; }}
  summary {{ cursor:pointer; color:var(--sub); font-size:14px; text-align:center; }}
  .grid {{ display:grid; grid-template-columns:repeat(4,1fr); gap:6px; margin-top:12px; }}
  .grid img {{ width:100%; }}
  .card .btn {{ margin-top:auto; }}
  .card.hide {{ display:none; }}
  .novel {{ background:#fff; border:2px solid var(--line); border-radius:28px; padding:28px; text-align:center; }}
  .novel .lead {{ color:var(--sub); margin:0 0 20px; }}
  .ncards {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(200px,1fr)); gap:18px; margin-bottom:24px; }}
  .ncard {{ display:flex; flex-direction:column; text-decoration:none; color:var(--ink); background:var(--bg);
    border-radius:18px; padding:16px; transition:transform .15s, box-shadow .15s; }}
  .ncard:hover {{ transform:translateY(-3px); box-shadow:0 6px 16px rgba(74,59,47,.12); }}
  .cover {{ width:100%; aspect-ratio:500/711; object-fit:cover; border-radius:10px; }}
  .cover.blank {{ display:flex; align-items:center; justify-content:center; padding:16px; font-weight:700;
    font-size:22px; writing-mode:vertical-rl; letter-spacing:.15em;
    background:linear-gradient(160deg,#F7D9C4,#F3C9A8); color:var(--ink); }}
  .ncard h3 {{ margin:10px 0 0; font-size:18px; }}
  .ncard .desc {{ font-size:14px; margin:6px 0 10px; }}
  .ncard .more {{ margin-top:auto; color:var(--pink); font-weight:700; font-size:14px; }}
  .btn.ink {{ background:var(--ink); }}
  .btn.ink:hover {{ box-shadow:0 6px 14px rgba(74,59,47,.3); }}
  footer {{ text-align:center; color:var(--sub); font-size:13px; padding:56px 0 40px; }}
  @media (max-width:640px) {{
    .feature {{ grid-template-columns:1fr; text-align:center; padding:22px; }}
    .feature .main {{ width:200px; margin:0 auto; }}
    .feature .strip {{ grid-template-columns:repeat(4,1fr); }}
  }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <h1><span>nyannyan の</span><span>写真LINEスタンプ</span></h1>
    <p>実際に出会った猫・花火・お花を、そのままスタンプにしました。</p>
    <a class="btn" href="{AUTHOR_URL}" target="_blank" rel="noopener">LINE STOREで全作品を見る</a>
  </header>

  <section class="feature">
    {tag(feature)}
    <img class="main" src="img/{feature["id"]}/main.png" alt="{escape(feature["name"])}">
    <div>
      <p class="catch">{escape(feature.get("catch", ""))}</p>
      <h2>{escape(feature["name"])}</h2>
      <p class="meta">{escape(feature["cat"])} ・ {feature["n"]}個入り</p>
      <p>{escape(feature["desc"])}</p>
      <div class="strip">{stickers(feature, 8)}</div>
      <a class="btn" href="{store(feature["id"])}" target="_blank" rel="noopener">LINE STOREで見る</a>
    </div>
  </section>

  <h2 class="section">ほかのスタンプ</h2>
  <div class="chips">{chips}</div>
  <div class="cards">{cards}
  </div>

  <h2 class="section">小説も書いています</h2>
  <section class="novel">
    <p class="lead">アルファポリスで「{escape(novels["pen"])}」として書いています。<br>{escape(novels["intro"])}</p>
    <div class="ncards">{ncards}
    </div>
    <a class="btn ink" href="{novels["author_url"]}" target="_blank" rel="noopener">ほかの作品もアルファポリスで読む</a>
  </section>

  <footer>
    © nyannyan ・ 各スタンプはLINE STOREで販売しています ・ 小説はアルファポリスで公開中
  </footer>
</div>
<script>
  document.querySelectorAll(".chip").forEach(chip => chip.addEventListener("click", () => {{
    document.querySelectorAll(".chip").forEach(c => c.classList.toggle("on", c === chip));
    const cat = chip.dataset.cat;
    document.querySelectorAll(".card").forEach(card =>
      card.classList.toggle("hide", cat !== "すべて" && card.dataset.cat !== cat));
  }}));
</script>
</body>
</html>
'''
(HERE / "index.html").write_text(html, encoding="utf-8")
print("saved", HERE / "index.html")
