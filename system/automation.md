# Automation and reliability

<!-- repo-nav:start -->
[Research home](../README.md) · [System index](README.md) · [Artifact catalog](../samples/README.md)
<!-- repo-nav:end -->

The daily pipeline chains ingress canaries, service checks, telemetry, verified exports, artifact intake, canonical facts, case updates, staging, reports and dashboard generation. Health failures are retained even when collection continues to preserve usable evidence. Recovery is a later observation, not a reason to erase the failed attempt.

An immutable source snapshot prevents edits to a long-running shell workflow from changing its remaining instructions mid-run. Bounded guest-agent transfers and hash-bound resume logic reduce the risk of treating interrupted exports as complete inputs. Same-day reuse requires verification rather than trusting a filename.

Several investigations directly improved the platform: a fixed-size HTTP read became a completeness-aware reader; Windows telemetry parsing learned both native JSON and syslog envelopes; IIS forwarding retained bookmark and locked-file failure states. These are engineering outcomes with scoped tests and deployment receipts, not evidence that all operational failure modes are solved.

On-demand analysis dependencies are intentionally separate from always-on collection. An offline acquisition dependency can block a follow-up experiment without making every public sensor unhealthy. Conversely, a running process or a successful TCP handshake is insufficient proof of the complete evidence path.

This repository runs only portfolio integrity checks and synthetic examples. It contains no collection cron, deployment credential or production runner.

[Source identity](../evidence/system-automation.json) · [System index](README.md)

<!-- repo-nav:start -->
---

[Previous: Evidence & provenance](evidence.md) · [Next: Cases & detection](detection.md)
<!-- repo-nav:end -->
