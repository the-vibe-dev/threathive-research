"""Offline teaching adaptations of ThreatHive evidence/reporting controls.

No execution, network, acquisition, deployment or override interface.
"""

def eligibility(record):
    checks = {
        "hash_unverified": record.get("hash_verified") is True,
        "transfer_incomplete": record.get("capture_state") == "COMPLETE",
        "structure_unverified": record.get("structural_state") == "VALID",
        "architecture_unknown": bool(record.get("architecture")),
        "provenance_missing": bool(record.get("evidence_id")),
    }
    reasons = [reason for reason, passed in checks.items() if not passed]
    return {"eligible_for_further_review": not reasons, "reasons": reasons}


class Finalization:
    stages = ("evidence", "assessment", "review", "publication")

    def __init__(self):
        self.receipts = []

    def complete(self, stage, evidence_id):
        if len(self.receipts) == len(self.stages):
            raise ValueError("already finalized")
        if stage != self.stages[len(self.receipts)] or not evidence_id.strip():
            raise ValueError("ordered stage and evidence receipt required")
        self.receipts.append({"stage": stage, "evidence_id": evidence_id})


def public_projection(record):
    # Field selection is one layer, not a general-purpose free-text sanitizer.
    # Constrain both the allowed keys and their values.
    import re
    result = {}
    digest = record.get("sha256")
    if isinstance(digest, str) and re.fullmatch(r"[a-f0-9]{64}", digest):
        result["sha256"] = digest
    state = record.get("capture_state")
    if state in {"COMPLETE", "PARTIAL", "COMPLETENESS_UNKNOWN"}:
        result["capture_state"] = state
    if type(record.get("execution_observed")) is bool:
        result["execution_observed"] = record["execution_observed"]
    return result
