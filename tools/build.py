"""Builds the five static pages of the Sương demo site.

The site itself is plain HTML/CSS/JS. This script only exists so the header,
footer and image markup stay identical on every page. Run:  python3 tools/build.py
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "assets" / "img"
SITE_URL = "https://xbaox.github.io/suong-cafe/"

NAV = [
    ("index.html", "Home", "Start here"),
    ("menu.html", "Menu", "Coffee & bánh mì"),
    ("story.html", "Our story", "Since 2019"),
    ("catering.html", "Catering", "For offices"),
    ("visit.html", "Visit", "Hours & map"),
]

HOURS_ROWS = [
    (2, "Tuesday", "7:30am – 5pm"),
    (3, "Wednesday", "7:30am – 5pm"),
    (4, "Thursday", "7:30am – 5pm"),
    (5, "Friday", "7:30am – 5pm"),
    (6, "Saturday", "8:30am – 5pm"),
    (0, "Sunday", "9am – 4pm"),
    (1, "Monday", "Closed, roasting day"),
]


def img(name, alt, sizes="100vw", eager=False, cls=""):
    small, large = IMG / f"{name}-800.jpg", IMG / f"{name}-1600.jpg"
    w, h = Image.open(large).size
    sw = Image.open(small).size[0]
    loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return (
        f'<img{c} src="assets/img/{name}-1600.jpg" '
        f'srcset="assets/img/{name}-800.jpg {sw}w, assets/img/{name}-1600.jpg {w}w" '
        f'sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" {loading} decoding="async">'
    )


def hours_table():
    rows = "\n".join(
        f'        <tr data-day="{d}"><th scope="row">{name}</th><td>{t}</td></tr>' for d, name, t in HOURS_ROWS
    )
    return f'<table class="hours">\n      <caption class="visually-hidden">Opening hours</caption>\n{rows}\n      </table>'


MAP_SVG = """<svg viewBox="0 0 560 360" role="img" aria-labelledby="map-t">
  <title id="map-t">Map: Sương is on the north side of Dundas Street West, just east of Ossington Avenue. Trinity Bellwoods Park is a few blocks east.</title>
  <rect width="560" height="360" fill="#e7dcc8"/>
  <g fill="#ddd0b8">
    <rect x="20" y="20" width="150" height="120" rx="3"/><rect x="200" y="20" width="130" height="120" rx="3"/>
    <rect x="360" y="20" width="180" height="120" rx="3"/><rect x="20" y="200" width="150" height="140" rx="3"/>
    <rect x="200" y="200" width="130" height="140" rx="3"/>
  </g>
  <rect x="360" y="200" width="180" height="140" rx="3" fill="#cdd3b4"/>
  <g fill="none" stroke="#f4ecdf" stroke-linecap="round">
    <path d="M0 170 H560" stroke-width="22"/>
    <path d="M185 0 V360" stroke-width="14"/>
    <path d="M345 0 V360" stroke-width="10"/>
  </g>
  <path d="M0 170 H560" stroke="#a33f27" stroke-width="1.5" stroke-dasharray="6 7" opacity=".55"/>
  <g font-family="Be Vietnam Pro, sans-serif" font-size="11" letter-spacing="1.6" fill="#7a6858" font-weight="600">
    <text x="420" y="166">DUNDAS ST W</text>
    <text x="40" y="166">DUNDAS ST W</text>
    <text x="191" y="300" transform="rotate(-90 191 300)">OSSINGTON AVE</text>
    <text x="350" y="92" transform="rotate(-90 350 92)">SHAW ST</text>
    <text x="388" y="276" fill="#6d7752">TRINITY BELLWOODS</text>
    <text x="388" y="292" fill="#6d7752">PARK</text>
  </g>
  <g font-family="Be Vietnam Pro, sans-serif" font-size="10.5" fill="#a33f27" font-weight="600">
    <rect x="206" y="181" width="56" height="18" rx="9" fill="#f4ecdf" stroke="#a33f27" stroke-width="1"/>
    <text x="214" y="194">505 car</text>
  </g>
  <g class="pin">
    <path d="M232 150 c0-14 10-24 22-24 s22 10 22 24 c0 16-22 30-22 30 s-22-14-22-30z" fill="#241812"/>
    <circle cx="254" cy="149" r="7" fill="#e8cd8f"/>
  </g>
  <g font-family="Newsreader, Georgia, serif" font-style="italic" font-size="20" fill="#241812">
    <text x="282" y="140">Sương</text>
  </g>
</svg>"""

PHIN_SVG = """<svg class="phin" viewBox="0 0 180 200" role="img" aria-label="A phin filter dripping coffee into a glass of condensed milk">
  <defs>
    <clipPath id="glass-in"><path d="M64 112 H116 L111 188 H69 Z"/></clipPath>
  </defs>
  <g class="steam" fill="none" stroke="#7a6858" stroke-width="1.4" stroke-linecap="round">
    <path d="M82 38 c-6 -6 6 -10 0 -16 s6 -10 0 -16"/>
    <path d="M98 38 c-6 -6 6 -10 0 -16 s6 -10 0 -16"/>
  </g>
  <g clip-path="url(#glass-in)">
    <rect x="60" y="172" width="60" height="20" fill="#e8cd8f"/>
    <rect class="coffee" x="60" y="122" width="60" height="50" fill="#3a2419"/>
  </g>
  <path d="M60 108 H120 L114 192 H66 Z" fill="none" stroke="#241812" stroke-width="1.6" stroke-linejoin="round"/>
  <path d="M70 126 L68 178" stroke="#fff" stroke-width="2" opacity=".35" stroke-linecap="round"/>
  <g>
    <circle class="drop" cx="90" cy="104" r="2.4" fill="#3a2419"/>
    <circle class="drop" cx="90" cy="104" r="2.4" fill="#3a2419"/>
    <circle class="drop" cx="90" cy="104" r="2.4" fill="#3a2419"/>
  </g>
  <g fill="#f4ecdf" stroke="#241812" stroke-width="1.6" stroke-linejoin="round">
    <path d="M66 60 H114 L110 96 H70 Z"/>
    <rect x="46" y="94" width="88" height="7" rx="2"/>
    <rect x="62" y="50" width="56" height="10" rx="3"/>
    <rect x="84" y="42" width="12" height="8" rx="2"/>
  </g>
  <path d="M72 70 H108 M73 80 H107" stroke="#241812" stroke-width="1" opacity=".25"/>
</svg>"""


def layout(page, title, description, body):
    nav_items = "\n".join(
        f'          <li><a href="{href}"{" aria-current=\"page\"" if href == page else ""}>{label}</a></li>'
        for href, label, _ in NAV[1:]
    )
    sheet_items = "\n".join(
        f'      <li><a href="{href}"{" aria-current=\"page\"" if href == page else ""}>{label} <small>{sub}</small></a></li>'
        for href, label, sub in NAV
    )
    canonical = SITE_URL + ("" if page == "index.html" else page)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#f4ecdf">
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:image" content="{SITE_URL}assets/img/og.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <link rel="preload" href="assets/fonts/newsreader-normal-300-700-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="assets/fonts/bevietnampro-normal-400-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="assets/css/fonts.css">
  <link rel="stylesheet" href="assets/css/site.css">
  <script>document.documentElement.classList.add("js");</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>

<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Sương, home">
      <span class="brand-name">Sương</span>
      <span class="brand-sub">cà phê · Dundas West</span>
    </a>
    <nav class="nav" aria-label="Main">
      <ul>
{nav_items}
      </ul>
    </nav>
    <p class="status mt-0" data-status style="margin:0"><span class="dot" aria-hidden="true"></span><span data-status-text>Tue–Sun from 7:30am</span></p>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="sheet"><span class="bars" aria-hidden="true"></span><span data-label>Menu</span></button>
  </div>
</header>

<div class="sheet" id="sheet" aria-hidden="true">
  <nav aria-label="Mobile">
    <ul>
{sheet_items}
    </ul>
  </nav>
  <div class="sheet-foot">
    <p class="status" data-status style="display:inline-flex;margin:0 0 10px"><span class="dot" aria-hidden="true"></span><span data-status-text>Tue–Sun from 7:30am</span></p>
    <p style="margin:0">Dundas St W at Ossington · <a href="tel:+14165550193">(416) 555-0193</a></p>
  </div>
</div>

<main id="main">
{body}
</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand">
        <span class="brand-name">Sương</span>
        <p>Vietnamese coffee and bánh mì on Dundas West. Dripped slowly, served cold or hot, never in a hurry.</p>
      </div>
      <div>
        <h4>Hours</h4>
        <ul class="foot-hours">
          <li><span>Tue – Fri</span><span>7:30 – 5</span></li>
          <li><span>Saturday</span><span>8:30 – 5</span></li>
          <li><span>Sunday</span><span>9 – 4</span></li>
          <li><span>Monday</span><span>closed</span></li>
        </ul>
      </div>
      <div>
        <h4>Find us</h4>
        <ul>
          <li>Dundas St W at Ossington</li>
          <li>Toronto, Ontario</li>
          <li><a href="tel:+14165550193">(416) 555-0193</a></li>
        </ul>
      </div>
      <div>
        <h4>Pages</h4>
        <ul>
          <li><a href="menu.html">Menu</a></li>
          <li><a href="story.html">Our story</a></li>
          <li><a href="catering.html">Catering</a></li>
          <li><a href="visit.html">Visit</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-bottom">
      <p class="concept" style="margin:0">Sương is a fictional café. This is a concept site, designed and built by Bao in Toronto. Want one for your business? <button type="button" class="copy-mail" data-copy="zabaonguen03@gmail.com"><span>zabaonguen03@gmail.com</span><svg viewBox="0 0 24 24" aria-hidden="true"><path class="back" d="M5.6 15.4A2.6 2.6 0 0 1 3 12.8V5.6A2.6 2.6 0 0 1 5.6 3h7.2a2.6 2.6 0 0 1 2.6 2.6"/><rect class="front" x="8.6" y="8.6" width="12.4" height="12.4" rx="2.9"/><path class="tick" d="m5 12.6 4.6 4.6L19 7.4"/></svg><i role="status"></i></button></p>
      <p style="margin:0">Photos: Unsplash photographers, credited in the repository.</p>
    </div>
  </div>
</footer>

<script src="assets/js/site.js" defer></script>
</body>
</html>
"""


# ---------------------------------------------------------------- pages

HOME = f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <span class="label label--red">Cà phê · Bánh mì · Dundas West</span>
      <h1><span class="line">Vietnamese coffee,</span> <span class="line"><em>dripped slowly</em></span> <span class="line">on Dundas West.</span></h1>
      <p class="lede">Dark robusta from the Central Highlands, brewed one phin at a time and poured over ice and condensed milk. Bánh mì on bread Khoa bakes before we open.</p>
      <div class="hero-actions">
        <a class="btn" href="menu.html">See the menu <span class="arrow" aria-hidden="true">→</span></a>
        <a class="btn btn--ghost" href="visit.html">Hours &amp; directions</a>
      </div>
    </div>
    <figure class="hero-figure">
      <div class="photo">{img("hero", "A tall glass of iced Vietnamese coffee with condensed milk, plants behind it", "(min-width: 900px) 45vw, 100vw", eager=True)}</div>
      <div class="hero-note" aria-hidden="false">
        {PHIN_SVG}
        <p><span class="timer" data-phin-timer>4:00</span><br>That's how long a phin takes. We don't rush it.</p>
      </div>
    </figure>
  </div>
</section>

<section class="section--tight" style="padding-top:0">
  <div class="wrap">
    <div class="facts reveal">
      <div class="fact"><span class="n">01</span><p class="mt-0" style="margin:0"><strong>Trà đá is free</strong><span>Iced jasmine tea with anything you order. That's how it works back home.</span></p></div>
      <div class="fact"><span class="n">02</span><p class="mt-0" style="margin:0"><strong>Roasted here on Mondays</strong><span>Linh's dad roasts every Monday. It's why we're closed that day.</span></p></div>
      <div class="fact"><span class="n">03</span><p class="mt-0" style="margin:0"><strong>Ít ngọt? Sure.</strong><span>Every drink can be made less sweet. Just say so at the counter.</span></p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head reveal">
      <div>
        <span class="label">Where to start</span>
        <h2 style="margin-top:14px">Three cups worth <em>crossing town</em> for.</h2>
      </div>
      <p class="lede">If it's your first time, get the sữa đá. If it's your second, try the salt coffee. Egg coffee is for when you have twenty minutes and nowhere to be.</p>
    </div>
    <div class="drinks">
      <article class="drink reveal">
        <div class="photo">{img("sua-da", "Iced coffee with condensed milk on a wooden table", "(min-width: 760px) 33vw, 100vw")}</div>
        <header><h3 class="vn">Cà phê sữa đá</h3><span class="price">$6.25</span></header>
        <span class="en">Iced coffee, condensed milk</span>
        <p>The one everybody orders. Strong, dark and sweet, and it gets better as the ice melts.</p>
      </article>
      <article class="drink reveal" data-delay="1">
        <div class="photo">{img("muoi", "Layered iced coffee topped with salted cream", "(min-width: 760px) 33vw, 100vw")}</div>
        <header><h3 class="vn">Cà phê muối</h3><span class="price">$7.25</span></header>
        <span class="en">Salted cream coffee</span>
        <p>From Huế. Black coffee under a cap of lightly salted cream. Don't stir it right away.</p>
      </article>
      <article class="drink reveal" data-delay="2">
        <div class="photo">{img("trung", "Vietnamese egg coffee in a cup with a pattern in the foam", "(min-width: 760px) 33vw, 100vw")}</div>
        <header><h3 class="vn">Cà phê trứng</h3><span class="price">$7.75</span></header>
        <span class="en">Egg coffee, hot</span>
        <p>Yolk whipped with condensed milk until it tastes like tiramisu, spooned over hot phin coffee. Hanoi's best idea.</p>
      </article>
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap split">
    <div class="photo reveal">{img("banhmi-board", "A bánh mì with grilled pork, herbs and pickles on a dark board", "(min-width: 900px) 50vw, 100vw")}</div>
    <div class="reveal" data-delay="1">
      <span class="label">Bánh mì</span>
      <h2 style="margin:14px 0 18px">The bread is <em>the whole point.</em></h2>
      <p class="lede">Khoa starts at five. Rice flour in the dough keeps the crust thin enough to shatter and the inside light. When the last tray is gone, that's it for the day. Usually around two.</p>
      <ul class="mini-menu">
        <li><span class="name">Thịt nướng <span class="desc">Lemongrass grilled pork, pickles, chili</span></span><span class="price">$12.50</span></li>
        <li><span class="name">Xíu mại <span class="desc">Pork meatballs in tomato sauce</span></span><span class="price">$13.00</span></li>
        <li><span class="name">Chay <span class="desc">Lemongrass tofu, mushroom pâté</span></span><span class="price">$11.50</span></li>
      </ul>
      <a class="link-arrow" href="menu.html#banh-mi">Full bánh mì menu →</a>
    </div>
  </div>
</section>

<section class="section section--night">
  <div class="wrap quote reveal">
    <span class="label">Why Sương</span>
    <blockquote>
      <p>“Sương means the mist that sits on Đà Lạt before the sun gets to it. My dad drank his first coffee in it every morning, on a plastic stool outside our house. <em>I wanted a place that feels like that hour.</em>”</p>
    </blockquote>
    <div class="who">
      <span class="monogram" style="width:48px;height:48px;margin:0;font-size:1.4rem;border-radius:50%">L</span>
      <p style="margin:0">Linh Trần<span>Owner, since the farmers' market days</span></p>
    </div>
    <p style="margin-top:32px"><a class="link-arrow" href="story.html">Read how it started →</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap visit">
    <div class="reveal">
      <span class="label">Visit</span>
      <p class="address">Dundas St W, two doors east of Ossington. Look for the green awning.</p>
      <p class="status" data-status style="display:inline-flex;margin:0 0 24px"><span class="dot" aria-hidden="true"></span><span data-status-text>Tue–Sun from 7:30am</span></p>
      {hours_table()}
      <p style="margin-top:28px"><a class="btn" href="visit.html">Directions &amp; questions <span class="arrow" aria-hidden="true">→</span></a></p>
    </div>
    <div class="reveal" data-delay="1">
      <div class="map">{MAP_SVG}</div>
      <p class="muted" style="font-size:.85rem;margin-top:12px">The 505 streetcar stops right outside. Bike racks by the door.</p>
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap cta-band reveal">
    <h2>Coffee for the <em>whole office</em>, by the litre.</h2>
    <div class="actions">
      <a class="btn" href="catering.html">Catering &amp; orders <span class="arrow" aria-hidden="true">→</span></a>
    </div>
  </div>
</section>
"""


def item(name, en, price, desc, tags=""):
    tag_html = "".join(f'<span class="tag{" tag--new" if t == "New" else ""}">{t}</span>' for t in tags.split(",") if t)
    return f"""        <li class="item">
          <div class="item-top"><span class="item-name">{name}<span class="en">{en}</span>{tag_html}</span><span class="leader" aria-hidden="true"></span><span class="item-price">{price}</span></div>
          <p>{desc}</p>
        </li>"""


MENU = f"""
<section class="page-head">
  <div class="wrap">
    <span class="label label--red">Menu</span>
    <h1>What we <em>pour</em> and what we bake.</h1>
    <p class="lede">All coffee is brewed in a phin, one cup at a time, with beans we roast ourselves. It takes a few minutes. Grab a seat and we'll bring it over.</p>
  </div>
</section>

<nav class="menu-tabs" aria-label="Menu sections">
  <div class="wrap">
    <a href="#coffee" class="is-active">Coffee</a>
    <a href="#not-coffee">Not coffee</a>
    <a href="#banh-mi">Bánh mì</a>
    <a href="#sweets">Sweets</a>
  </div>
</nav>

<section class="menu-section" id="coffee">
  <div class="wrap menu-layout">
    <div class="photo reveal">{img("black-coffee", "Iced black coffee in a short glass next to a small milk jug on a wooden table", "(min-width: 900px) 300px, 100vw")}</div>
    <div>
      <div class="menu-section-head reveal">
        <h2>Coffee</h2>
        <p>Our house blend is mostly robusta from Đắk Lắk with a little arabica from Lâm Đồng. Strong on purpose.</p>
      </div>
      <ul class="items reveal">
{item("Cà phê sữa đá", "iced, condensed milk", "$6.25", "Our most ordered drink. Ask for it ít ngọt if you like it less sweet.")}
{item("Cà phê đen đá", "iced black", "$5.50", "Just coffee and ice. A spoon of sugar on the side if you want it.")}
{item("Bạc xỉu", "more milk than coffee", "$6.50", "Condensed milk, fresh milk and a short pour of phin. A good first cup.")}
{item("Cà phê muối", "salted cream", "$7.25", "Huế style. Black coffee under lightly salted whipped cream.")}
{item("Cà phê trứng", "egg coffee", "$7.75", "Egg yolk whipped with condensed milk over hot coffee. Hot only, served in a bowl of warm water.")}
{item("Cà phê cốt dừa", "coconut coffee", "$7.75", "Blended with coconut cream and ice. Tastes like summer in Hội An.", "New")}
{item("Phin nóng", "hot, at your table", "$5.75", "We bring the phin on top of your cup and you watch it drip. Add condensed milk for $0.50.")}
      </ul>
      <div class="note-card reveal"><p>Oat milk instead of fresh milk is $0.75. Condensed milk is condensed milk; we don't have a vegan one we like yet.</p></div>
    </div>
  </div>
</section>

<section class="menu-section" id="not-coffee">
  <div class="wrap menu-layout">
    <div class="photo reveal">{img("tea", "Two iced teas on a patterned tile table", "(min-width: 900px) 300px, 100vw")}</div>
    <div>
      <div class="menu-section-head reveal">
        <h2>Not coffee</h2>
        <p>For the friend who came along anyway.</p>
      </div>
      <ul class="items reveal">
{item("Trà đá", "iced jasmine tea", "free", "With anything you order. Refills too.")}
{item("Trà tắc", "kumquat iced tea", "$5.50", "Black tea, kumquat, a little honey. Sour first, sweet after.")}
{item("Chanh muối", "salted lime soda", "$5.75", "Limes we salt and keep for a month, topped with soda. Better than it sounds.")}
{item("Sữa đậu nành lá dứa", "pandan soy milk", "$5.25", "Made here every morning. Hot or cold.", "V")}
      </ul>
    </div>
  </div>
</section>

<section class="menu-section" id="banh-mi">
  <div class="wrap menu-layout">
    <div class="photo reveal">{img("banhmi-basket", "A bánh mì wrapped in paper in a woven basket", "(min-width: 900px) 300px, 100vw")}</div>
    <div>
      <div class="menu-section-head reveal">
        <h2>Bánh mì</h2>
        <p>Every bánh mì comes with pickled daikon and carrot, cucumber, cilantro and fresh chili. Tell us if you don't want the chili. Served until the bread runs out.</p>
      </div>
      <ul class="items reveal">
{item("Thịt nướng", "lemongrass pork", "$12.50", "Pork shoulder marinated overnight in lemongrass and fish sauce, grilled to order.")}
{item("Xíu mại", "meatballs", "$13.00", "Soft pork meatballs in tomato sauce, with a little cup of the sauce for dipping.")}
{item("Gà xé", "shredded chicken", "$12.00", "Poached chicken, scallion oil, a smear of house pâté.")}
{item("Chay", "lemongrass tofu", "$11.50", "Crispy tofu, mushroom pâté, vegan mayo. Nobody misses the meat.", "V")}
{item("Ốp la", "fried egg, mornings", "$9.50", "Two runny eggs, Maggi, cucumber and chili. Until 11am.")}
      </ul>
    </div>
  </div>
</section>

<section class="menu-section" id="sweets">
  <div class="wrap menu-layout">
    <div class="photo reveal">{img("interior-long", "A barista making coffee behind a long wooden counter", "(min-width: 900px) 300px, 100vw")}</div>
    <div>
      <div class="menu-section-head reveal">
        <h2>Sweets</h2>
        <p>Small things to go with your coffee. Most of them are Linh's mom's recipes.</p>
      </div>
      <ul class="items reveal">
{item("Bánh bò nướng", "pandan honeycomb cake", "$4.50", "Green, bouncy, full of little holes. One slice is never enough.", "GF")}
{item("Bánh flan", "caramel custard", "$5.25", "Classic flan with a spoon of black coffee poured over at the table.", "GF")}
{item("Chè ba màu", "three-colour dessert", "$6.50", "Mung bean, red bean, pandan jelly and coconut milk over shaved ice. Weekends only.", "GF,V")}
      </ul>
      <div class="note-card reveal"><p><strong>V</strong> vegan · <strong>GF</strong> no gluten in the recipe, but our kitchen is small and full of bread. Tell us about allergies and we'll walk you through it.</p></div>
    </div>
  </div>
</section>
"""

STORY = f"""
<section class="page-head">
  <div class="wrap">
    <span class="label label--red">Our story</span>
    <h1>A table at a market, <em>then a door</em> on Dundas.</h1>
    <p class="lede">Sương is run by Linh, her dad and a baker named Khoa. Here is how three people and one very old phin ended up on Dundas West.</p>
  </div>
</section>

<div class="wrap">
  <div class="photo wide-photo reveal">{img("phin-table", "A phin filter on a glass of coffee next to iced tea and yellow flowers, outside", "100vw")}</div>
</div>

<section class="section">
  <div class="wrap story-grid">
    <div class="prose reveal">
      <p>I moved to Toronto in 2014 for school with two suitcases, and one of them had a dented aluminium phin and a kilo of my dad's coffee in it. For a long time that was my whole kitchen. My roommates thought I was making tar.</p>
      <p>The coffee here was good, just never the coffee I grew up with. Vietnamese coffee is supposed to be thick and bitter and a bit too sweet, and you're supposed to sit with it. Nobody was selling it like that, so in 2019 I started selling it myself, from a folding table at a Saturday farmers' market. Forty cups on a good day. Eleven on the day it rained.</p>
      <h2>Then my dad came over</h2>
      <p>Bố retired in 2021 and moved here to be closer to us. He'd roasted coffee for neighbours in Đà Lạt for years, just because he liked doing it, and within a month he had a small drum roaster in the garage and a lot of opinions about my beans. He was right about most of them.</p>
      <p>Khoa I met at the market. He was selling bánh mì two tables down and his bread was better than anything I'd had outside Saigon. We started swapping coffee for sandwiches and, after about a year of that, figured we should just share a roof.</p>
      <h2>The shop</h2>
      <p>We opened on Dundas West in the spring of 2023. Twenty-two seats, one long bench, a counter my dad built and a green awning you can see from Ossington. The stools by the window are low on purpose. If you've been to Vietnam you'll know why.</p>
      <p>We're closed on Mondays because that's when Bố roasts. The whole block smells like it. Nobody has complained yet.</p>
      <p style="font-family:var(--serif);font-style:italic;font-size:1.3rem;margin-top:1.6em">Linh</p>
    </div>
    <aside class="story-aside reveal" data-delay="1">
      <span class="label">So far</span>
      <ul class="timeline" style="margin-top:14px">
        <li><span class="yr">2014</span><span>Linh arrives in Toronto with a phin in her suitcase.</span></li>
        <li><span class="yr">2019</span><span>Saturday table at a farmers' market. Forty cups on a good day.</span></li>
        <li><span class="yr">2021</span><span>Bố starts roasting in the garage.</span></li>
        <li><span class="yr">2023</span><span>The shop on Dundas West opens.</span></li>
        <li><span class="yr">Today</span><span>About 400 phins a week, still one at a time.</span></li>
      </ul>
    </aside>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section-head reveal">
      <div><span class="label">Who's behind the counter</span><h2 style="margin-top:14px">Three people, <em>one</em> phin each.</h2></div>
    </div>
    <div class="people">
      <article class="person reveal">
        <div class="monogram">L</div>
        <h3>Linh Trần</h3><span class="role">Owner, coffee</span>
        <p>Grew up in Đà Lạt. Will tell you exactly how much condensed milk is too much (there is no such amount).</p>
      </article>
      <article class="person reveal" data-delay="1">
        <div class="monogram monogram--b">M</div>
        <h3>Minh Trần</h3><span class="role">Roaster, Linh's dad</span>
        <p>Roasts every Monday in small batches. Doesn't speak much English, but he'll pour you a cup to taste if you come by.</p>
      </article>
      <article class="person reveal" data-delay="2">
        <div class="monogram monogram--c">K</div>
        <h3>Khoa Lê</h3><span class="role">Baker, bánh mì</span>
        <p>In at five, done by two. Has been perfecting the same baguette recipe since 2017 and is still not happy with it.</p>
      </article>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split split--flip">
    <div class="photo reveal">{img("street-pour", "A man pouring coffee from a kettle at a street-side stall in Vietnam", "(min-width: 900px) 50vw, 100vw")}</div>
    <div class="reveal" data-delay="1">
      <span class="label">The coffee</span>
      <h2 style="margin:14px 0 18px">Robusta, and <em>proud of it.</em></h2>
      <p class="lede">Most cafés hide robusta. We build everything around it. It has twice the caffeine of arabica, a cocoa-dark bitterness and enough body to stand up to condensed milk and a full glass of ice.</p>
      <p>Our green beans come from two family farms in Đắk Lắk and Lâm Đồng. Bố roasts them darker than you'd expect, with a little butter at the end the way it's done back home.</p>
    </div>
  </div>
</section>
"""

CATERING = f"""
<section class="page-head">
  <div class="wrap">
    <span class="label label--red">Catering</span>
    <h1>Bring Sương to <em>the office.</em></h1>
    <p class="lede">Phin coffee by the litre and trays of bánh mì for meetings, birthdays and Fridays that need help. Pick up or we'll drop it off nearby.</p>
  </div>
</section>

<div class="wrap">
  <div class="photo wide-photo reveal">{img("banhmi-tray", "A tray of bánh mì sandwiches lined up close together", "100vw")}</div>
</div>

<section class="section">
  <div class="wrap">
    <div class="packages">
      <article class="package reveal">
        <span class="label">Coffee</span>
        <h3>Phin box</h3>
        <p>A litre of cà phê sữa đá, a bag of ice and cups. Black or with milk.</p>
        <p class="from">$48 <small>serves 8</small></p>
        <ul><li>Stays good for about 3 hours</li><li>Add trà đá jug, $12</li></ul>
      </article>
      <article class="package package--feature reveal" data-delay="1">
        <span class="label">Most ordered</span>
        <h3>Morning meeting</h3>
        <p>Phin boxes, a mixed tray of half bánh mì and a plate of bánh bò.</p>
        <p class="from">$14 <small>per person, 10 minimum</small></p>
        <ul><li>One half bánh mì and one coffee each</li><li>Vegan halves on request</li><li>Plates, napkins, cups included</li></ul>
      </article>
      <article class="package reveal" data-delay="2">
        <span class="label">Food</span>
        <h3>Bánh mì tray</h3>
        <p>Twelve halves, any mix of our five bánh mì. Cut, wrapped and labelled.</p>
        <p class="from">$72 <small>12 halves</small></p>
        <ul><li>Best eaten within 2 hours</li><li>Chili on the side if you ask</li></ul>
      </article>
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap visit">
    <div class="reveal">
      <span class="label">How it works</span>
      <h2 style="margin:14px 0 28px">Two days' notice, <em>one</em> email.</h2>
      <ol class="steps">
        <li><div><strong>Tell us the basics</strong><span>Date, roughly how many people, pickup or delivery.</span></div></li>
        <li><div><strong>We reply within a day</strong><span>With a total and a time. Nothing is charged until you say yes.</span></div></li>
        <li><div><strong>Pick it up or we bring it</strong><span>Free delivery within 3 km of the shop, Tuesday to Saturday, before 11am.</span></div></li>
      </ol>
    </div>
    <div class="reveal" data-delay="1" data-form-wrap>
      <form class="form" data-demo aria-label="Catering request">
        <div class="row">
          <div class="field"><label for="c-name">Your name</label><input id="c-name" name="name" autocomplete="name" required><p class="err">We'll need a name.</p></div>
          <div class="field"><label for="c-email">Email</label><input id="c-email" name="email" type="email" autocomplete="email" required><p class="err">That email doesn't look right.</p></div>
        </div>
        <div class="row">
          <div class="field"><label for="c-date">Date</label><input id="c-date" name="date" type="date" data-min-days="2" required><p class="err">Pick a date at least two days out.</p></div>
          <div class="field"><label for="c-size">How many people</label>
            <select id="c-size" name="size" required>
              <option value="">Choose</option><option>8 to 15</option><option>15 to 30</option><option>30 to 60</option><option>More than 60</option>
            </select><p class="err">Roughly is fine.</p></div>
        </div>
        <div class="field"><label for="c-notes">Anything else <span class="hint">(optional)</span></label><textarea id="c-notes" name="notes" placeholder="Allergies, vegan count, where to drop off..."></textarea></div>
        <div class="form-foot">
          <button class="btn" type="submit">Send request <span class="arrow" aria-hidden="true">→</span></button>
          <small>Demo site: this form doesn't send anything.</small>
        </div>
      </form>
      <div class="form-done" role="status">
        <h3>Thanks, <span data-name>friend</span>.</h3>
        <p>On a real site this would land in the owner's inbox and you'd hear back within a day. This one is a demo, so nothing was sent.</p>
      </div>
    </div>
  </div>
</section>
"""

VISIT = f"""
<section class="page-head">
  <div class="wrap">
    <span class="label label--red">Visit</span>
    <h1>Come by. <em>Stay a while.</em></h1>
    <p class="lede">Twenty-two seats, a long bench by the window and a few tables out front from May to October.</p>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap visit">
    <div class="reveal">
      <span class="label">Address</span>
      <p class="address">Dundas St W, two doors east of Ossington Ave. Toronto, Ontario.</p>
      <p class="status" data-status style="display:inline-flex;margin:0 0 24px"><span class="dot" aria-hidden="true"></span><span data-status-text>Tue–Sun from 7:30am</span></p>
      {hours_table()}
      <p style="margin-top:24px">Call us: <a href="tel:+14165550193">(416) 555-0193</a></p>
    </div>
    <div class="reveal" data-delay="1">
      <div class="map">{MAP_SVG}</div>
      <ul class="mini-menu" style="margin-top:20px">
        <li><span class="name">Streetcar <span class="desc">505 Dundas, Ossington stop. About 30 seconds' walk.</span></span></li>
        <li><span class="name">Subway <span class="desc">Ossington station, then the 63 bus south. Or a 20 minute walk.</span></span></li>
        <li><span class="name">Bike <span class="desc">Two racks out front, and a Bike Share dock at the corner.</span></span></li>
      </ul>
    </div>
  </div>
</section>

<div class="wrap">
  <div class="photo wide-photo reveal">{img("windows", "A quiet café interior with tall windows and wooden tables", "100vw")}</div>
</div>

<section class="section">
  <div class="wrap visit">
    <div class="reveal">
      <span class="label">Good to know</span>
      <h2 style="margin:14px 0 28px">Questions we <em>get a lot.</em></h2>
      <div class="faq">
        <details><summary>Can I work from here?</summary><div class="answer"><p>On weekdays, yes. Wi-Fi password is on your receipt. On weekends we ask laptops to give up the big table after noon so families can sit together.</p></div></details>
        <details><summary>Is there a step at the door?</summary><div class="answer"><p>One small step, about 5 cm. Ring the bell by the door and we'll bring out the ramp. The washroom is on the main floor and wheelchair accessible.</p></div></details>
        <details><summary>Can I bring my dog?</summary><div class="answer"><p>On the patio, always, and we keep a water bowl out. Inside, service dogs only.</p></div></details>
        <details><summary>Do you take reservations?</summary><div class="answer"><p>Not for regular visits. For groups of eight or more on a weekday, call us the day before and we'll save the long table.</p></div></details>
        <details><summary>Can I order ahead?</summary><div class="answer"><p>Call us and it'll be ready when you get here. For offices and bigger orders, see <a href="catering.html">catering</a>.</p></div></details>
        <details><summary>Cash or card?</summary><div class="answer"><p>Both. Tap is fine.</p></div></details>
      </div>
    </div>
    <div class="reveal" data-delay="1" data-form-wrap>
      <span class="label">Write to us</span>
      <h2 style="margin:14px 0 28px">Something <em>else?</em></h2>
      <form class="form" data-demo aria-label="Contact">
        <div class="field"><label for="m-name">Your name</label><input id="m-name" name="name" autocomplete="name" required><p class="err">We'll need a name.</p></div>
        <div class="field"><label for="m-email">Email</label><input id="m-email" name="email" type="email" autocomplete="email" required><p class="err">That email doesn't look right.</p></div>
        <div class="field"><label for="m-msg">Message</label><textarea id="m-msg" name="message" required></textarea><p class="err">Say a little something.</p></div>
        <div class="form-foot">
          <button class="btn" type="submit">Send <span class="arrow" aria-hidden="true">→</span></button>
          <small>Demo site: this form doesn't send anything.</small>
        </div>
      </form>
      <div class="form-done" role="status">
        <h3>Thanks, <span data-name>friend</span>.</h3>
        <p>On a real site this message would go straight to the café. This one is a demo, so nothing was sent.</p>
      </div>
    </div>
  </div>
</section>
"""

NOT_FOUND = """
<section class="page-head" style="min-height:50vh">
  <div class="wrap">
    <span class="label label--red">404</span>
    <h1>This page <em>dripped away.</em></h1>
    <p class="lede">The link may be old. The coffee is still here.</p>
    <p style="margin-top:28px"><a class="btn" href="index.html">Back to the start <span class="arrow" aria-hidden="true">→</span></a></p>
  </div>
</section>
"""

PAGES = {
    "index.html": ("Sương · Vietnamese coffee & bánh mì on Dundas West", "Phin-brewed Vietnamese coffee and fresh bánh mì on Dundas West, Toronto. Open Tuesday to Sunday.", HOME),
    "menu.html": ("Menu · Sương", "Cà phê sữa đá, salt coffee, egg coffee, bánh mì and Vietnamese sweets. Prices and what's in everything.", MENU),
    "story.html": ("Our story · Sương", "How a phin in a suitcase became a café on Dundas West.", STORY),
    "catering.html": ("Catering · Sương", "Phin coffee by the litre and bánh mì trays for offices near Dundas West. Two days' notice.", CATERING),
    "visit.html": ("Visit · Sương", "Hours, directions and answers to common questions. Dundas St W at Ossington, Toronto.", VISIT),
    "404.html": ("Not found · Sương", "Page not found.", NOT_FOUND),
}

if __name__ == "__main__":
    for name, (title, desc, body) in PAGES.items():
        (ROOT / name).write_text(layout(name, title, desc, body.strip("\n")), encoding="utf-8")
        print("wrote", name)
