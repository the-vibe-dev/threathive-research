import unittest
from examples.controls import eligibility, Finalization, public_projection

class Controls(unittest.TestCase):
    def setUp(self):
        self.good = dict(hash_verified=True, capture_state="COMPLETE", structural_state="VALID", architecture="x86_64", evidence_id="synthetic-1")

    def test_complete_candidate_still_only_review(self):
        self.assertEqual(eligibility(self.good), {"eligible_for_further_review": True, "reasons": []})

    def test_partial_hash_match_is_held(self):
        self.assertIn("transfer_incomplete", eligibility({**self.good, "capture_state":"PARTIAL"})["reasons"])

    def test_missing_metadata_fails_closed(self):
        self.assertEqual(len(eligibility({})["reasons"]), 5)

    def test_each_gate_independent(self):
        for key in self.good:
            item = self.good.copy(); del item[key]
            self.assertFalse(eligibility(item)["eligible_for_further_review"])

    def test_finalization_requires_order(self):
        gate = Finalization()
        with self.assertRaises(ValueError): gate.complete("publication", "synthetic-1")
        self.assertEqual(gate.receipts, [])
        for stage in gate.stages: gate.complete(stage, "synthetic-1")
        with self.assertRaises(ValueError): gate.complete("publication", "synthetic-1")

    def test_empty_receipt_rejected(self):
        with self.assertRaises(ValueError): Finalization().complete("evidence", " ")

    def test_projection_excludes_sensitive_fields(self):
        result = public_projection(dict(sha256="a"*64, capture_state="PARTIAL", execution_observed=False, password="synthetic-only", raw_request="omitted"))
        self.assertEqual(set(result), {"sha256", "capture_state", "execution_observed"})

    def test_projection_rejects_unbounded_values(self):
        self.assertEqual(public_projection(dict(sha256="not-a-digest", capture_state="arbitrary text", execution_observed="true")), {})

if __name__ == "__main__": unittest.main()
