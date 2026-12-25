# Three archive names, one PHP payload

<!-- repo-nav:start -->
[Research home](../README.md) · [Investigations index](README.md) · [Artifact catalog](../samples/README.md)
<!-- repo-nav:end -->

> Three complete November 13 and 20 multipart uploads carried differently named ZIPs with the same 23,667-byte PHP member. Five offline decode layers yielded 37,195 bytes of PHP source. A later contained callback led to a Bengali-language password form; a unique canary URL was echoed but no fetch appeared in the checked Site B log.

**Research question.** Did repeated uploads install a webshell, and what did the later callback actually establish?

**Evidence scope.** Historical capture and follow-up dates are retained below. Portfolio review: December 25, 2026. This article does not assert a new capture or a new execution.

## Method and retained findings

## 1. Repeated archive upload with obfuscated PHP member

Site B recorded three complete 18,980-byte multipart POSTs from `103[.]59[.]160[.]82` to `/index.php?option=com_sppagebuilder&task=asset.uploadCustomIcon`: 13 November 16:44:20, 20 November 00:00:05, and 20 November 20:52:26 UTC. The request hashes are `72a8b0d9dc92f742a619ef52778c994b37bdedeae12f74121746a6ff6378e249`, `75a21052c40514058f62a62c34b01bc24c09f8b01b54083f074f85e8bd79de07`, and `839b79eeb416d42be6bc909945c4240226994be33d25159341f8da7a9c45a9fd`. All have `HTTP_DECLARED_LENGTH_MATCHED` capture state.

Offline ZIP parsing found five entries per request: `selection.json`, `style.css`, a four-byte `.ttf` decoy, `fonts/.htaccess`, and a 23,667-byte `.PHP` file. The random-looking filenames differed, but the PHP member was identical in all three: SHA-256 `2725317140932dc2ab83e12c73aaee96c42b2fd09bb8190f493a56670a0422d0`. The `.htaccess` member requested PHP handling for the uppercase extension. Safe offline decoding of reversed Base64 and DEFLATE layers yielded a 37,195-byte PHP source layer, SHA-256 `453d6e1676ab50ed0418aa9745ab35854c60c896f8f9e2fb50493ffe173fe039`. Its static functions include file management and command execution; it references `hxxps://bdkar[.]top/filee/php/api.php`. The payload self-label is “WSO BYPASS BDKR28”; this is not actor attribution.

The three client responses were HTTP 200 and gzip encoded. All decompressed to a page saying “File import is temporarily unavailable.” This supports upload attempts carrying code, not installation, webshell execution, or callback. The route is SP Page Builder-style; an exact product version or CVE is not established. CASE-2026-0026 preserves the claims and original evidence locators. `ANALYSIS_HANDOFF/supporting/sppb-public-evidence.json` provides request, archive-member, decode-layer, and response hashes without executable source.

## Observed result

The signed, bounded gather job `d7f72bac-93f2-44e7-8116-b805fccb0b02` sent the modified body to the exact observed callback endpoint `hxxps://bdkar[.]top/filee/php/api.php`. Its retained manifest records HTTP 200, a complete chunked response, 1,359 response bytes and SHA-256 `b64d1d37381cbb329ccbb8870379b0c314062595215f0ef9e32ba91447899bb6`. The HTML echoed the supplied public canary URL as form data and displayed a password field. The response did not demonstrate a server-side fetch.

Offline HTML parsing found a POST form with a `password` input and submit input, and no form action or external script source. This is consistent with a form echo. It does not reveal the server's authentication logic or prove when it might use the submitted URL.

At the 21:22 UTC check, the Site B domain-lure event log contained **zero** entries with this unique `cvh` token. Thus no remote visit to the canary was observed within that checked log window. This is a bounded negative observation, not a prediction about later attacker behavior. No password was supplied and no follow-on endpoint was guessed.

A second fixed-string check at 21:34 UTC also returned zero matching events.
A third check at 21:57 UTC still returned zero matching events.
The final structured check at 21:59 UTC likewise returned zero and is preserved
as `canary-observation.json` and an append-only `CASE-2026-0026` observation.

### Callback interface review — 2026-11-21 UTC

One analyst follow-up **GET** used the exact path previously emitted by the contained PHP member: `hxxps://bdkar[.]top/filee/php/api.php`. The signed gather job used the existing VPN acquisition lane, a 65,536-byte response cap, and zero redirects. This GET was analyst follow-up, not traffic originally sent by the malware. No password was submitted or guessed.

| Evidence | Method | Status | Bytes | SHA-256 |
|---|---|---:|---:|---|
| `registration-response.html` | Malware callback POST, normalized replay | 200 | 1326 | `57e7400adea7c6bb65152ca3996c7580672b94ff99c6622cb77816488d1d4a42` |
| `interface-get.html` | Analyst follow-up GET, exact observed path | 200 | 1529 | `654a0e964c203f5e9b1c9a557b065a25c50214fbecba9670ced9c00ed84b15b7` |

Both responses show a password form. Only the POST response includes the submitted synthetic `url` under “Received Data.” The GET response includes a Cloudflare analytics script; the local screenshot renderer blocked external requests. `*-offline.html` are **derived display copies** with remote script loading and form submission disabled. `offline-transformations.json` records their hashes. The raw HTML files above are byte-identical copies of the authenticated gather artifacts.

`interface-get.png` and `registration-response.png` are 1280 × 900 offline browser screenshots. `interface-get-screenshot.json` records the network block used during rendering. Opening the offline HTML is suitable for local review; inspect the raw HTML as evidence bytes.

## What changed our understanding

The changing ZIP names hid an identical PHP member. Hashing at the request, archive-member and decoded-layer boundaries separated transport changes from payload identity. The server response and bounded canary observations prevented a successful-upload narrative from becoming a successful-execution claim.

## Defensive use

Review uploaded archive structure, handler overrides and unexpected executable members together. Preserve the response body: HTTP 200 alone is a poor outcome classifier. A negative canary result applies to its checked observation window.

## Conclusion and limits

Public upload responses said file import was unavailable. The PHP execution and callback were contained or analyst-stimulated follow-ups. The remote endpoint accepted and echoed a supplied URL; it did not demonstrably fetch it, install a webshell, or execute code on a public target. Bengali interface text does not establish operator location.

The source record is an investigation result, not a claim of current fleet readiness. No malware bytes or working attack chain accompanies this article.

[Source hashes](../evidence/php-archive-portal-sources.json) · [Public investigation](https://research.sechive.ai/hall-of-fame/php-archive-portal/) · [All investigations](README.md)

<!-- repo-nav:start -->
---

[Previous: Different wrappers, convergent cargo](wannacry-cargo.md) · [Next: After the scanner found a local success](ssh-propagation.md)
<!-- repo-nav:end -->
