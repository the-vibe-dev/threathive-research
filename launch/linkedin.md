# LinkedIn launch draft — publish only after repository review

I built ThreatHive to follow internet-facing activity from the first request to an evidence-backed finding.

The project now has a public research site and a companion research repository covering the system design, containment model, malware investigations and the engineering lessons that came out of them.

A few examples:

- One retained loader led to ten unique binaries tested in architecture-matched, isolated lanes.
- Three differently named archives contained the same PHP payload. The follow-up also preserved what the canary did not prove.
- A SharePoint-shaped request exposed a short-read capture defect. Fixing the reader improved future collection without pretending the missing historical bytes had been recovered.

The part I care about most is the boundary between observation and conclusion. A hash match does not prove transfer completeness. A successful response does not prove exploitation. A tool call does not prove an AI agent sent it.

ThreatHive brings together collection, verified evidence handling, isolated analysis, case continuity, detection research and public reporting. The repository includes diagrams, sample identities, source hashes and offline examples of the controls behind those decisions.

Research: https://research.sechive.ai/
Repository: https://github.com/the-vibe-dev/threathive-research

#CyberSecurity #DetectionEngineering #MalwareAnalysis #ThreatResearch

---

Publishing note: the repository link will work for the public only after visibility is deliberately changed. This draft has not been posted.
