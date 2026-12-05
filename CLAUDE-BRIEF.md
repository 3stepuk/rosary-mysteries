# Design brief for Claude — the Rosary Mysteries site

You are helping design a small, beautiful, standalone website: a guided meditation through the
twenty mysteries of the Rosary, built to sit alongside a Catholic book site and its free-resources
library. Work as a senior product designer and front-end developer. Be opinionated, ask few but
sharp questions, and where you can, produce a working HTML/CSS mockup.

## Context
- Parent site: **1582rheims.com** — a quiet, "antique" design: near-black background (#11100f),
  warm cream text (#e6dfd5), antique gold accents (#c5a059), cards in #1a1715 with #383028
  borders. Display type **Cinzel**, body **Lora**. Static, GitHub Pages, no database, no email
  capture.
- Its **resources.html** is a free library; under "Prayer and devotion" it already links a
  one-decade rosary companion. The new site is a **sibling**: an image-led, multi-page meditation
  through all the mysteries.
- This new site will live at `3stepuk.github.io/rosary-mysteries/` (own repo), linked from
  resources.html.

## What it must do
Help a person meditate on each mystery *while* praying the Rosary. Not an encyclopedia — a prayer
aid. Reading surface first; the praying happens alongside it.

## Structure (proposed)
- A **hub page**: how to pray the Rosary, the four sets, what a "decade" is, and a clear way in.
- **20 mystery pages**, one each — five Joyful, five Sorrowful, five Glorious, five Luminous
  (the Luminous were added by Pope John Paul II in 2002; treat them as the newer set).
- Each mystery page: the **artwork** (public-domain painting, large or full-bleed, with a quiet
  credit line), the **Scripture reference**, the **fruit** of the mystery, a short **reflection**,
  and next/previous + set navigation.
- Optional: a **"pray a decade"** mode — a calm single-screen flow (Our Father → ten Hail Marys →
  Glory Be) with the image and one line of meditation, maybe a gentle decade counter.

## The art (public domain, already sourced and on GitHub)
Images vary in shape — several are tall (Pentecost 1:2.2, Assumption 1:1.84, Nativity 1:1.45),
one is wide (Cana 1.5:1). The design must handle portrait and landscape gracefully, not assume a
uniform crop.
- Joyful: Fra Angelico, Ghirlandaio, Botticelli, Mantegna, Dürer
- Sorrowful: Mantegna, Caravaggio, Titian, El Greco, Velázquez
- Glorious: Piero della Francesca, Rembrandt, El Greco, Titian, Velázquez
- Luminous: Piero della Francesca, Veronese, Bloch, Raphael, Juan de Juanes

Credits must be shown (artist, work, date, "Public domain").

## Constraints
- Static HTML/CSS/JS (or a tiny build); deployable to GitHub Pages; no server, no database.
- Fast, accessible, mobile-first; lazy-loaded, responsive images (WebP/AVIF with fallback).
- UK English. Calm, reverent, uncluttered. No dark patterns, no email capture.
- It may share the 1582rheims palette/type, or have its own quieter temperature — your call, but
  justify it.
- The existing one-decade app is a separate companion; cross-link, don't duplicate.

## What I want from you
1. **Three distinct design directions** — name each; describe mood, layout, typography, colour, and
   the key interaction. Make them genuinely different (e.g., a "missal" reading page; a "gallery"
   of full-bleed art; a "prayer card" that fits one screen).
2. **Recommend one** and say why, in terms of praying rather than browsing.
3. **A page template** (text wireframe or HTML artifact): where the image, title, Scripture, fruit,
   reflection, credit and navigation sit.
4. **The hub page**, and how someone moves from set → mystery → next.
5. **The "pray a decade" interaction**, if you think it earns its place.
6. **Open questions for me** — taste and scope, not technical.
7. If you can, **build one real page** (HTML/CSS) as an artifact, with a placeholder image, so I
   can see it.

Keep it beautiful, quiet, and usable by an ordinary person on a phone in a church pew.
