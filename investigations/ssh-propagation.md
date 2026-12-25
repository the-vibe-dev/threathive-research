# An SSH scanner reached a contained self-transfer

<!-- repo-nav:start -->
[Research home](../README.md) · [Investigations index](README.md) · [Artifact catalog](../samples/README.md)
<!-- repo-nav:end -->

> Natural contained behavior made high-volume TCP/22 attempts. A local fixture accepted one login; the sample then used SFTP to copy 30,304,472 exact bytes and sent an execution request.

**Research question.** What happens after a scanner is given a controlled authentication success?

**Evidence scope.** Historical capture and follow-up dates are retained below. Portfolio review: December 25, 2026. This article does not assert a new capture or a new execution.

## Method and retained findings

### Historical SSH propagation closure

Historical x86-64 artifact `94f2e4...` looked like a high-fanout scanner until contained follow-up completed its causal chain. In about 120 seconds it made roughly 66,000 TCP/22 attempts. Static and dynamic analysis recovered a pseudo-random IPv4 generator with explicit CIDR exclusions and worker concurrency. Runtime evidence recorded 112 password-authentication attempts covering fourteen credential-pair hashes.

A local fixture accepted one stimulated authentication. The sample opened SFTP, created a directory, issued 925 contiguous writes, and uploaded 30,304,472 bytes. The uploaded SHA-256 equaled the parent artifact SHA-256. It then sent an SSH exec request containing chmod and background-execution intent. The fake server logged the request and did not execute malware.

The distinction is essential: fanout and failed authentication were naturally observed in the contained run; success, SFTP and the exec request were reached through an explicitly stimulated local fixture.

## What changed our understanding

The successful branch was deliberately stimulated. That intervention let the experiment observe transfer and execution intent, but it cannot be described as an independently observed compromise. The receiving service recorded the request without executing the transferred artifact.

## Defensive use

Correlate scan fanout, authentication, file transfer and subsequent execution requests. A high connection count alone does not prove propagation. Record the source of every success condition in a test fixture.

## Natural behavior versus a stimulated branch

| Observation | Experimental condition | Supported statement |
|---|---|---|
| TCP/22 fanout | Ordinary contained observation | The process attempted broad connections |
| Password-auth attempts | Recorded local service interaction | Authentication attempts occurred |
| Accepted login | Explicitly stimulated local fixture | The experiment exposed a success-dependent branch |
| SFTP writes | After that local acceptance | Exact self-transfer reached the recording service |
| SSH execution request | Recorded, not executed by the receiver | Execution intent followed transfer |

This table is the central attribution safeguard. Without it, a reader could mistake a deliberately reachable branch for naturally successful propagation on the internet. Conversely, dismissing every stimulated result would lose useful knowledge of the sample's conditional behavior.

The exact parent-to-upload hash match is stronger than a matching filename. The receiver's decision not to execute the request is equally important: it preserves a safe observation boundary and prevents the test from becoming a second uncontrolled execution lane. The report therefore stops at transfer plus execution intent on the receiver.

## Conclusion and limits

The successful login was locally stimulated; the fake server recorded but did not execute the request.

The source record is an investigation result, not a claim of current fleet readiness. No malware bytes or working attack chain accompanies this article.

[Source hashes](../evidence/ssh-propagation-sources.json) · [Public investigation](https://research.sechive.ai/hall-of-fame/ssh-propagation/) · [All investigations](README.md)

<!-- repo-nav:start -->
---

[Previous: Three archives. One PHP payload.](php-archive-portal.md) · [Next: A downloader hidden in a Wi-Fi setting](wifi-loader.md)
<!-- repo-nav:end -->
