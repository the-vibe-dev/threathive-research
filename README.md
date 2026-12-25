<p align="center"><img src="assets/banner.png" alt="ThreatHive — The Internet Knocked" width="100%"></p>

# ThreatHive Research

**Internet-facing collection. Isolated malware research. Evidence you can follow.**

ThreatHive is my honeynet collection and malware research platform. I built it to connect the work between a suspicious request and a defensible finding: preserving bytes, deciding what is safe to analyze, running bounded experiments, linking related observations, and explaining what the evidence actually proves.

This repository is the curated research and engineering companion to the [public research site](https://research.sechive.ai/). It contains eight investigations, six system chapters, a reviewed artifact catalog, sanitized evidence, and small offline code examples. It is a portfolio edition, not a turnkey lab installer.

**[Read the website](https://the-vibe-dev.github.io/threathive-research/) · [Website build](site/README.md) · [Explore investigations](investigations/README.md) · [System design](system/README.md) · [Sample catalog](samples/README.md) · [Live site](https://research.sechive.ai/live/)**

## A clearer way to explore

The new reading site adds investigation search, topic filters, chapter navigation, article contents and a searchable artifact catalog.

![Redesigned investigation library](assets/pages-library.png)

[Build and publishing details](site/README.md) · [Phone reading view](assets/pages-article-mobile.png)

## Start with three stories

| Investigation | What it demonstrates |
|---|---|
| [One loader, ten architecture-matched binaries](investigations/arm-loader.md) | Provenance, architecture routing, contained runtime evidence |
| [Three archive names, one PHP payload](investigations/php-archive-portal.md) | Content correlation, layered analysis, careful interpretation of a negative canary |
| [A SharePoint-shaped fragment exposed a capture defect](investigations/sharepoint-toolpane.md) | Connecting an analysis limitation to a tested engineering repair |

Other studies cover [Windows DLL lineage](investigations/wannacry-cargo.md), [SSH self-transfer](investigations/ssh-propagation.md), [encoded device requests](investigations/wifi-loader.md), [incomplete ELF captures](investigations/elf-fragments.md), and [MCP/A2A evidence](investigations/agent-workspace.md).

## The system behind the findings

![Logical system architecture](assets/architecture.svg)

Four public collection sensors cover Windows, physical ARM, network-honeypot and web-lure surfaces through dedicated cloud edges. Evidence flows to a separate collector, normalization pipeline and case engine. Eligible artifacts move into isolated architecture-specific analysis lanes. Reviewed findings reach the public site through a static, hash-verified publishing path.

The engineering work includes source-address preservation, capture-completeness gates, resumable verified exports, immutable runner snapshots, process/network attribution, recovery controls and explicit publication review. The [containment chapter](system/containment.md) explains the boundaries; the [evidence chapter](system/evidence.md) explains why a matching hash alone is not enough.

## A dated snapshot, with limits

The retained fleet gate passed for the **December 24, 2026 dataset**, generated at **04:45:08 UTC**. The public release reviewed for this edition contains **221 manifest-verified files**. These are dated observations, not an uptime guarantee or a new containment audit.

The historical case audit has unresolved references. Each featured historical article was checked against its own retained source package; this does not certify the entire case database. Capture fragments stay fragments, controlled successes stay controlled, and a protocol request does not establish AI identity. See the [review record](REVIEW.md).

## Explore the public interface

![Public research homepage, retained December 24 release](assets/homepage.png)

[Site screenshots and capture notes](assets/README.md) include the investigation layout and the live-feed interface. The site carries dated field reports, reviewed investigations, sample identities and a rolling sanitized feed. This repository adds narrative depth and inspectable engineering examples.

## Run the offline examples

```sh
pip install -r site/requirements.txt
python3 -m unittest discover -s tests -v
python3 tools/validate.py
```

Python 3.11+ is sufficient for the offline examples. Site builds and the full test suite also use the pinned Markdown dependency in `site/requirements.txt`. No credentials or malware are required for local checks. The [examples](examples/README.md) demonstrate conservative eligibility, ordered finalization and allowlisted evidence projection. They are teaching adaptations, not production deployment controls.

## Project and reuse

By **Charles Vosburgh** · [GitHub](https://github.com/the-vibe-dev)

[Credits and license](NOTICE.md) · [Publication method](MAINTAINING.md) · [LinkedIn launch draft](launch/linkedin.md)

The source repository is public following owner approval. The [GitHub Pages site](https://the-vibe-dev.github.io/threathive-research/) is live and publishes the curated `docs/` output. See [deployment status](site/deployment.json). No malware downloads or operational secrets are included.
