# A downloader hidden in a Wi-Fi setting

<!-- repo-nav:start -->
[Research home](../README.md) · [Investigations index](README.md) · [Artifact catalog](../samples/README.md)
<!-- repo-nav:end -->

## A configuration field became an evidence lead

The November 29–December 13 archive retained four complete ARM-sensor request bodies whose MAC-address field contained encoded command material. Offline interpretation identified a common architecture-selection template across different dates and observed sources. The interesting relationship is a shared instruction template, not proof of a shared operator.

The investigation separated the received request from the executable that the request proposed downloading. A complete HTTP body can establish what was sent to the lure. It cannot establish that a shell interpreted the field, selected an architecture, contacted a host, received a child, or executed it. Those are separate transitions requiring separate evidence.

## Method

The retained body hash and completeness metadata anchor each observation. Offline normalization lets differently encoded requests be compared without executing their contents. The public extract retains body identities and the normalized-template identity but omits the runnable instruction sequence. Comparing these identities across days is reproducible without publishing a loader.

## Later correction

A December 16 case correction establishes **five** complete request bodies, two referenced payload hosts, and an architecture-selection retrieval template. The original four-request count remains correct for its narrower reviewed window. The later observation extends the case rather than rewriting the earlier window.

The required downloader question remains PARTIAL. Target-side execution, an exact emitted child request, returned child bytes and child execution were not observed. The fifth request does not close any of those gaps.

## Defensive value

An inventory/configuration endpoint receiving encoded interpreter syntax in a hardware-address field is useful request-level evidence. A practical detector should be evaluated against benign configuration submissions and alternative encodings before promotion. The platform's offline Wi-Fi detector work is a research candidate; this article does not claim a deployed prevention rule.

## What the evidence does not establish

No acquired executable, confirmed malware family, successful target exploitation or coordinated actor identity follows from these request bodies. A common template can be reused by unrelated clients. The catalog therefore lists request hashes as request identities, not complete distributed-malware indicators.

[Four-request extract](../evidence/wifi-requests.json) · [December 16 correction](../evidence/wifi-correction.json) · [Public window](https://research.sechive.ai/investigations/F-wifi-client-loader/)

## A four-stage claim ladder

| Stage | Evidence in this case |
|---|---|
| Input received | Complete captured request bodies |
| Intended instruction identified | Offline-decoded architecture-selection template |
| Child retrieved | Not observed |
| Child executed | Not observed |

This ladder is intentionally asymmetric: strong evidence at an earlier stage cannot fill a later gap. A request may contain valid shell syntax while the receiving lure never invokes a shell. Similarly, a syntactically valid URL says nothing about whether its endpoint returned a file.

The December 16 correction is included as a separate public-safe extract with its own source digest. It preserves both the increased request count and the still-open downloader question. The source records are cited rather than reproducing the encoded command or a ready-to-run retrieval sequence.

[All investigations](README.md)

<!-- repo-nav:start -->
---

[Previous: After the scanner found a local success](ssh-propagation.md) · [Next: New hashes. Incomplete captures.](elf-fragments.md)
<!-- repo-nav:end -->
