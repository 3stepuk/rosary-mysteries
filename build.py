#!/usr/bin/env python3
"""Generate the Rosary Mysteries static site from data/mysteries.json."""
import json, pathlib, html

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
                   "Jesus. O clement, O loving, O sweet Virgin Mary. Pray for us, O Holy Mother of God, "
                   "that we may be made worthy of the promises of Christ. Amen.")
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


def head(title, desc, up=""):
    return f"""<!DOCTYPE html>
<html lang="en-GB" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600&family=Lora:ital,wght@0,400;0,500;1,400&display=swap">
<link rel="stylesheet" href="{up}assets/style.css">
</head>
<body>
"""


def topbar(up):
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


def mystery_page(s, i, m):
    up = "../"
    slug = m["slug"]
    prev_m = s["mysteries"][i - 1] if i > 0 else None
    next_m = s["mysteries"][i + 1] if i < len(s["mysteries"]) - 1 else None
    if prev_m:
        prev_href, prev_small, prev_lbl = prev_m["slug"] + ".html", "Previous", prev_m["title"]
    else:
        prev_href, prev_small, prev_lbl = up + "index.html", "Back", "The Rosary"
    if next_m:
        next_href, next_small, next_lbl = next_m["slug"] + ".html", "Next", next_m["title"]
        comp_lbl = "Next: " + next_m["title"]
    else:
        next_href, next_small, next_lbl = up + "prayers.html#hail-holy-queen", "Finish", "Hail Holy Queen"
        comp_lbl = "Finish: Hail Holy Queen"
    c = m["credit"]
    open_attr = " open" if i == 0 else ""
    page = head(f"{m['title']} \u00b7 {s['label']} Mysteries", m["reflection"][:150], up)
    page += topbar(up) + tabs(up, s["key"])
    page += f"""
<figure>
<div class="stage"><img src="{up}images/mysteries/{slug}.jpg" alt="{esc(c['artist'] + ', ' + c['work'])}" width="{m['dimensions']['w']}" height="{m['dimensions']['h']}" loading="eager"></div>
<figcaption class="credit">{esc(c['artist'])}, <em>{esc(c['work'])}</em>, {esc(c['date'])}. Public domain. <a href="{c['source']}">Source</a></figcaption>
</figure>

<p class="eyebrow">{s['label']} Mysteries &middot; {i + 1} of {len(s['mysteries'])}</p>
<h1>{esc(m['title'])}</h1>
<p class="meta"><span><b>Scripture</b>{esc(m['scripture'])}</span><span><b>Fruit</b>{esc(m['fruit'])}</span></p>
<p class="reflection">{esc(m['reflection'])}</p>

<details id="opening"{open_attr}>
<summary>Opening prayers &amp; the Creed</summary>
<div class="body">
<p><b>The order.</b> Sign of the Cross &middot; Apostles&rsquo; Creed &middot; Our Father &middot; three Hail Marys (for faith, hope and charity) &middot; Glory Be. Then, for each decade: Our Father &middot; ten Hail Marys &middot; Glory Be &middot; the Fatima prayer. Close with the Hail Holy Queen.</p>
<p><b>The Apostles&rsquo; Creed.</b> {esc(CREED)}</p>
</div>
</details>

<section class="decade" aria-labelledby="dh">
<h2 id="dh" class="eyebrow" style="margin-top:0">This decade</h2>
<div class="prayer-text"><strong>The Our Father</strong>{esc(OUR_FATHER)}</div>
<div class="beads" id="beads" role="group" aria-label="Ten Hail Marys — tap a bead to count"></div>
<p class="dstep"><b>Ten Hail Marys</b> <span class="muted">&mdash; one for each bead, holding the mystery in mind.</span></p>
<div class="prayer-text"><strong>The Hail Mary</strong>{esc(HAIL_MARY)}</div>
<div class="prayer-text"><strong>The Glory Be</strong>{esc(GLORY)}</div>
<div class="prayer-text"><strong>The Fatima Prayer</strong>{esc(FATIMA)}</div>
<p class="note">Pray at your own pace, with your beads in your hands. Tap a bead as you go &mdash; or simply continue when you have finished the ten.</p>
<div class="decade-actions"><a class="btn wide primary" href="{next_href}">{esc(comp_lbl)}</a></div>
<div class="decade-tools">
<button class="reset" id="startTimer" type="button">Start timer</button>
<span class="timer" id="timer" aria-live="off">0:00</span>
<button class="reset" id="reset" type="button">Clear</button>
</div>
</section>

<div class="nav">
<a href="{prev_href}"><small>{prev_small}</small>{esc(prev_lbl)}</a>
<a href="{next_href}"><small>{next_small}</small>{esc(next_lbl)}</a>
</div>
"""
    page += (f'<div class="footer">Art: {esc(c["artist"])}, <em>{esc(c["work"])}</em>. '
             f'Public domain, via Wikimedia Commons.</div>\n</div>\n'
             f'<script src="{up}assets/guide.js"></script>\n</body>\n</html>\n')
    return page


def index_page():
    cards = []
    for s in sets:
        f = first[s["key"]]
        cards.append(f"""<a class="card" href="mysteries/{f}.html">
<h3>{s['label']}</h3>
<p>{esc(s['description'])}</p>
<span class="days">{esc(s['days'])}</span>
</a>""")
    page = head("The Mysteries of the Rosary",
                "A quiet, guided meditation through the twenty mysteries of the Rosary, one decade at a time.", "")
    page += topbar("")
    page += f"""
<section class="hero">
<p class="eyebrow">The Holy Rosary</p>
<h1>The Mysteries</h1>
<p>Twenty scenes from the life of Christ, to hold in mind while the beads pass through your fingers. Choose a set, or begin at the Annunciation and go on.</p>
<div class="actions">
<a class="btn primary" href="mysteries/annunciation.html">Begin the Rosary</a>
<a class="btn" href="#sets">The Four Sets</a>
</div>
</section>

<section class="promises-band">
<p class="eyebrow">The Rosary</p>
<h2>The Fifteen Promises</h2>
<p>What Our Lady is said to have promised to those who pray the Rosary devoutly &mdash; the graces, the protection, and the peace.</p>
<a class="btn primary" href="promises.html">Read the Fifteen Promises</a>
</section>

<section id="pray">
<h2 class="section">How to pray</h2>
<p class="section-sub">The shape of the Rosary, so you always know what comes next.</p>
{order_block()}
<details>
<summary>The Apostles&rsquo; Creed</summary>
<div class="body"><p>{esc(CREED)}</p></div>
</details>
</section>

<section id="sets">
<h2 class="section">The four sets</h2>
<p class="section-sub">Five mysteries in each. The Luminous were added by Pope John Paul II in 2002.</p>
<div class="grid">{''.join(cards)}</div>
</section>

<section>
<h2 class="section">The prayers</h2>
<p class="section-sub">All the words you need, in the order you meet them.</p>
<div class="actions" style="justify-content:flex-start">
<a class="btn" href="prayers.html">The Prayers</a>
</div>
</section>
"""
    page += ('<div class="footer">Public-domain sacred art, credited on every page. '
             'Made to be prayed with, not just read.</div>\n</div>\n</body>\n</html>\n')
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
    blocks = "".join(
        f'<div class="prayer-block" id="{a}"><h2>{esc(t)}</h2><p>{esc(x)}</p></div>' for a, t, x in items
    )
    page = head("The Prayers \u00b7 The Rosary",
                "The prayers of the Rosary, in the order you meet them.", "")
    page += topbar("")
    page += f"""
<p class="eyebrow">The Rosary</p>
<h1>The Prayers</h1>
<p class="section-sub">The words, in the order you meet them.</p>
{order_block()}
{blocks}
"""
    page += '<div class="footer"><a href="index.html">&#8592; The Rosary</a></div>\n</div>\n</body>\n</html>\n'
    return page


def promises_page():
    lis = "".join(f"<li>{esc(p)}</li>" for p in PROMISES)
    page = head("The Fifteen Promises \u00b7 The Rosary",
                "The traditional Fifteen Promises of the Rosary.", "")
    page += topbar("")
    page += f"""
<p class="eyebrow">The Rosary</p>
<h1>The Fifteen Promises</h1>
<p class="section-sub">Traditionally attributed to Our Lady&rsquo;s words to St Dominic and to Blessed Alan de la Roche. The wording varies between editions; this is the commonly published form.</p>
<ol class="promises">{lis}</ol>
"""
    page += ('<div class="footer"><a href="index.html">&#8592; The Rosary</a> &middot; '
             '<a href="prayers.html">The Prayers</a></div>\n</div>\n</body>\n</html>\n')
    return page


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
    print(f"generated: index.html, prayers.html, promises.html, {n} mystery pages")


if __name__ == "__main__":
    main()
