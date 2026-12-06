# Personal academic website

A minimal personal site for a researcher in mathematical physics, built with
[Jekyll](https://jekyllrb.com) and hosted free on
[GitHub Pages](https://pages.github.com). You edit plain text files (Markdown
and YAML); GitHub turns them into the website every time you save.

- **About**: the home page. A dotted picture with your name set large across its lower edge, then sections for your bio, research interests, latest posts, CV and contact details.
- **Research**: interests, publication list and talks.
- **CV**: a summary plus a PDF download.
- **Posts**: notes, announcements and photo galleries, with LaTeX (MathJax 4), numbered equations, theorem environments and figures.

The palette is autumnal (oxblood, rust and ochre on an oat-coloured page),
section labels sit in a left margin, and headings use a condensed cut of
Archivo. Equations are set in New Computer Modern (the LaTeX look). The site
works on phones and has no trackers or cookies.

---

## 1. Put it online (about 15 minutes, no installation)

1. Create a free account at [github.com](https://github.com) if you don't have
   one. Your username becomes your address: `https://<username>.github.io`.
2. Click **New repository**. Name it exactly `<username>.github.io`, make it
   **Public**, and click **Create repository**.
3. On the empty repository page, click **uploading an existing file**. Drag in
   **the contents** of this folder (the files and sub-folders, not the folder
   itself), then click **Commit changes**.
4. Go to **Settings → Pages**. Under *Build and deployment*, set *Source* to
   **Deploy from a branch**, branch **main**, folder **/ (root)**, and save.
5. After a minute or two the site is live at `https://<username>.github.io`.
   The **Actions** tab shows each build; a red cross means something needs
   fixing (click it to see the error message).
6. Open `_config.yml` on GitHub (click it, then the pencil icon), set `url:` to
   your address, and fill in your details (next section).

From then on, edit any file on GitHub with the pencil icon and click **Commit
changes**. The site updates about a minute later.

---

## 2. Make it yours

| What | Where |
|---|---|
| Name, role, affiliation, email, office, profile links | `_config.yml` |
| Bio (the "About" section) and research interests | `index.md` |
| Pictures on the home page | `hero_image`, `intro_image` in `_config.yml` |
| Menu links (and the "Download CV" button) | `navigation`, `navigation_right` in `_config.yml` |
| Research description | `research.md` |
| Papers and preprints | `_data/publications.yml` |
| Talks and posters | `_data/talks.yml` |
| CV page | `cv.md` |
| CV PDF | replace `assets/cv.pdf` (same name) |
| Portrait (optional) | upload to `assets/images/`, then set `photo:` in `_config.yml` |
| Colours, sizes and fonts | top of `assets/css/site.css` |
| LaTeX shortcuts (`\R`, `\ket`, …) | `_includes/mathjax.html` |

Everything that ships with the site is placeholder text, including the sample
post, the two example papers and the example talks. Replace or delete it all.

**Uploading files:** in a folder on GitHub, click **Add file → Upload files**.
To replace a file, upload one with the same name into the same folder.

---

## 3. Write a post

Create a file in `_posts/` named `YYYY-MM-DD-short-title.md`, for example
`_posts/2027-01-15-new-preprint.md`, and start it like this:

```markdown
---
title: "New preprint on quantum groups"
description: "One sentence shown in the list of posts."   # optional
---

Text in Markdown. Inline maths: $$\hbar \omega$$.

$$
\begin{equation}
  Z = \int \mathcal{D}\phi \; e^{-S[\phi]} \label{eq:Z}
\end{equation}
$$

As shown in \eqref{eq:Z}, ...
```

The date and the web address come from the file name. Posts appear newest
first on the Posts page, the home page and in the RSS feed.

The sample post `_posts/2026-11-25-welcome.md` contains a working example of
everything below. Keep it open while writing, then delete it.

**Maths**
- Use `$$...$$` for inline maths too. A single `$...$` usually works, but
  `$$` is always safe.
- Display maths: `$$` on its own lines, with a blank line before and after.
- `equation`, `align` and similar environments are numbered; use `\label{}`
  and `\eqref{}`.
- Avoid `{{` or `{%` in a post, because the site generator treats them as its
  own commands. If you need them, wrap the passage in `{% raw %}` …
  `{% endraw %}`.

**Theorems and proofs**
```markdown
<div class="theorem" markdown="1">
**Theorem 2.** Statement, set in italics like amsthm.
</div>

<div class="proof" markdown="1">
*Proof.* The argument. The end-of-proof mark is added automatically.
</div>
```
Also available: `lemma`, `proposition`, `corollary`, `definition`, `remark`,
`example`.

**A figure** (numbered automatically, caption can contain Markdown and maths):
```liquid
{% include figure.html src="/assets/images/posts/my-plot.svg" alt="Describe the image" caption="What it shows." %}
```
Add `width="70%"` for a narrower figure.

**Photos** (a grid of pictures; clicking one opens it full size). Upload the
pictures to a folder such as `assets/images/posts/2027-summer-school/`, list
them in the post's front matter, and place the gallery in the text:
```markdown
---
title: "Summer school in Les Houches"
gallery:
  - src: /assets/images/posts/2027-summer-school/view.jpg
    alt: The view from the lecture hall
    caption: "Day one"          # optional
  - src: /assets/images/posts/2027-summer-school/blackboard.jpg
    alt: A blackboard covered in diagrams
---

Some words about the school.

{% include gallery.html %}
```
Photos straight from a phone are large. Resize them to about 1600 pixels wide
(under ~300 KB) before uploading.

**Post options.** The three newest posts appear as coloured tiles on the
home page, and every post is listed on the Posts page. These front-matter
lines are optional:
```yaml
image: /assets/images/posts/cover.jpg   # picture on the tile, in the list and at the top of the post
image_alt: "What the picture shows"
description: "One sentence, shown under the title (and on the tile when there is no picture)."
label: Preprint                          # replaces the word "Post"
color: ochre                             # tile colour: rust, ochre, oxblood or umber
```

---

## 4. Home page pictures

The two dotted pictures are generated mathematics: `hero.png` is a random-wave
field (Berry's model of chaotic eigenfunctions) seen as a landscape, and
`chladni.png` is the sand pattern of a vibrating plate (it fills the photo
slot beside your bio until you set `photo:` in `_config.yml`). To make your own, edit
the seed, mode numbers or colours in `scripts/make_stipple_images.py` and run
`python3 scripts/make_stipple_images.py` (needs numpy and Pillow). To use a
photo instead, upload it and point `hero_image` or `intro_image` in
`_config.yml` to it.

---

## 5. Add a page (e.g. Teaching)

Create `teaching.md`:
```markdown
---
title: Teaching
permalink: /teaching/
---
Content in Markdown.
```
Then add it to the menu in `_config.yml`:
```yaml
navigation:
  ...
  - title: Teaching
    url: /teaching/
```

---

## 6. Preview on your own computer (optional)

You only need this if you want to see changes before publishing them.

1. Install Ruby ([instructions](https://jekyllrb.com/docs/installation/)) and
   run `gem install bundler`.
2. In this folder, run `bundle install`, then `bundle exec jekyll serve`.
3. Open <http://localhost:4000>. Pages rebuild when you save a file. After
   editing `_config.yml`, restart the command.

---

## 7. Hosting elsewhere

- **University web space** (e.g. `https://www.uni.ac.uk/~yname/`): set
  `url: "https://www.uni.ac.uk"` and `baseurl: "/~yname"` in `_config.yml`,
  run `bundle exec jekyll build`, and upload the contents of the generated
  `_site/` folder.
- **Your own domain** on GitHub Pages: in **Settings → Pages → Custom domain**,
  enter the domain and follow GitHub's DNS instructions. Then update `url:`.

---

## Notes

- Equations are typeset in the reader's browser by MathJax, loaded from the
  jsDelivr CDN, and only on pages with `math: true` (all posts have it). To use
  maths on another page, add `math: true` to its front matter.
- The Archivo fonts are in `assets/fonts/` under the SIL Open Font
  License (`OFL-LICENSE.txt`), so visitors' browsers never contact Google
  Fonts or any other third party for them.
- Search engines get proper titles and descriptions through `jekyll-seo-tag`.
  A sitemap and an RSS/Atom feed (`/feed.xml`) are generated automatically.
