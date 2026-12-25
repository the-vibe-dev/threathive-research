# From one loader to ten CPU-matched binaries

<!-- repo-nav:start -->
[Research home](../README.md) · [Investigations index](README.md) · [Artifact catalog](../samples/README.md)
<!-- repo-nav:end -->

> An August 26 ARM sensor loader made eleven exact child requests. Ten unique complete ELFs started in matched lanes and produced 492 process-attributed network events.

**Research question.** How much of a loader campaign can be established from exact retained requests and independently identified binaries?

**Evidence scope.** Historical capture and follow-up dates are retained below. Portfolio review: December 25, 2026. This article does not assert a new capture or a new execution.

## Method and retained findings

### Week 9 loader campaigns and August 26 correction

The strongest loader campaign is sourced to the August 26 ARM public-sensor analysis, not the August 14-20 weekly compilation. Sensor session `940df67c9b29` exposed an exact loader URL. ThreatHive reacquired the loader, hashed it as `e9b59b20c87c0572ae8b4ff8a6a8fef8d5b56620d6ecb035f9abe19934da23f6`, and parsed it without execution.

Eleven exact child requests yielded ten unique, authenticated, structurally valid complete ELFs. All ten started in architecture-matched lanes. The set covered ARM32, x86, MIPS big/little endian, PowerPC and x86-64. Filenames did not always reliably describe ELF identity. Started processes retained 492 process-attributed socket events and nineteen distinct endpoint selections, concentrated on TCP/3478 and TCP/19302. Sink acceptance is contained network behavior, not attacker-side success.

A separate Site A exact-request campaign on the same date yielded nine requests and nine unique objects, with seven application starts in its final campaign state. The two campaigns remain separate.

## What changed our understanding

The engineering lesson is architecture routing. A filename is an operator-selected label; the executable header and the chosen execution lane determine whether a test is meaningful. Deduplication also matters: eleven requests did not mean eleven unique payloads.

## Defensive use

Keep delivery observations, unique artifacts and successful process starts as separate counters. A detection can describe an architecture-selection pattern without claiming that every referenced child was delivered to a real victim.

## Read the counts as an evidence chain

| Stage | Retained result | Interpretation |
|---|---|---|
| Literal child requests | 11 | Request identities, not unique binaries |
| Unique complete ELFs | 10 | Deduplicated byte identities |
| Matched-lane starts | 10 | Application starts in contained experiments |
| Process-attributed socket events | 492 | Runtime network attempts, not established C2 |
| Distinct endpoint selections | 19 | Experiment observations, not contacted public victims |

The independent Site A campaign in the source record must not be added to these counts as if it were part of the same loader. Its request inventory and final run state have their own scope. This separation is also why a figure should identify the originating campaign rather than simply display a total number of “samples analyzed.”

A useful reproduction of the reasoning starts with artifact identity, then follows the request-to-child relation and architecture decision into the individual run. The public package provides the narrative and its hash-bound source; executable inputs and raw runtime traces remain private. Consequently, readers can inspect the claim boundary here but cannot independently rerun those historical experiments from this repository.

## Conclusion and limits

The ten starts were contained experiments. Sink acceptance does not show attacker-side deployment success.

The source record is an investigation result, not a claim of current fleet readiness. No malware bytes or working attack chain accompanies this article.

[Source hashes](../evidence/arm-loader-sources.json) · [Public investigation](https://research.sechive.ai/hall-of-fame/arm-loader/) · [All investigations](README.md)

<!-- repo-nav:start -->
---

[Next: Different wrappers, convergent cargo](wannacry-cargo.md)
<!-- repo-nav:end -->
