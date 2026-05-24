# `build_index.py` Guide

This document explains how the current Markdown-to-index-page pipeline works.

The active build entrypoint is:

- [`build/build_index.py`](/mnt/e/Documents/Classes/TA/winter_1023/pa2/build/build_index.py)

The related configuration and theme files are:

- [`build/index_config/mkdocs.yml`](/mnt/e/Documents/Classes/TA/winter_1023/pa2/build/index_config/mkdocs.yml)
- [`build/index_config/theme/main.html`](/mnt/e/Documents/Classes/TA/winter_1023/pa2/build/index_config/theme/main.html)
- [`build/index_config/css/blog-home.css`](/mnt/e/Documents/Classes/TA/winter_1023/pa2/build/index_config/css/blog-home.css)
- [`build/index_config/extra.css`](/mnt/e/Documents/Classes/TA/winter_1023/pa2/build/index_config/extra.css)
- [`build/index_config/vendor`](/mnt/e/Documents/Classes/TA/winter_1023/pa2/build/index_config/vendor)

The Markdown source and content assets are:

- [`docs/index.md`](/mnt/e/Documents/Classes/TA/winter_1023/pa2/docs/index.md)
- [`docs/assets`](/mnt/e/Documents/Classes/TA/winter_1023/pa2/docs/assets)

The generated output is:

- [`site/index.html`](/mnt/e/Documents/Classes/TA/winter_1023/pa2/site/index.html)

## 1. What `build_index.py` does

`build_index.py` uses MkDocs as the Markdown renderer, then applies project-specific post-processing so the final output matches the original `index.html` layout as closely as possible.

The build flow is:

1. Run `mkdocs build --clean -f build/index_config/mkdocs.yml`
2. Generate the site into `site/`
3. Replace `site/assets` with the current contents of `docs/assets`
4. Replace `site/css`, `site/vendor`, and `site/extra.css` with the current static files from `build/index_config/`
5. Remove files that are not needed for this project:
   - `site/404.html`
   - `site/sitemap.xml`
   - `site/sitemap.xml.gz`
   - `site/search/`
6. Reformat generated HTML for readability while preserving `<pre>` blocks exactly

## 2. Directory layout

### Source directories

- `docs/`
  - Markdown content source
- `docs/assets/`
  - content assets only
  - this directory is copied to `site/assets/`
- `build/index_config/`
  - build config and theme assets
- `build/index_config/theme/`
  - MkDocs theme override template
- `build/index_config/css/`
  - CSS that should end up in `site/css/`
- `build/index_config/vendor/`
  - JS/CSS vendor files that should end up in `site/vendor/`

### Output directory

- `site/`
  - final static site output

## 3. How to run it

### Build the site directly

```bash
python build/build_index.py
```

## 4. Where metadata is configured

Page-level handout metadata is now maintained in:

- [`build/index_config/mkdocs.yml`](/mnt/e/Documents/Classes/TA/winter_1023/pa2/build/index_config/mkdocs.yml)

Specifically under `extra:`

```yaml
extra:
  title: Programming Assignment 2
  page_title: "COMP 1023 Programming Assignment 2: HVAC Simulation and Optimization System"
  course_code: COMP 1023
  course_name: Introduction to Python Programming
  assignment_label: Programming Assignment 2
  assignment_topic: HVAC Simulation and Optimization System
  homepage_url: https://course.cse.ust.hk/comp1023
  maintainers:
    - name: ...
      email: ...
```

### What each field controls

- `page_title`
  - HTML `<title>` and meta description
- `course_code`
  - left part of the top heading
- `course_name`
  - small subtitle beside the course code
- `assignment_label`
  - main assignment label
- `assignment_topic`
  - highlighted topic text
- `homepage_url`
  - right sidebar homepage link
- `maintainers`
  - right sidebar maintainer block

## 5. How to reference assets in Markdown

From [`docs/index.md`](/mnt/e/Documents/Classes/TA/winter_1023/pa2/docs/index.md), content assets should be referenced relative to `docs/`.

Examples:

```md
![Intro image](assets/images/intro.jpg)
```

```html
<video controls src="assets/images/simulation.mp4"></video>
```

```md
[Download skeleton](assets/pa2_skeleton.zip)
```

Do not reference theme assets from the Markdown body using `css/...` or `vendor/...`. Those are site runtime files, not handout content assets.

## 6. Asset management rules

### `docs/assets/` is for content assets only

This directory should contain only content that the page references as user-facing course material:

- `images/`
- `pa2_skeleton.zip`
- `pa2_solution.zip`
- `pa2-briefing.pdf`

These files are copied to:

- `site/assets/...`

### `build/index_config/` is for build/theme assets

These files are not part of `site/assets/`.

They are copied separately:

- `build/index_config/css/...` -> `site/css/...`
- `build/index_config/vendor/...` -> `site/vendor/...`
- `build/index_config/extra.css` -> `site/extra.css`

This separation is intentional:

- `docs/assets` stays limited to course content assets
- theme/runtime files stay under build configuration ownership

## 7. Supported Markdown syntax

The Markdown feature set is defined in [`build/index_config/mkdocs.yml`](/mnt/e/Documents/Classes/TA/winter_1023/pa2/build/index_config/mkdocs.yml).

### Core extensions

- `admonition`
- `attr_list`
- `def_list`
- `footnotes`
- `meta`
- `md_in_html`
- `tables`
- `toc`

### `pymdownx` extensions

- `pymdownx.details`
- `pymdownx.highlight`
- `pymdownx.inlinehilite`
- `pymdownx.saneheaders`
- `pymdownx.smartsymbols`
- `pymdownx.superfences`
- `pymdownx.tabbed`
- `pymdownx.tasklist`

### What this means in practice

The current pipeline supports:

- normal Markdown headings, paragraphs, links, lists, and emphasis
- fenced code blocks
- tables
- footnotes
- definition lists
- attribute lists such as custom classes or IDs
- GitHub-style task lists
- admonitions such as `!!! note`, `!!! warning`, `!!! danger`
- `details` / foldable sections
- Markdown inside embedded HTML blocks via `md_in_html`

## 8. Embedded HTML support

The build config enables `md_in_html`, so Markdown can be nested inside HTML blocks where MkDocs supports it.

This is useful when you need:

- custom layout wrappers
- explicit HTML containers
- figures or media markup
- edge cases that normal Markdown syntax cannot express cleanly

If a piece of content is still not expressible with pure Markdown, inline HTML is the intended fallback.
