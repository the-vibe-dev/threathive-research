# Public-site integration, staged only

The adjacent patch adds a research repository link to the shared navigation. Apply only after the GitHub repository is public, in the operational source checkout, with a clean scoped patch review. Run a dry-run check against the then-current builder before application. Rebuild and validate the static release through the existing publisher; verify the link from homepage and About. Roll back by restoring the prior verified static release. No site change was applied in this edition.
