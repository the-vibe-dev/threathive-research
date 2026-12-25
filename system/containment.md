# Containment and recovery

<!-- repo-nav:start -->
[Research home](../README.md) · [System index](README.md) · [Artifact catalog](../samples/README.md)
<!-- repo-nav:end -->

The public sensor's job is to observe and preserve. Captured malware is never run on a sensor, edge, router, collector, fake-service host or acquisition node. The sensor networks are separated from each other and from the trusted LAN. Initiating source addresses are preserved; general sensor egress and sensor SNAT are prohibited.

Dynamic research takes place in designated disposable lanes after provenance, completeness, architecture, preflight and recovery gates. The fake-network environment has no general internet route or forwarding function. It records requests and can provide controlled local responses. A locally accepted connection is not evidence of attacker-side success.

The physical ARM execution lane needs its own state restoration and Wi-Fi-down checks; a VM snapshot is not a substitute for physical-device recovery. VM lanes preserve evidence before reverting and must re-establish readiness afterward. If a sample creates descendants or persistent targets, cleanup and capture closure cover those descendants as well.

Public-service canaries, source preservation, telemetry freshness and recovery checks answer different questions. A service responding to HTTP does not prove collection completeness. An offline analysis lane does not establish that it is safe to execute when brought online.

The retained standalone isolation receipt is dated September 2. Later handoffs contain scoped isolation and repair records, but this portfolio review did not perform a fresh network-wide containment assessment. December 24 collection health must not be presented as a new independent containment audit.

[Source identity](../evidence/system-containment.json) · [System index](README.md)

<!-- repo-nav:start -->
---

[Previous: Architecture](architecture.md) · [Next: Evidence & provenance](evidence.md)
<!-- repo-nav:end -->
