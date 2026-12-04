import unittest

from game_intelligence_sdk import CandidateManifest, validate_candidate


class ContractTests(unittest.TestCase):
    def candidate(self, **changes):
        base = dict(game_id="tichu", game_version="v1", agent_id="my-agent",
                    agent_sha256="a" * 64, policy="declarative", seed=42)
        base.update(changes)
        return CandidateManifest(**base)

    def check(self, candidate):
        return validate_candidate(candidate, allowed_game_id="tichu",
                                  allowed_version="v1", allowed_policies=frozenset({"declarative"}))

    def test_known_manifest_passes_structure(self):
        self.assertTrue(self.check(self.candidate()).accepted)

    def test_rejects_other_game(self):
        self.assertIn("wrong_game", self.check(self.candidate(game_id="secret")).reasons)

    def test_rejects_version_mismatch(self):
        self.assertIn("wrong_version", self.check(self.candidate(game_version="v2")).reasons)

    def test_rejects_invalid_digest(self):
        self.assertIn("invalid_digest", self.check(self.candidate(agent_sha256="bad")).reasons)

    def test_rejects_unapproved_policy(self):
        self.assertIn("unapproved_policy", self.check(self.candidate(policy="exec_python")).reasons)

    def test_rejects_code_in_identifier(self):
        self.assertIn("invalid_agent_id", self.check(self.candidate(agent_id="evil;rm -rf /")).reasons)

    def test_rejects_bad_seed(self):
        self.assertIn("invalid_seed", self.check(self.candidate(seed=-1)).reasons)

    def test_rejects_boolean_seed(self):
        self.assertIn("invalid_seed", self.check(self.candidate(seed=True)).reasons)


if __name__ == "__main__":
    unittest.main()
