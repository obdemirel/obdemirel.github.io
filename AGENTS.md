# Maintaining this site

Guide for people and AI assistants working on Burak Demirel's academic site, <https://obdemirel.github.io>.

It is a [Jekyll](https://jekyllrb.com) site built on the [al-folio](https://github.com/alshedivat/al-folio) theme with a custom minimal design on top. `README.md`, `CUSTOMIZE.md`, `INSTALL.md` and `FAQ.md` mostly describe the original theme. Where they disagree with this file, follow this file.

## Where things live

| To change | Edit |
| --- | --- |
| Name, roles, photo and bio on the homepage | `_pages/about.md` |
| Order of the homepage sections | `_layouts/about.liquid` |
| News | one file per item in `_news/` |
| Publications | `_bibliography/papers.bib` |
| Citation numbers | run `python3 bin/update_citations.py` |
| Projects | `_projects/<name>.md` and `_includes/sketches/<name>.svg` |
| Project categories and their order | `display_categories` in `_pages/projects.md` |
| Repositories on the Code page | `_data/repositories.yml` |
| CV page | `assets/json/resume.json` |
| CV download | `_cv/resume.tex`, built to `assets/pdf/Omer_Burak_Demirel_Resume.pdf` |
| Menu | `nav` and `nav_order` at the top of each file in `_pages/` |
| Colors, type and spacing | `_sass/_minimal.scss` |
| Email and profile links | `_config.yml` |

## Common changes

### Add a paper

Add an entry to `_bibliography/papers.bib`:

```bibtex
@article{demirel2027example,
  title={Title of the paper},
  author={Demirel, Omer Burak and Coauthor, First and Coauthor, Second},
  journal={Magnetic Resonance in Medicine},
  year={2027},
  doi={10.1000/example},
  html={https://doi.org/10.1000/example}
}
```

- The page sorts by year and updates the "Papers per year" chart on its own.
- Links come from these optional fields: `html` (Paper), `arxiv` (an ID only, such as `2609.23950`), `pdf`, `code` and `website` (Project, such as `/projects/orion-cmr/`).
- `selected={true}` also shows the paper on the homepage.
- `award_name={...}` with `award={...}` adds an award label that opens the details.
- `note={...}` adds a line such as "Conference abstract".
- For a preprint, use `@article` with `journal={arXiv preprint arXiv:<id>}`. When it is published, update that entry instead of adding a second one.
- Include `doi` whenever there is one. Citation counts are looked up by DOI.
- Burak's name is shown in bold when it matches `scholar: first_name` in `_config.yml`. Add a new spelling there if needed.

An important paper may also deserve a news item and an entry under `publications` in `assets/json/resume.json`. That CV list is separate and does not read `papers.bib`.

### Refresh citation counts

```bash
python3 bin/update_citations.py
```

This rewrites `_data/citations.json` using OpenAlex. It counts only the DOIs in `papers.bib`, because OpenAlex's author profile mixes in another Ömer Demirel. Do not replace this with an author-level total. Do not type numbers in by hand.

### Add a project

1. Create `_projects/my-project.md`. The filename becomes the address, `/projects/my-project/`.

   ```markdown
   ---
   layout: page
   title: "My project"
   description: One sentence on what it does
   sketch: my-project
   importance: 4
   category: cardiac AI
   ---

   Text in Markdown.
   ```

   `category` must exactly match one of the `display_categories` in `_pages/projects.md`, or the project will not be listed. Lower `importance` comes first. An optional `award: ...` line shows the award on the project card and at the top of the project page.

2. Draw `_includes/sketches/my-project.svg`. If `sketch` is set and the file is missing, the build fails. Leave out the `sketch` line to have no drawing.

Sketch rules:

- Start from an existing file. Use `<svg class="sketch" viewBox="0 0 360 220" role="img" aria-label="...">` and describe the drawing in `aria-label`.
- Use classes, never fixed colors, so dark mode works: `k` main line, `m` faint line, `a` accent line, `fk` dark fill, `fa` accent fill, `ft` pale accent fill, `t` small label.
- Use the accent for the one thing that matters in the drawing.
- Show the idea with few lines and little text. Do not draw invented results or data.
- Do not copy figures from papers unless Burak confirms the rights allow it.

ORION-CMR shows a four-step diagram from `_includes/orion_pipeline.liquid` on its own page. Its sketch appears only in the project list.

### Add news

Create `_news/2027-01-15-short-name.md`:

```markdown
---
layout: post
date: 2027-01-15 12:00:00-0400
inline: true
related_posts: false
---

One sentence with a [link](https://example.com).
```

The homepage shows the latest four (`announcements: limit` in `_config.yml`). The rest are at `/news/`. Add `homepage: false` to an item to show it only at `/news/`. An item dated in the future stays hidden until the site is built on or after that date.

### Update the CV

Edit `assets/json/resume.json`. Dates are `YYYY` or `YYYY-MM`. Leave `endDate` empty for a current position. The PDF is separate. Edit `_cv/resume.tex`, then build it with LaTeX:

```bash
pdflatex -output-directory /tmp _cv/resume.tex && cp /tmp/resume.pdf assets/pdf/Omer_Burak_Demirel_Resume.pdf
```

When a role changes, update all three: `_pages/about.md` (roles and bio), `resume.json` and `_cv/resume.tex`.

### Add a repository

Add `name`, `title`, `description` and `language` to `_data/repositories.yml`. End the description with a period.

## Design rules

The design is meant to be modern and minimal. Keep it that way:

- One typeface (Hanken Grotesk) and one accent color, burgundy. Use the variables at the top of `_sass/_minimal.scss`: `--ink`, `--muted`, `--line`, `--panel` and `--accent`. Each has a light and a dark value.
- Lists are rows separated by thin lines. No cards, shadows, large icons, gradients or animation.
- `_minimal.scss` loads last and overrides the theme. Make style changes there, not in the older theme files.
- Check every visual change at desktop width, at phone width (375 px) and in dark mode.

Choices Burak made, which should not be undone without asking:

- The homepage has no tagline and no ORION-CMR section.
- The homepage order is About, News, Selected publications.
- The PEREGRINE news item is not shown on the homepage.
- Text runs the full width of the page. Do not add narrow `max-width` limits to paragraphs.
- The publication charts sit at the top of the page, above the list.
- Contact is by the Philips and Mayo email addresses only. No phone number or personal email anywhere, including the PDF.
- No patents on the website or in the PDF.
- The 2024 *Radiology* entry (`morales2024present`) was removed from the publications.

## Preview

Needs Ruby (3.1 and 3.2 both work) and `bundle install` once.

```bash
export LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
bundle exec jekyll serve --config _config.yml,_config.local.yml
```

Then open <http://localhost:4000>. `_config.local.yml` turns off image resizing, so ImageMagick is not needed. Without the UTF-8 line the build can fail on accented names. Restart after changing `_config.yml`.

## Publish

Pushing to `master` runs **Deploy site** on GitHub Actions, which builds the site into the `gh-pages` branch. Never edit `gh-pages` by hand. Burak pushes from GitHub Desktop.

- **Some changes do not trigger a deploy.** The workflow watches `assets/` and `.md`, `.bib`, `.liquid`, `.html`, `.js` and `.yml` files. A push containing only `.scss`, sketch `.svg` or `_data/*.json` changes, such as a citation refresh, needs a manual run: Actions → Deploy site → Run workflow → `master`.
- The deploy removes CSS classes it cannot find in the built pages. If a style works locally but not live, look there first.
- Keep `runs-on: ubuntu-24.04` in `.github/workflows/deploy.yml`. Newer images do not provide Ruby 3.2.2.
- The "Prettier code formatter" and "Check for broken links" workflows have been failing. They do not block publishing.
- Browsers cache pages. Add `?v=2` to an address to see the new version.

## Rules for AI assistants

- Do not invent papers, results, dates, awards or roles. Check papers against the DOI, arXiv, PubMed or Crossref, and ask Burak about anything you cannot confirm.
- Watch for other researchers named Demirel in search results.
- Show changes locally and get approval before publishing.
- Theme sample content (`_projects/1_project.md` to `9_project.md` and most of `_posts/`) is hidden with `published: false`. Do not use it as real content.
- Update this file when you change how something works.
