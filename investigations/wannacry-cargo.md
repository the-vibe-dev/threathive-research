# Windows DLL lineage: different wrappers, convergent cargo

<!-- repo-nav:start -->
[Research home](../README.md) · [Investigations index](README.md) · [Artifact catalog](../samples/README.md)
<!-- repo-nav:end -->

> Parent DLLs exported PlayGame, installed Windows services in contained runs, and dropped executables. Recursive carving found different wrappers around a convergent logical .wnry inventory.

**Research question.** Do changed parent hashes represent different behavior, different packaging, or a shared embedded inventory?

**Evidence scope.** Historical capture and follow-up dates are retained below. Portfolio review: December 25, 2026. This article does not assert a new capture or a new execution.

## Method and retained findings

### WannaCry-compatible Windows lineage

Week 10 established complete parent DLLs exporting `PlayGame`, service installation through `mssecsvc2.0`/`mssecsvc2.1`, and dropped `mssecsvc.exe`/`mssecsvr.exe` relationships. Resource extraction promoted embedded PE files rather than treating them as strings. A selected closely related pair differed by eight bytes while retaining comparable code structure; that narrow result is not generalized to every parent.

Week 11 recursive analysis followed W/101 to the first PE, R/1831 to a second executable, and then into archive resources. Seven outer/second-level wrappers produced four physical archive hashes, but the logical metadata converged: two 32-entry XIA inventories matched; two 16-entry appended archives matched the corresponding subset; common messages and `r.wnry` matched; every archive declared `s.wnry` as 3,038,286 bytes with packed size 3,009,375 and CRC `6B346763`.

7-Zip returned unexpected-end, headers, unconfirmed-start and encrypted-file data errors. Extracted `s.wnry` sizes therefore represent partial recovery, not distinct payloads. Final assessment: structurally different wrappers and physical archive representations around the same logical WannaCry-style cargo inventory.

## What changed our understanding

Recursive resource analysis made the parent-to-child relationship reviewable. Physical archive identity and logical inventory identity answer different questions. Extraction failures were retained rather than being converted into new malware variants.

## Defensive use

Service creation and dropped-file relationships are stronger investigation pivots than a family label alone. Match a specific sample and experiment before making a behavioral assertion; provider labels are supporting context.

## Identity at each layer

| Layer | What was compared | What it does not imply |
|---|---|---|
| Parent DLL | Exact bytes, exports and code structure | Every related parent behaves identically |
| Extracted PE resources | Resource lineage and child identities | Extraction alone proves child execution |
| Archive wrappers | Physical hashes and structure | Each wrapper contains novel logical cargo |
| Logical inventory | Entry metadata and shared contents | Every declared entry was recovered completely |

This layered view is more useful than a single family verdict. A service observed during a contained parent run is a runtime finding for that experiment. A resource extracted from the same parent is a derived object. An incomplete archive member remains an extraction limitation, even when its declared metadata resembles a well-known payload.

The later November/December DLL comparisons provide a separate static-lineage observation: unchanged executable-section hashes can coexist with changed resource bytes. Those later captures must retain their own transfer-completeness and execution status. The historical parent run cannot supply missing provenance for a new transfer.

## Conclusion and limits

Partial s.wnry extraction remains partial; this is WannaCry-compatible lineage, not a claim of a new ransomware outbreak.

The source record is an investigation result, not a claim of current fleet readiness. No malware bytes or working attack chain accompanies this article.

[Source hashes](../evidence/wannacry-cargo-sources.json) · [Public investigation](https://research.sechive.ai/hall-of-fame/wannacry-cargo/) · [All investigations](README.md)

<!-- repo-nav:start -->
---

[Previous: One loader. Ten binaries.](arm-loader.md) · [Next: Three archives. One PHP payload.](php-archive-portal.md)
<!-- repo-nav:end -->
