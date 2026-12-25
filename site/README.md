# ThreatHive reading site

The site builds reviewed Markdown into a consistent research publication. It uses plain HTML, CSS and a small JavaScript enhancement layer; article text and navigation remain available without JavaScript.

## Build and validate

```sh
pip install -r site/requirements.txt
python3 tools/build_site.py
python3 -m unittest discover -s tests -v
python3 tools/update_manifest.py
python3 tools/validate.py
```

The output is committed under `docs/`. Only the explicitly selected pages, screenshots, diagrams, sample catalog, offline code example, license and sanitized JSON evidence are published. Launch drafts, review notes about account settings, tests and operational sources are excluded.

The default URL prefix is `/threathive-research/`. For a different project path, pass `--base /your-project/`. Local previews must serve the built directory under that same prefix. Links, including raw evidence links and assets, use the configured prefix.

## Pages deployment

Activation was attempted on December 25, 2026. GitHub returned HTTP 422: “Your current plan does not support GitHub Pages for this repository.” That initial attempt was blocked while the repository was private. The owner subsequently authorized public visibility; the repository is now public and [Pages is live](https://the-vibe-dev.github.io/threathive-research/). All 56 published files returned HTTP 200 and matched the local build. [Machine-readable deployment status](deployment.json) retains the exact result.


The intended GitHub Pages source is branch `main`, folder `/docs`, with `.nojekyll` preventing template processing. The prebuilt output does not need a custom deployment workflow. GitHub still controls Pages availability and build infrastructure; private-repository eligibility and any account restrictions apply.

The owner authorized changing the repository to public on December 25, 2026. Both the source repository and published Pages content are intended for public access. The public output contains only the curated publication allowlist.

## Reading experience

- Shared navigation with a phone-sized menu, keyboard focus and a skip link.
- Search and topic filters across investigations; empty results are explicit.
- Related reading, generated contents links, reading progress and previous/next links on articles.
- Sample search by hash, date, architecture and class; capture-state filter and CSV download.
- Evidence tables scroll inside their own region on small screens.
- Reduced-motion and print styles; no external font, analytics or application dependency at runtime.

## Visual reference and verification

Two generated concept references guided the library and article layouts. The implemented system retains the existing bee mark, navy/teal/gold palette, white reading surface, thin rules and editorial hierarchy. Verified source prose replaces illustrative concept copy, and reading times are calculated from actual text. The evidence-chain panel uses a compact sequence on desktop and stacked entries on phones.

Visual review compares header/navigation, type hierarchy, palette, reading-column width, table treatment, contents navigation and responsive spacing. Functional tests cover all 23 page links and anchors, publication exclusions and catalog identities. Browser checks cover desktop, phone widths, filters, empty results, menu dismissal, anchors and reading without JavaScript.
