# Changelog — Memetic Media

All notable changes to this site. Dates are ET.

## 2026-12-02

### Changed

- Header wordmark is an original MEMETiC MEDiA drawing (outlined SVG, currentColor so letters go light on the dark header): wide, low, monoline letters, lowercase i's, and a circular-dot motif under each M, above each i, and in the A. It is not Space Age or Abnes: neither font is free for commercial or logo use. Source, license note, and a side-by-side comparison (including Robert's reference) live in `assets/logo/`.
- On the Memetic Media hub only, the public person name is now Metta (artist name): hero lede, studio paragraph, JSON-LD Person/founder, meta author, and footer byline. The contact address stays robert@agentops.studio. No other sites, repos, or URLs were renamed.


- Added a muted, looping visuals reel (and a bismuth crystal hero background) sourced from copies of public-safe clips in the Google Drive folder Visuals (master). Videos are lazy, playsinline, muted, looping, with poster-image fallback when the viewer prefers reduced motion.

### Fixed
- Removed the dead LiTHOS link from the Memetic Media network footer on the homepage and the 404 page. `https://iamm3ta.github.io/lithos-studio/` returns 404 because the lithos-studio repo is private. The shared footer renderer in `builder/build.py` now skips that entry so a rebuild will not put it back.

- Removed the dead "Meet LiTHOS" card and the LiTHOS organization entry from the homepage JSON-LD. The lithos-studio URL still returns 404, so the card and structured-data URL were sending visitors and crawlers to a dead page. The branch grid now lists the four live branches (Agent Ops Studio, LedgerWright, Memetic Visuals, MORPHOS). The builder will not put the card or the LiTHOS JSON-LD back on a rebuild. No other network links, prices, or CTAs were changed.

## 2026-11-23 — v1.0.1 CI fix

### Fixed
- Pages deploys failed intermittently with 'No artifacts named "github-pages" were found' even though the artifact was uploaded: deploy-pages queried it about one second after upload, in the same job, before it was indexed. The workflow now uses separate build and deploy jobs (GitHub's reference layout) plus one retry after 30 seconds. Action versions unchanged (upload-pages-artifact@v5 + deploy-pages@v5 are a matched pair); concurrency was not cancelling runs (`cancel-in-progress: false`).

## 2026-11-23 — v1.0.0 launch

- First public version at https://iamm3ta.github.io/memetic-media/ (github.io; no custom domain yet).
- Shared Memetic Media template: header, network footer cross-linking all six sites, shared `css/site.css`.
- Full SEO set: title, description, canonical, OG/Twitter with 1200x630 `assets/og.jpg`, JSON-LD, sitemap.xml, robots.txt, favicons, alt text.
- GitHub Actions Pages workflow with a no-CNAME guard and an SEO smoke check.

### Verified (live, 2026-11-23 ET)
- Lighthouse 12.8.2 (mobile, headless Chrome) on https://iamm3ta.github.io/memetic-media/: Performance 100 · Accessibility 100 · Best Practices 100 · SEO 100.
- Pages settings: HTTPS enforced (`https_enforced: true`), no CNAME.

### Fixed
- Pages workflow: grant `actions: read` so deploy-pages@v5 can find the uploaded artifact (first deploy failed without it).
