# CLAUDE.md — Rolnes Website

## Project Overview

Static Arabic-language landing page for **Rolnes Trading Company** (شركة رولنس للتجارة والتوزيع), a Saudi non-food consumer goods company. The site targets the Saudi and Gulf markets and covers personal care, home care, and cleaning products.

**Live domain:** rolnes.com  
**Language:** Arabic (RTL layout)  
**Stack:** Vanilla HTML/CSS — no JavaScript, no build tools, no dependencies

---

## Repository Structure

```
rolnes.com/
└── index.html   # The entire website — single-file static page
```

There is no `package.json`, no bundler, no framework, and no server-side code. Everything lives in `index.html`.

---

## Key Conventions

### Language & Direction
- All user-facing content is in **Arabic**.
- The `<html>` element carries `lang="ar" dir="rtl"`. Preserve both attributes on any HTML changes.
- Font: `"Tajawal"` (loaded from Google Fonts implicitly via the browser font stack). Use it for all text elements.

### Styling
- Styles are inline in a `<style>` block inside `<head>` — no external CSS files.
- Brand colors:
  - Primary gradient: `#00b4d8` → `#0077b6` (used in the header)
  - CTA button: `#00b4d8`
  - Footer background: `#222`
- All layout uses simple block-level CSS; no grid or flexbox frameworks.

### Content Sections (in order)
1. **`<header>`** — Company name, tagline, contact CTA button (`mailto:info@rolnes.com`)
2. **`<section>` About** — Company founding vision
3. **`<section>` Products** — Product list (laundry powder, gel, shower gel, hand wash, surface disinfectant, baby/home care)
4. **`<footer>`** — Copyright line

---

## Development Workflow

### Editing
Open `index.html` directly in a browser — no build step required.

```bash
# Quick preview (any of these work)
open index.html
python3 -m http.server 8080   # then visit http://localhost:8080
npx serve .                   # if Node is available
```

### Adding Content
- New sections go between the last `<section>` and `<footer>`.
- Match the existing section pattern: `<section><h2>…</h2><p>…</p></section>`.
- Keep Arabic text right-to-left; do not mix LTR text without explicit `dir="ltr"` on the element.

### CSS Changes
- Add new rules inside the existing `<style>` block; do not create a separate `.css` file unless the project grows significantly.
- Preserve the mobile-friendly `max-width` pattern on `<p>` elements for readability.

---

## Git Workflow

- Main branch: `main`
- One commit in history: `4a84ea2 Add initial HTML structure for Rolnes website`
- Development branches follow the pattern `claude/<description>-<id>`

Commit messages should be short, descriptive, and written in English.

---

## Deployment

No CI/CD pipeline is configured. The site is a static file suitable for any static host (Cloudflare Pages, Netlify, GitHub Pages, Apache/Nginx). The Cloudflare MCP server is available in this environment — use it if deployment to Cloudflare Workers/Pages is needed.

---

## Things to Watch For

- **RTL integrity**: Never add layout CSS (e.g. `float`, `text-align`, `margin`) without confirming it renders correctly in RTL mode.
- **Font availability**: `Tajawal` is not a system font — if adding a `<link>` to Google Fonts is not present, the browser falls back. Consider adding a `@import` or `<link>` for it explicitly.
- **Contact email**: `info@rolnes.com` is the only contact method on the page; keep it current.
- **Copyright year**: Currently hardcoded as `2025` in the footer — update when content is refreshed.
