# A SharePoint-shaped fragment exposed a capture defect

<!-- repo-nav:start -->
[Research home](../README.md) · [Investigations index](README.md) · [Artifact catalog](../samples/README.md)
<!-- repo-nav:end -->

> The public sensor retained exactly 4,096 bytes of a request that declared 10,115. Offline decoding still exposed ToolPane serialization and an embedded MZ prefix.

**Research question.** Was a short request a small payload, an interrupted transfer, or a collector bug?

**Evidence scope.** Historical capture and follow-up dates are retained below. Portfolio review: December 25, 2026. This article does not assert a new capture or a new execution.

## Method and retained findings

### Week 13 SharePoint ToolPane request

Two partial POST captures targeted a SharePoint ToolPane-style path. The larger retained object was exactly 4,096 bytes only because the TCP listener performed one `recv(4096)` and finalized the session; the HTTP request declared Content-Length 10,115. The retained object contained a 352-byte header and 3,744 body bytes, leaving 6,371 declared body bytes unavailable.

Offline decoding exposed `MSOTlPn_DWP`, PerformancePoint/Scorecard material, `ExcelDataSet`, `CompressedDataTable`, DataSet/XmlDiffGram, ExpandedWrapper, LosFormatter, ObjectDataProvider/Deserialize and an embedded `MZ` prefix. This strongly matches ToolShell/CVE-2025-53770 exploitation structure, but the missing bytes prevent a complete exploit object or execution claim.

The listener was repaired to read until HTTP completion or bounded limits. A 5,000-byte inert canary verified multi-read preservation. Suricata syntax and one positive/benign negative pair passed; Zeek, Splunk and WAF logic were also packaged.

## What changed our understanding

The fixed 4,096-byte cutoff led back to a single socket read. Repairing the reader improved future evidence; it did not recover the missing bytes from the historical request. An inert multi-read canary tested the engineering correction without replaying an exploit.

## Defensive use

Detection validation and transport completeness must be separate. A recognizable request structure can support a candidate alert while the payload stays incomplete and static-only.

## The length calculation

| Measurement | Bytes |
|---|---:|
| Entire retained request | 4,096 |
| Retained headers | 352 |
| Retained body | 3,744 |
| Declared body length | 10,115 |
| Missing declared body bytes | 6,371 |

Content-Length describes the body, not the whole request. Comparing 10,115 directly with the 4,096-byte capture would undercount the missing body bytes by the header length. The separate measurements make that accounting error visible.

The repaired reader's acceptance criteria included preserving more than one socket read and distinguishing completion from a timeout or configured cap. The historical request stays incomplete regardless of whether the new inert canary passes. This is a general lesson for research pipelines: repair evidence validates the corrected implementation, while original-capture evidence describes what was actually available to the analyst.

## Conclusion and limits

The captured request remains incomplete; its structure matches ToolShell, but execution and a full payload are unproven.

The source record is an investigation result, not a claim of current fleet readiness. No malware bytes or working attack chain accompanies this article.

[Source hashes](../evidence/sharepoint-toolpane-sources.json) · [Public investigation](https://research.sechive.ai/hall-of-fame/sharepoint-toolpane/) · [All investigations](README.md)

<!-- repo-nav:start -->
---

[Previous: New hashes. Incomplete captures.](elf-fragments.md) · [Next: Protocol use is not AI identity](agent-workspace.md)
<!-- repo-nav:end -->
