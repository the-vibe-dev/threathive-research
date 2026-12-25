# Architecture: collection, evidence, analysis, publication

<!-- repo-nav:start -->
[Research home](../README.md) · [System index](README.md) · [Artifact catalog](../samples/README.md)
<!-- repo-nav:end -->

ThreatHive collects internet-facing activity through four independently routed public sensors: Windows, physical ARM, a network honeypot and a web lure. Dedicated cloud edges and encrypted tunnels carry traffic to isolated sensor zones while preserving the initiating source address. The collection ARM board is distinct from the physical ARM analysis lane.

Sensors retain logs and inert artifacts. A separate collector receives narrowly permitted telemetry and verifies guest exports before normalization. Public sensor VMs use guarded hypervisor/guest-agent control instead of gaining trusted management interfaces. Retired remote sites are historical evidence sources, not current service dependencies.

Normalization feeds canonical observations and a persistent case engine. Completeness and architecture checks determine whether an artifact is eligible for an isolated analysis lane. Windows, Linux and architecture-specific experiments retain independent execution, capture and recovery evidence. Follow-up acquisitions are separately governed and are not public-sensor egress.

The private operational dashboard and public research site have different audiences and data contracts. Reviewed static releases and a bounded sanitized feed are sent outward to the public host. The public site has no inbound control path to the lab.

![Logical architecture](../assets/architecture.svg)

The diagram deliberately describes roles rather than deployable addresses, bridge names or firewall commands. It is a portfolio explanation, not a network configuration template.

[Source identity](../evidence/system-architecture.json) · [System index](README.md)

<!-- repo-nav:start -->
---

[Next: Containment & recovery](containment.md)
<!-- repo-nav:end -->
