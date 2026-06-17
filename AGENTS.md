# AGENTS.md

## Purpose
This project is a static barber shop website built with plain HTML, CSS, and minimal JavaScript. It does not use a frontend framework or build tool.

## Key files
- `index.html` — current single-page landing page for the site.
- `about.html`, `services.html`, `gallery.html`, `reviews.html`, `contact.html`, `location.html`, `booking.html` — legacy / separate page content that can be used as content reference.
- `img/` — image assets, including `LOGO.jpg`.

## Codebase conventions
- Single-file pages contain full inline CSS and scripts.
- The site uses a dark theme with gold accents and a modern barber-brand layout.
- Navigation is built with plain HTML anchors and a small mobile menu script.
- Avoid introducing package managers, build systems, or frameworks unless explicitly requested.

## Recommended agent behavior
- Prioritize edits in `index.html` for the landing page.
- Preserve existing visual style and text hierarchy when adding sections.
- Keep changes self-contained; prefer inline CSS updates over moving to external build tooling.
- When updating the logo or header, use `img/LOGO.jpg` and align it with the existing dark/gold theme.
- If a user asks for a site consolidation, merge page content into `index.html` rather than creating a new architecture.

## Notes
- There is no README, package manifest, or build configuration in this workspace.
- `index.html` is the best starting point for website changes.
