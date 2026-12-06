#!/usr/bin/env python3
"""Generate the Rosary Mysteries static site from data/mysteries.json."""
import json, pathlib, html, datetime

D = pathlib.Path(__file__).resolve().parent
data = json.loads((D / "data" / "mysteries.json").read_text(encoding="utf-8"))
sets = data["sets"]
first = {s["key"]: s["mysteries"][0]["slug"] for s in sets}

SIGN = "In the name of the Father, and of the Son, and of the Holy Spirit. Amen."
CREED = ("I believe in God, the Father almighty, Creator of heaven and earth, and in Jesus Christ, "
         "his only Son, our Lord, who was conceived by the Holy Spirit, born of the Virgin Mary, "
         "suffered under Pontius Pilate, was crucified, died, and was buried; he descended into hell; "
         "on the third day he rose again from the dead; he ascended into heaven, and is seated at the "
         "right hand of God the Father almighty; from there he will come to judge the living and the "
         "dead. I believe in the Holy Spirit, the holy catholic Church, the communion of saints, the "
         "forgiveness of sins, the resurrection of the body, and life everlasting. Amen.")
OUR_FATHER = ("Our Father, who art in heaven, hallowed be thy name; thy kingdom come; thy will be done "
              "on earth as it is in heaven. Give us this day our daily bread; and forgive us our "
              "trespasses as we forgive those who trespass against us; and lead us not into temptation, "
              "but deliver us from evil. Amen.")
HAIL_MARY = ("Hail Mary, full of grace, the Lord is with thee; blessed art thou among women, and "
             "blessed is the fruit of thy womb, Jesus. Holy Mary, Mother of God, pray for us sinners, "
             "now and at the hour of our death. Amen.")
GLORY = ("Glory be to the Father, and to the Son, and to the Holy Spirit; as it was in the beginning, "
         "is now, and ever shall be, world without end. Amen.")
FATIMA = ("O my Jesus, forgive us our sins, save us from the fires of hell; lead all souls to Heaven, "
          "especially those most in need of thy mercy. Amen.")
HAIL_HOLY_QUEEN = ("Hail, Holy Queen, Mother of Mercy, our life, our sweetness, and our hope. To thee do "
                   "we cry, poor banished children of Eve. To thee do we send up our sighs, mourning and "
                   "weeping in this valley of tears. Turn then, most gracious advocate, thine eyes of "
                   "mercy toward us, and after this our exile, show unto us the blessed fruit of thy womb, "
                   "Jesus. O clement, O loving, O sweet Virgin Mary.")
HHR_V = "Pray for us, O holy Mother of God."
HHR_R = "That we may be made worthy of the promises of Christ."
CLOSING = ("Let us pray. O God, whose only-begotten Son, by his life, death, and resurrection, has "
           "purchased for us the rewards of eternal life; grant, we beseech thee, that, meditating upon "
           "these mysteries of the Most Holy Rosary of the Blessed Virgin Mary, we may imitate what they "
           "contain and obtain what they promise, through the same Christ our Lord. Amen.")

PROMISES = [
    "Whoever shall faithfully serve me by the recitation of the Rosary shall receive signal graces.",
    "I promise my special protection and the greatest graces to all those who shall recite the Rosary.",
    "The Rosary shall be a powerful armour against hell; it will destroy vice, decrease sin, and defeat heresies.",
    "It will cause virtue and good works to flourish; it will obtain for souls the abundant mercy of God; it will withdraw the hearts of men from the love of the world and its vanities, and will lift them to the desire of eternal things. Oh, that souls would sanctify themselves by this means.",
    "The soul which recommends itself to me by the recitation of the Rosary shall not perish.",
    "Whoever shall recite the Rosary devoutly, applying himself to the consideration of its sacred mysteries, shall never be conquered by misfortune. God will not chastise him in His justice, he shall not perish by an unprovided death; if he be just he shall remain in the grace of God, and become worthy of eternal life.",
    "Whoever shall have a true devotion for the Rosary shall not die without the sacraments of the Church.",
    "Those who are faithful to recite the Rosary shall have during their life and at their death the light of God and the plenitude of His graces; at the moment of death they shall participate in the merits of the saints in Paradise.",
    "I shall deliver from purgatory those who have been devoted to the Rosary.",
    "The faithful children of the Rosary shall merit a high degree of glory in Heaven.",
    "You shall obtain all you ask of me by the recitation of the Rosary.",
    "All those who propagate the holy Rosary shall be aided by me in their necessities.",
    "I have obtained from my Divine Son that all the advocates of the Rosary shall have for intercessors the entire celestial court during their life and at the hour of death.",
    "All who recite the Rosary are my sons, and brothers of my only son Jesus Christ.",
    "Devotion to my Rosary is a great sign of predestination.",
]


def esc(t):
    return html.escape(t, quote=False)


def head(title, desc, up="", body_class=""):
    return f"""<!DOCTYPE html>
<html lang="en-GB" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#11100f">
<link rel="manifest" href="{up}manifest.webmanifest">
<link rel="icon" href="{up}assets/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{up}assets/icon.svg">
<link rel="stylesheet" href="{up}assets/style.css">
</head>
<body data-sw="{up}sw.js" class="{body_class}">
"""


def topbar(up, hub=False):
    if hub:
        return ('<div class="wrap">\n<div class="top">'
                '<a href="#sets">The Four Sets</a>'
                '<a href="prayers.html">Prayers</a></div>\n')
    return (f'<div class="wrap">\n<div class="top">'
            f'<a href="{up}index.html">&#8592; The Rosary</a>'
            f'<a href="{up}prayers.html">Prayers</a></div>\n')


def tabs(up, current):
    out = []
    for s in sets:
        href = ("mysteries/" if up == "" else "") + first[s["key"]] + ".html"
        cur = ' aria-current="page"' if s["key"] == current else ""
        out.append(f'<a href="{href}"{cur}>{s["label"]}</a>')
    return ('<nav class="sets" aria-label="The four sets of mysteries">'
            + "".join(out) + "</nav>\n")


def order_block():
    return """<div class="order">
<h2>How to pray the Rosary</h2>
<ol>
<li><b>Opening:</b> Sign of the Cross &middot; Apostles&rsquo; Creed &middot; Our Father &middot; three Hail Marys (for faith, hope and charity) &middot; Glory Be.</li>
<li><b>Each decade:</b> announce the mystery &middot; Our Father &middot; ten Hail Marys (meditating on the mystery) &middot; <b>Glory Be</b> &middot; the <b>Fatima prayer</b>.</li>
<li><b>Closing:</b> Hail Holy Queen &middot; the closing prayer &middot; Sign of the Cross.</li>
</ol>
<p class="note">The Glory Be is said after the opening three Hail Marys, and again after the ten Hail Marys of every decade. The Fatima prayer follows the Glory Be at the end of each decade.</p>
</div>
"""


def scripture_block(m):
    txt = m.get("scripture_text", "")
    return f"""<div class="scripture">
<p class="scripture-ref">{esc(m['scripture'])} <span class="trans">Douay-Rheims</span></p>
<p class="scripture-text">{esc(txt)}</p>
</div>"""


def opening_block():
    return f"""<details class="opening" open>
<summary>Opening prayers &amp; the Creed</summary>
<div class="body">
<p><b>The order.</b> Sign of the Cross &middot; Apostles&rsquo; Creed &middot; Our Father &middot; three Hail Marys (for faith, hope and charity) &middot; Glory Be. Then, for each decade: Our Father &middot; ten Hail Marys &middot; Glory Be &middot; the Fatima prayer.</p>
<p><b>The Apostles&rsquo; Creed.</b> {esc(CREED)}</p>
</div>
</details>"""


def closing_block(up):
    return f"""<section class="closing" id="closing">
<h2 class="eyebrow">Closing prayers</h2>
<div class="prayer-text"><strong>The Hail Holy Queen</strong>{esc(HAIL_HOLY_QUEEN)}</div>
<p class="versicle"><span class="v">V.</span> {HHR_V} <span class="v">R.</span> {HHR_R}</p>
<div class="prayer-text"><strong>The Closing Prayer</strong>{esc(CLOSING)}</div>
<p class="note">Then the Sign of the Cross.</p>
<div class="actions" style="justify-content:flex-start;margin-top:1rem"><a class="btn" href="{up}index.html#sets">Back to the four sets</a></div>
</section>"""


def decade_block(up, m, i, s):
    pass


def mystery_page(s, i, m):
    up = "../"
    slug = m["slug"]
    last = (i == len(s["mysteries"]) - 1)
    prev_m = s["mysteries"][i - 1] if i > 0 else None
    if prev_m:
        prev_href, prev_small, prev_lbl = prev_m["slug"] + ".html", "Previous", prev_m["title"]
    else:
        prev_href, prev_small, prev_lbl = up + "index.html", "Back", "The Rosary"
    if not last:
        next_m = s["mysteries"][i + 1]
        next_href, next_small, next_lbl, comp_lbl = next_m["slug"] + ".html", "Next", next_m["title"], "Next: " + next_m["title"]
    else:
        next_href, next_small, next_lbl, comp_lbl = "#closing", "Finish", "Closing prayers", "Closing prayers"
    c = m["credit"]
    page = head(f"{m['title']} \u00b7 {s['label']} Mysteries",
                f"{m['title']} \u2014 sacred art, Scripture, and the prayers of the Rosary.",
                up, body_class="page-mystery")
    page += topbar(up) + tabs(up, s["key"])
    page += f"""
<div class="mystery-layout">
<div class="mystery-art">
<figure>
<div class="stage"><img src="{up}images/mysteries/{slug}.jpg" alt="{esc(c['artist'] + ', ' + c['work'])}" width="{m['dimensions']['w']}" height="{m['dimensions']['h']}" loading="eager"></div>
<figcaption class="credit">{esc(c['artist'])}, <em>{esc(c['work'])}</em>, {esc(c['date'])}. Public domain. <a href="{c['source']}">Source</a></figcaption>
</figure>
</div>
<div class="mystery-body">
<p class="eyebrow">{s['label']} Mysteries &middot; {i + 1} of {len(s['mysteries'])}</p>
<h1>{esc(m['title'])}</h1>
<p class="meta"><span><b>Fruit</b>{esc(m['fruit'])}</span></p>
{scripture_block(m)}
<p class="reflection">{esc(m['reflection'])}</p>
{opening_block() if i == 0 else ""}
<section class="decade" aria-labelledby="dh">
<h2 id="dh" class="eyebrow" style="margin-top:0">Pray this decade</h2>
<div class="prayer-text"><strong>The Our Father</strong>{esc(OUR_FATHER)}</div>
<div class="beads" id="beads" role="group" aria-label="Ten Hail Marys — tap a bead to count"></div>
<p class="dstep"><b>Ten Hail Marys</b> <span class="muted">&mdash; one for each bead, holding the mystery in mind.</span></p>
<div class="prayer-text"><strong>The Hail Mary</strong>{esc(HAIL_MARY)}</div>
<div class="prayer-text"><strong>The Glory Be</strong>{esc(GLORY)}</div>
<div class="prayer-text"><strong>The Fatima Prayer</strong>{esc(FATIMA)}</div>
<p class="note">Pray at your own pace, with your beads in your hands. Tap a bead as you go &mdash; or simply continue when you have finished the ten.</p>
<div class="decade-actions"><a class="btn wide primary" href="{next_href}">{esc(comp_lbl)}</a></div>
<div class="decade-tools">
<button class="reset" id="startTimer" type="button">Timer</button>
<span class="timer" id="timer" aria-live="off">0:00</span>
<button class="reset" id="reset" type="button">Clear</button>
</div>
</section>
{closing_block(up) if last else ""}
</div>
</div>
<nav class="pager" aria-label="Move between mysteries">
<a id="pagerPrev" href="{prev_href}"><small>{prev_small}</small><span>{esc(prev_lbl)}</span></a>
<a id="pagerNext" href="{next_href}"><small>{next_small}</small><span>{esc(next_lbl)}</span></a>
</nav>
"""
    page += (f'<div class="footer">Art: {esc(c["artist"])}, <em>{esc(c["work"])}</em>. '
             f'Public domain, via Wikimedia Commons.</div>\n</div>\n'
             f'<script src="{up}assets/app.js"></script>\n<script src="{up}assets/guide.js"></script>\n</body>\n</html>\n')
    return page


def index_page():
    cards = []
    for s in sets:
        f = first[s["key"]]
        d15 = s.get("days_traditional") or s.get("days", "")
        d20 = s.get("days", "")
        lum = ' data-luminous' if s["key"] == "luminous" else ''
        cards.append(f"""<a class="card" href="mysteries/{f}.html" data-days-15="{esc(d15)}" data-days-20="{esc(d20)}"{lum}>
<h3>{s['label']}</h3>
<p>{esc(s['description'])}</p>
<span class="days">{esc(d15)}</span>
</a>""")
    page = head("The Mysteries of the Rosary",
                "Fifteen traditional mysteries of Christ and Our Lady, expanded to twenty with the Luminous Mysteries — sacred art, Scripture, and the prayers.", "")
    page += topbar("", hub=True)
    page += f"""
<section class="hero">
<p class="eyebrow">The Holy Rosary</p>
<h1>The Mysteries</h1>
<p>Fifteen traditional mysteries of Christ and Our Lady &mdash; expanded to twenty with the Luminous Mysteries &mdash; with sacred art, Scripture, and the prayers, one decade at a time.</p>
<div class="actions">
<a class="btn primary" id="todayBtn" href="mysteries/annunciation.html">Begin the Rosary</a>
<a class="btn" href="#sets">The Four Sets</a>
</div>
</section>

<section id="sets">
<h2 class="section">The four sets</h2>
<p class="section-sub">Five mysteries in each. The Luminous were added by Pope John Paul II in 2002 and are a proposal, not an obligation.</p>
<div class="cycle-toggle" role="group" aria-label="Mystery cycle">
<button type="button" id="cycle15" class="active">Traditional (15)</button>
<button type="button" id="cycle20">With Luminous (20)</button>
</div>
<div class="grid">{''.join(cards)}</div>
</section>

<section id="pray">
<h2 class="section">How to pray</h2>
<p class="section-sub">The Rosary opens with the Creed and three Hail Marys for faith, hope and charity, then five decades of ten, each with the Glory Be and the Fatima prayer. The full words and the order are on the Prayers page.</p>
<div class="actions" style="justify-content:flex-start">
<a class="btn" id="openBtn" href="mysteries/annunciation.html">Begin with the opening prayers</a>
<a class="btn" href="prayers.html">The Prayers</a>
<a class="btn" href="history.html">Where it comes from</a>
</div>
</section>

<section>
<h2 class="section">The Fifteen Promises</h2>
<p class="section-sub">A traditional private revelation, to be read with care &mdash; and not before the basics.</p>
<div class="actions" style="justify-content:flex-start">
<a class="btn" href="promises.html">Read the Promises</a>
</div>
</section>
"""
    page += ('<div class="footer">Public-domain sacred art, credited on every page. '
             'Made to be prayed with, not just read.</div>\n</div>\n'
             '<script src="assets/app.js"></script>\n</body>\n</html>\n')
    return page


def prayers_page():
    items = [
        ("sign", "The Sign of the Cross", SIGN),
        ("creed", "The Apostles' Creed", CREED),
        ("our-father", "The Our Father", OUR_FATHER),
        ("hail-mary", "The Hail Mary", HAIL_MARY),
        ("glory-be", "The Glory Be", GLORY),
        ("fatima", "The Fatima Prayer", FATIMA),
        ("hail-holy-queen", "The Hail Holy Queen", HAIL_HOLY_QUEEN),
        ("closing", "The Closing Prayer", CLOSING),
    ]
    blocks = ""
    for a, t, x in items:
        if a == "hail-holy-queen":
            blocks += f'<div class="prayer-block" id="{a}"><h2>{esc(t)}</h2><p>{esc(x)}</p><p class="versicle"><span class="v">V.</span> {HHR_V} <span class="v">R.</span> {HHR_R}</p></div>'
        else:
            blocks += f'<div class="prayer-block" id="{a}"><h2>{esc(t)}</h2><p>{esc(x)}</p></div>'

    page = head("The Prayers \u00b7 The Rosary",
                "The prayers of the Rosary, in the order you meet them.", "")
    page += topbar("")
    page += f"""
<p class="eyebrow">The Rosary</p>
<h1>The Prayers</h1>
<p class="section-sub">The words, in the order you meet them. &middot; <a href="history.html">Where the Rosary comes from</a></p>
{order_block()}
{blocks}
"""
    page += '<div class="footer"><a href="index.html">&#8592; The Rosary</a></div>\n</div>\n<script src="assets/app.js"></script>\n</body>\n</html>\n'
    return page


def promises_page():
    lis = "".join(f"<li>{esc(p)}</li>" for p in PROMISES)
    page = head("The Fifteen Promises \u00b7 The Rosary",
                "The traditional Fifteen Promises of the Rosary, with their history and limits.", "")
    page += topbar("")
    page += f"""
<p class="eyebrow">The Rosary</p>
<h1>The Fifteen Promises</h1>
<div class="promises-status">
<p><b>What they are.</b> A traditional private revelation, attributed to Our Lady&rsquo;s words to St Dominic and to Blessed Alan de la Roche. Catholics are free to accept or reject private revelations; they are not part of the deposit of faith.</p>
<p><b>On the history.</b> Historians — Herbert Thurston and the Bollandists among them — have found no evidence linking St Dominic to the Rosary. The testimony traces to Alan de la Roche (c. 1428&ndash;1475). The Dominic attribution is a pious tradition, not a historical fact, though popes from Leo XIII to Pius XI repeated it.</p>
<p><b>Two to read carefully.</b> Promise 11 (&ldquo;you shall obtain all you ask&rdquo;) is not a blank cheque: Scripture says we ask &ldquo;according to his will&rdquo; (1 John 5:14), and the Catechism&rsquo;s teaching on prayer (Part Four) holds the same. Promise 15 (&ldquo;a great sign of predestination&rdquo;) must be read against the Council of Trent&rsquo;s condemnation of presumption — no one may presume on heaven. Both are promises made to perseverance, not to presumption.</p>
</div>
<p class="section-sub">The wording varies between editions; this is the commonly published form.</p>
<ol class="promises">{lis}</ol>
"""
    page += ('<div class="footer"><a href="index.html">&#8592; The Rosary</a> &middot; '
             '<a href="prayers.html">The Prayers</a> &middot; <a href="history.html">Where it comes from</a></div>\n</div>\n'
             '<script src="assets/app.js"></script>\n</body>\n</html>\n')
    return page


def history_page():
    page = head("Where the Rosary comes from \u00b7 The Mysteries",
                "A short, honest history of the Rosary — the psalms, the Hail Mary, the mysteries, and the dates that are claimed rather than proved.", "")
    page += topbar("")
    page += """
<p class="eyebrow">The Rosary</p>
<h1>Where the Rosary comes from</h1>
<p class="section-sub">A short history, with the dates that matter &mdash; and the ones that are claimed rather than proved.</p>

<div class="history">
<h2>The roots: 150 psalms, 150 prayers</h2>
<p>The Rosary grew out of the Liturgy of the Hours. Monks prayed the 150 psalms; lay people who could not read the psalter substituted 150 Our Fathers, counted on cords or beads — the &ldquo;Paternoster&rdquo; beads. The counting string is older than the prayer we now call the Rosary.</p>

<h2>The Hail Mary, in stages</h2>
<p>The Hail Mary was not said in its present form from the beginning. Its scriptural half comes straight from Luke — the angel&rsquo;s greeting (Luke 1:28) and Elizabeth&rsquo;s (Luke 1:42). The petition (&ldquo;Holy Mary, Mother of God, pray for us sinners&hellip;&rdquo;) was in wide use by the fifteenth century, and Pius V&rsquo;s breviary of 1568 fixed it in the form we know.</p>

<h2>The meditative Rosary</h2>
<p>The Rosary as a meditation — not just a string of repeated prayers — took shape in the fifteenth century. Dominic of Prussia, a Carthusian, attached a short meditation on the life of Christ to each Hail Mary. Alan de la Roche (c. 1428&ndash;1475) spread the devotion through confraternities. The structure of &ldquo;mysteries&rdquo; is their work, not the apostles&rsquo;.</p>

<h2>Pius V and the fifteen mysteries</h2>
<p>Pius V&rsquo;s bull <em>Consueverunt Romani Pontifices</em> (1569) standardised the Rosary and its fifteen mysteries — Joyful, Sorrowful and Glorious — and gave the devotion the shape it kept for more than four centuries.</p>

<h2>Lepanto, October, and the feast</h2>
<p>The naval victory at Lepanto on 7 October 1571 was credited to the Rosary, and gave rise to the feast of Our Lady of the Rosary (7 October). Leo XIII promoted October as the month of the Rosary and wrote repeatedly on it.</p>

<h2>The recent layers</h2>
<p>The Fatima prayer dates only from 1917. The Luminous Mysteries were added by John Paul II in <em>Rosarium Virginis Mariae</em> (16 October 2002) — a proposal for the Church&rsquo;s freedom, not an obligation. The traditional three sets remain the older and still-valid form.</p>

<h2>The Dominic question</h2>
<p>The popular story that Our Lady gave the Rosary to St Dominic is not supported by the evidence. The first testimonies come from Alan de la Roche, nearly two centuries after Dominic&rsquo;s death, and Thurston and the Bollandists were sharply critical of Alan&rsquo;s sources. What is certain is the devotion; what is not is the legend.</p>

<p class="note">Dates are the commonly accepted ones; they should be checked against a standard history (Thurston; the <em>Catholic Encyclopedia</em>) before any print use. Sources include John Paul II, <em>Rosarium Virginis Mariae</em> (2002).</p>
</div>
"""
    page += ('<div class="footer"><a href="index.html">&#8592; The Rosary</a> &middot; '
             '<a href="prayers.html">The Prayers</a> &middot; <a href="promises.html">The Promises</a></div>\n</div>\n'
             '<script src="assets/app.js"></script>\n</body>\n</html>\n')
    return page


def write_pwa():
    files = ["./", "./index.html", "./prayers.html", "./promises.html", "./history.html",
             "./assets/style.css", "./assets/app.js", "./assets/guide.js", "./assets/icon.svg",
             "./assets/fonts/cinzel-400.woff2", "./assets/fonts/cinzel-600.woff2",
             "./assets/fonts/lora-400.woff2", "./assets/fonts/lora-600.woff2", "./assets/fonts/lora-400-italic.woff2",
             "./manifest.webmanifest"]
    for s in sets:
        for m in s["mysteries"]:
            files.append(f"./mysteries/{m['slug']}.html")
            files.append(f"./images/mysteries/{m['slug']}.jpg")
    version = "rosary-" + datetime.datetime.now().strftime("%Y%m%d%H%M")
    manifest = {
        "name": "The Mysteries of the Rosary",
        "short_name": "The Mysteries",
        "start_url": "./",
        "scope": "./",
        "display": "standalone",
        "background_color": "#11100f",
        "theme_color": "#11100f",
        "icons": [{"src": "assets/icon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any"}],
    }
    (D / "manifest.webmanifest").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    file_list = ",\n  ".join(json.dumps(f) for f in files)
    sw = f"""const CACHE = "{version}";
const FILES = [
  {file_list}
];
self.addEventListener("install", (e) => {{
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(FILES)).then(() => self.skipWaiting()));
}});
self.addEventListener("activate", (e) => {{
  e.waitUntil(caches.keys().then((keys) =>
    Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)))
  ).then(() => self.clients.claim()));
}});
self.addEventListener("fetch", (e) => {{
  if (e.request.method !== "GET") return;
  e.respondWith(
    caches.match(e.request).then((hit) => hit || fetch(e.request).then((resp) => {{
      if (resp && resp.ok) {{ const copy = resp.clone(); caches.open(CACHE).then((c) => c.put(e.request, copy)); }}
      return resp;
    }}).catch(() => caches.match("./index.html")))
  );
}});
"""
    (D / "sw.js").write_text(sw, encoding="utf-8")


def main():
    (D / "mysteries").mkdir(exist_ok=True)
    n = 0
    for s in sets:
        for i, m in enumerate(s["mysteries"]):
            (D / "mysteries" / (m["slug"] + ".html")).write_text(mystery_page(s, i, m), encoding="utf-8")
            n += 1
    (D / "index.html").write_text(index_page(), encoding="utf-8")
    (D / "prayers.html").write_text(prayers_page(), encoding="utf-8")
    (D / "promises.html").write_text(promises_page(), encoding="utf-8")
    (D / "history.html").write_text(history_page(), encoding="utf-8")
    write_pwa()
    print(f"generated: index, prayers, promises, history, {n} mystery pages, manifest + sw.js")


if __name__ == "__main__":
    main()
