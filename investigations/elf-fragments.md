# Two large ELF captures were fragments of an older file

<!-- repo-nav:start -->
[Research home](../README.md) · [Investigations index](README.md) · [Artifact catalog](../samples/README.md)
<!-- repo-nav:end -->

## The initial ambiguity

Two x86-64 ELF captures in the November 29–December 13 window had distinct hashes. Treating every new hash as a new malware sample would have overstated the result. Their retained byte ranges instead matched exact prefixes of a historical parent object.

## Method and result

The comparison hashes the parent prefix at each fragment's retained length. Equality between that prefix hash and the fragment hash supports the precise relationship “exact prefix of.” File sizes and ELF section-table offsets provide an independent structural check: a referenced structure beyond the retained end cannot be inspected as though it exists.

The public comparison JSON records the parent identity, retained lengths, prefix hashes, capture dates and capture states. It is sufficient to review the reported relationship without distributing either the large parent or the fragments. The raw bytes remain private.

Both captures remain PARTIAL and STATIC_ONLY in the reviewed window. This is a useful positive result about artifact identity and a negative result about completeness. It does not justify execution, reconstruction of missing content, or treating the two fragment hashes as complete-payload IOCs.

## Why this changed the workflow

Deduplication by full SHA-256 answers “are these exact bytes already known?” Prefix comparison answers a different question: “are these retained bytes a portion of a known object?” The two checks complement each other. Neither independently proves that the original transfer completed or identifies an operator.

A later complete reacquisition would be a separate artifact with its own provenance. It would not retroactively complete the historical capture. This distinction prevents reporting software from converting a successful hash lookup into an execution-eligibility decision.

## Defensive use and limits

Preserve fragment identities for internal evidence correlation. Prefer independently complete objects for distributed-malware indicators, and keep transfer completeness visible in analyst interfaces. A matching header or short magic prefix alone is much weaker than the full retained-prefix comparison used here.

No fragment was executed in this reviewed window. The historical parent's behavior cannot simply be assigned to every fragment capture.

[Comparison evidence](../evidence/fragment-comparison.json) · [Public investigation](https://research.sechive.ai/investigations/F-fragment-prefix/)

## Two identities, two purposes

| Identity | Appropriate use | Inappropriate promotion |
|---|---|---|
| Fragment SHA-256 | Locate the exact retained evidence | Label the complete distributed malware |
| Parent SHA-256 | Identify the independently retained parent | Declare the fragment transfer complete |
| Parent-prefix SHA-256 | Verify the retained-byte relationship | Infer a common operator |

A fragment can still be valuable. It may establish a transfer attempt, identify a known byte prefix, or reveal a systematic capture ceiling. The failure is not retaining incomplete material; it is hiding its state from downstream tools.

This case is why the example eligibility function tests completeness separately from the hash-verification flag. Its negative test deliberately supplies a verified hash and a PARTIAL transfer. The result remains ineligible for further dynamic review, demonstrating that identity confidence cannot override a missing-completeness condition.

[All investigations](README.md)

<!-- repo-nav:start -->
---

[Previous: A downloader hidden in a Wi-Fi setting](wifi-loader.md) · [Next: When a short read changed the lab](sharepoint-toolpane.md)
<!-- repo-nav:end -->
