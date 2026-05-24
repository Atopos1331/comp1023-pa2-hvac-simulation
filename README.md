# COMP1023 2025-26 Spring Programming Assignment 2

This repository contains the full authoring, build, and distribution workspace for **COMP1023 Programming Assignment 2** in **Spring 2025-26**.

I designed this PA as the second major programming assignment for the course, and coordinated it end to end: problem framing, code architecture, skeleton design, public tests, GUI layer, reference workflow, and documentation build pipeline.

The assignment asks students to build an **HVAC simulation and optimization system** in Python. The core system reads a text floor map, models rooms, doors, and AC units, simulates temperature diffusion over time, scores comfort-energy tradeoffs, summarizes outcomes with statistics, and searches for stronger configurations through optimization.

## What this PA is about

From the student’s point of view, the project tells one coherent story:

1. Parse and validate a building floor map.
2. Represent AC units and simulation state.
3. Simulate heat transfer and temperature evolution.
4. Evaluate results with a scoring model.
5. Inspect results through statistics.
6. Search for better AC configurations automatically.
7. Expose the same underlying system through both a CLI and a GUI.

Pedagogically, the goal is not just to make students “finish a program”, but to push them into reading and extending a larger multi-module codebase with explicit data flow, NumPy-based array logic, and a cleaner separation between core logic and interface layers.

## What is new in this PA

Compared with many earlier COMP1023 assignments, this one intentionally raises the bar in a few directions:

- **A real pygame GUI layer**
  - Students are not only dealing with text I/O or simple scripts. The assignment includes a visual interface that makes the simulation concrete and gives immediate feedback when doors change, ACs are configured, or scores update.
- **A more structured build and packaging workflow**
  - The repository includes a repeatable content and packaging flow for rebuilding the skeleton, producing the release zips, and regenerating the handout site.
- **A Markdown-to-index-page publishing pipeline**
  - The handout is authored in Markdown and then converted into a site that deliberately reproduces the older hand-crafted `index.html` visual structure. This keeps authoring maintainable without giving up the familiar course presentation style.
- **PyArmor-protected reference code for local comparison and sample programs**
  - The solution-side reference modules are encrypted so students can run local sample programs and compare behavior against a trusted implementation without receiving the solution source code directly.
- **A stronger systems view**
  - Instead of isolated algorithm questions, the tasks are embedded in a single connected application stack: map parsing, state modeling, simulation, scoring, statistics, optimization, CLI, and GUI.

## Assignment workflow

The project is organized around a layered workflow:

- **`core/`**
  - owns the actual simulation, scoring, statistics, optimization, and state logic
- **`bridge/`**
  - adapts the core system into a stable interface for the frontend
- **`gui/`**
  - provides the pygame-based interactive layer
- **`test/` and `test_support/`**
  - provide the public grading and validation workflow
- **`encrypted_solution/`**
  - supports sample programs and reference-backed checks without exposing the full solution source

This lets students see one of the main design lessons I wanted the PA to teach: **the same model should support both programmatic testing and interactive use without duplicating logic**.

## Repository workflow

This repository is also the production workspace for the assignment itself.

### Content and documentation

- The handout content is authored in [`docs/index.md`](docs/index.md).
- The assignment description can be browsed directly in Markdown at [`docs/index.md`](docs/index.md).
- Content assets such as images, videos, PDFs, and release zips live under [`docs/assets`](docs/assets).
- The site is generated into [`site`](site) by [`build/build_index.py`](build/build_index.py).

### Build pipeline

- [`build/build_skeleton.py`](build/build_skeleton.py)
  - rebuilds the student skeleton
- [`build/pack.py`](build/pack.py)
  - rebuilds the skeleton, packages release zips into `docs/assets/`, and then rebuilds the site
- [`build/build_index.py`](build/build_index.py)
  - runs the Markdown-to-site pipeline

### Page publishing flow

The documentation workflow is:

1. write the handout in Markdown
2. keep metadata and page shell config in `build/index_config/`
3. generate the site through MkDocs
4. post-process the HTML to restore the original assignment page structure
5. sync runtime assets and course assets into the final `site/` output

That flow was built to make the assignment easier to maintain across revisions while keeping the published page visually consistent with older course material.

## Tech stack

### Assignment runtime

- **Python 3.14**
- **NumPy**
  - array processing, masking, broadcasting, and simulation-side numeric work
- **Matplotlib**
  - statistics and plotting support
- **pygame-ce**
  - interactive GUI layer
- **PyArmor**
  - encrypted reference modules for sample programs and local answer checking workflows

### Authoring and build tooling

- **MkDocs**
  - Markdown rendering
- **Material for MkDocs**
  - base documentation theme used as a rendering host
- **BeautifulSoup**
  - HTML post-processing and formatting
- **Bootstrap**
  - page shell styling and card layout
- **Prism**
  - code block styling

## In-game visuals

These images come from the assignment handout assets and show the kind of interface students work with.

### Overview

![PA overview](docs/assets/images/intro.jpg)

### Intro demo videos

- [`map.mp4`](docs/assets/images/map.mp4)
- [`ac.mp4`](docs/assets/images/ac.mp4)
- [`simulation.mp4`](docs/assets/images/simulation.mp4)
- [`scoring.mp4`](docs/assets/images/scoring.mp4)
- [`statistics.mp4`](docs/assets/images/statistics.mp4)
- [`optimization.mp4`](docs/assets/images/optimization.mp4)
- [`edit_mode.mp4`](docs/assets/images/edit_mode.mp4)

## Repository layout

```text
.
├── build/                 # build, packaging, and documentation pipeline
├── docs/                  # Markdown handout source and content assets
├── pa2_skeleton/          # student distribution skeleton
├── pa2_solution/          # instructor / reference solution workspace
└── site/                  # generated assignment site
```

More detailed notes on the handout build pipeline are documented in [`docs/index.md`](docs/index.md).
