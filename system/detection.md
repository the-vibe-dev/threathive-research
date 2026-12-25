# Case memory and detection engineering

<!-- repo-nav:start -->
[Research home](../README.md) · [System index](README.md) · [Artifact catalog](../samples/README.md)
<!-- repo-nav:end -->

The case engine carries relationships, questions and evidence limits across collection windows. An exact identity or byte relationship can reopen research; it does not automatically establish a malware family or operator. Required unanswered questions remain visible after an execution completes.

Site A combines community Suricata signatures with reviewed local rules. Site B records versioned web-request traits. Windows contributes native host telemetry and IIS request candidates. ARM contributes device-request and decoy-session observations. Each path has its own interpretation limits.

The public live feed separates rule matches, exploit-trait candidates and lure triggers. Wazuh-indexed references show ingestion into the monitoring path; they are not automatically promoted research findings. Sigma candidates require evidence-linked review and positive/negative fixtures before any deployment or upstream contribution claim.

A detector's evidence should include what matched, what did not match, the exact tested version, and whether it is a concept, offline candidate or deployed rule. No-match provider results do not establish benignness. ATT&CK labels organize research; they do not turn analyst actions into malware behavior.

The retained December 21 case validation report contains 178 missing/mismatched-reference errors. The selected articles are checked against independently retained source packages. This scoped verification does not repair or certify the full case store.

[Source identity](../evidence/system-detection.json) · [System index](README.md)

<!-- repo-nav:start -->
---

[Previous: Automation & reliability](automation.md) · [Next: Publishing & AI research](publishing.md)
<!-- repo-nav:end -->
