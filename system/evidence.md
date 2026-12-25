# Evidence integrity and the claim boundary

<!-- repo-nav:start -->
[Research home](../README.md) · [System index](README.md) · [Artifact catalog](../samples/README.md)
<!-- repo-nav:end -->

A SHA-256 identifies retained bytes. It does not prove that all intended bytes arrived, that the file is structurally valid, or that it is eligible to execute. ThreatHive records these as independent facts. Fragments, complete distributed artifacts, reconstructed objects, extracted resources and locally generated fixtures retain distinct identities.

New case references to mutable outputs are frozen into content-addressed evidence before claims are committed. Corrections are appended rather than silently replacing the historical record. A source that can no longer be verified remains a named limitation.

![Evidence lifecycle](../assets/evidence.svg)

Runtime reporting separates raw packets, parsed events, sample-attributed observations, process-correlated events and established application behavior. Strings do not become runtime capabilities. A failed loader does not automatically mean the malware crashed. A contained replay is a separate experiment from the original public capture.

Metrics carry an observation scope: a run, a UTC day, a bounded window or cumulative inventory. Missing evidence is unavailable, not zero. An early daily export is not a complete-day denominator merely because it has that day's filename.

The sample catalog demonstrates these rules with fragments, request bodies and historical DLL dispositions. The offline eligibility example demonstrates conservative checks on synthetic metadata only; it does not launch a sample.

[Source identity](../evidence/system-evidence.json) · [System index](README.md)

<!-- repo-nav:start -->
---

[Previous: Containment & recovery](containment.md) · [Next: Automation & reliability](automation.md)
<!-- repo-nav:end -->
