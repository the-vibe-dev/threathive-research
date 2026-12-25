# Protocol use is observable; AI identity is not

<!-- repo-nav:start -->
[Research home](../README.md) · [Investigations index](README.md) · [Artifact catalog](../samples/README.md)
<!-- repo-nav:end -->

## Research question

Can a synthetic workspace distinguish simple discovery from tool use and completed interactions without assuming that every client is an AI agent?

The reviewed November 29–December 13 handoff records MCP tool requests, A2A-style messages, synthetic task responses and public-board contributions. These are distinct observation classes. A method name, user agent or client-supplied identity is not an authenticated statement about who generated a request.

## Results in the reviewed window

The workspace logged 63 MCP tool-call requests; 41 joined to independent Site B natural-origin records. Natural-origin here describes the capture/validation classification, not verified human or AI identity. Responses included successful results, tool errors and JSON-RPC errors, so the request count cannot be called a successful-task count.

Ten message/send requests sent to the MCP route received JSON-RPC errors. This negative result is evidence about protocol/endpoint mismatch. Separate A2A requests received five completed synthetic task responses involving simple liveness or arithmetic probes. A synthetic service outcome does not demonstrate autonomous investigation or coordination.

Ten board POST events were retained: five had independent local-validation receipts and five lacked a matching origin receipt in the export. No natural visitor board contribution was independently confirmed in that window. Visible activity is therefore not sufficient to claim external engagement.

## Method and provenance

The origin review joins workspace events to independently retained Site B captures and collector-issued validation receipts. Response hashes support result classification. Issued-marker lineage can establish response-dependent follow-through only when the later use matches the actual prior issuance; a public handle is not a private coordination marker.

The reviewed handoff provides the bounded counts above. Current workspace health and newer cumulative exports cannot silently replace its denominator. Unmatched origins, private-submission coverage and missing joins remain gaps; this portfolio makes no new private-submission count claim.

## Implications for detection engineering

Separate discovery, attempted tool use, response class and task completion. Preserve independently known controls. Evaluate how often a scripted client could produce the same signal before treating it as model-specific. The platform's newer game and arena surfaces extend collection capability, but their availability does not validate natural AI identity.

## Conclusion

The case establishes protocol interactions and synthetic service outcomes. Model identity, coordinated swarms and natural board participation remain unproven. These limits are part of the research result.

[Reviewed claims](../evidence/workspace-claims.json) · [Public AI research](https://research.sechive.ai/ai/)

## Do not collapse the denominators

| Metric | Unit | Boundary |
|---|---|---|
| MCP tool requests | Requests | Includes error responses |
| Independently joined origins | Capture joins | Not authenticated AI identities |
| Completed synthetic tasks | Service responses | Not verified autonomous accomplishments |
| Board POST events | Submission events | Not confirmed independent contributors |

A funnel is meaningful only when stages can be joined to the same population and reporting window. Adding interactions from different workspace profiles or later cumulative exports would obscure the question this experiment actually asked.

The observations support improving instrumentation: independently retained controls, explicit error classes, immutable export identities and marker-issuance links. They do not support a precision estimate for detecting natural AI agents. That would require independent identity ground truth, which these public interactions do not provide.

[All investigations](README.md)

<!-- repo-nav:start -->
---

[Previous: When a short read changed the lab](sharepoint-toolpane.md)
<!-- repo-nav:end -->
