# Maintaining this research edition

1. Select dated observations and the relevant corrections. Verify original source and archive-member hashes before drafting.
2. Update the private source ledger outside this repository. Public extracts contain only allowlisted fields and source digests.
3. Keep capture, analysis and publication dates separate. Reconcile sample identities and denominators before changing summary counts.
4. Preserve negative results and unresolved questions. Never replace an expected historical hash with newer bytes to clear an error.
5. Review all text, figures, screenshots and fixtures for secrets, private infrastructure and executable captured content.
6. Run the offline tests and validator. Refresh the content manifest after intentional edits with `python3 tools/update_manifest.py`; then run validation again.
7. Push the reviewed changes. Public visibility and site deployment remain separate owner decisions.

## Public-site backlink

A [reviewed patch](integration/public-site-backlink.patch) and [rollout note](integration/README.md) are staged in this repository. After this repository is public, add “Research repository” to the site's Project navigation and About links, pointing to https://github.com/the-vibe-dev/threathive-research. Use the existing static release builder and manifest-verified publisher. This edition does not change or deploy that integration.

## Source and review policy

Historical sources can support narrow statements even when the wider case store has unresolved references. If a featured claim loses its independently verified basis, remove or qualify that claim; do not silently inherit a newer case conclusion. Routine evidence refreshes must never execute samples or contact indicator destinations.

## GitHub Pages edition

Update the source Markdown and `site/` design files, rebuild with `python3 tools/build_site.py`, then run the full tests and refresh the manifest. Commit the generated `docs/` output with its source changes. [Build and publishing instructions](site/README.md) describe the publication allowlist and project-path configuration.
