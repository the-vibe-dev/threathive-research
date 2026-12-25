# Offline defensive examples

These small adaptations demonstrate three controls from ThreatHive's evidence gate, report finalization and public-evidence projection code. They use synthetic metadata only and are deliberately independent of production infrastructure.

- `eligibility`: a conservative candidate-for-review decision. It grants no execution permission and implements no manual override. Unlike the operational gate, this teaching version requires explicitly VALID structure.
- `Finalization`: stages must be completed in order with evidence receipts.
- `public_projection`: bounded fields and constrained values; credentials and arbitrary text cannot pass through.

Run the tests from the repository root with `python3 -m unittest discover -s tests -v`. The production system has additional preflight, containment, recovery, attribution and review requirements. These examples are not substitutes for those controls.
