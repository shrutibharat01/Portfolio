# Shruti Bharat | Data & AI Engineer Portfolio

An animated, single-page portfolio built with Streamlit. It shows my data engineering work at Tata Technologies, the projects I built, the events I learn from, and my public learning journey on Instagram.

**Live site:** add your Streamlit link here after deploying

## About me

Databricks-certified Data Engineer with two years at Tata Technologies. I led a legacy AWS EMR to Delta Lake migration, tuned Spark workloads, and built reconciliation checks that catch bad data early.

- LinkedIn: https://www.linkedin.com/in/shruti-bharat
- GitHub: https://github.com/shrutibharat01
- Instagram: https://www.instagram.com/techwithshruti01/

## What is on the site

- **Hero:** photo, headline and certification badges
- **Work:** four projects, each with an animated diagram of what I built (EMR to Delta Lake migration, SteelGuard, Smart Enterprise, RFM segmentation)
- **Community:** "Learn with me, in public", with live follower and post counts, topics I talk about, and my latest Instagram grid
- **Events:** Databricks Data + AI World Tour and AWS Summit
- **Path:** my career timeline and roles
- **Stack and certifications**
- **Contact**

## Tech

- Python and Streamlit, with all HTML, CSS and animation in `site_page.py`
- Pure CSS animations, including scroll-driven effects (Chrome, Edge, Safari 26+; other browsers show a static version)
- Windsor.ai REST API for live Instagram numbers, refreshed hourly
- Fonts bundled in `static/` (Archivo Black, Inter)

## Project structure

```
app.py               entry point
site_page.py         page content, CSS and animated graphics
windsor_ig.py        live Instagram data via Windsor.ai
assets/              photos and grid snapshot
static/              fonts
.streamlit/          theme and config
requirements.txt
```

## Run locally

```
pip install -r requirements.txt
python -m streamlit run app.py
```

Opens at http://localhost:8501

## Live Instagram numbers

1. Get your API key from Windsor.ai.
2. Locally: copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and set `WINDSOR_API_KEY`.
3. On Streamlit Cloud: App settings, Secrets, add `WINDSOR_API_KEY = "your-key"`.

Without a key, the site shows a saved snapshot. Grid rules (caption words to skip, minimum views, hidden post IDs) are at the top of `windsor_ig.py`.

## Deploy

1. Push this folder to a public GitHub repo with `app.py` at the root.
2. Go to share.streamlit.io, choose New app, pick the repo, branch `main`, file `app.py`.
3. Add the `WINDSOR_API_KEY` secret, then deploy.

## Notes

- Never commit `.streamlit/secrets.toml` (already in `.gitignore`).
- SteelGuard uses synthetic data.
