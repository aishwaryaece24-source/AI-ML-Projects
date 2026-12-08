import unittest

from backend.fusion import fuse_results


class FusionTests(unittest.TestCase):
    def test_no_audio_uses_visual_score_only(self):
        result = fuse_results(
            {"verdict": "FAKE", "fake_score": 80},
            {"verdict": "NO_AUDIO", "fake_score": 0},
        )
        self.assertEqual(result["final_verdict"], "FAKE")
        self.assertEqual(result["fake_score"], 80.0)
        self.assertIn("visual_only", result["fusion_weights"])

    def test_audio_and_visual_scores_are_weighted(self):
        result = fuse_results(
            {"verdict": "FAKE", "fake_score": 80},
            {"verdict": "REAL", "fake_score": 20},
        )
        self.assertEqual(result["fake_score"], 56.0)
        self.assertEqual(result["final_verdict"], "FAKE")

    def test_low_combined_score_is_real(self):
        result = fuse_results(
            {"verdict": "REAL", "fake_score": 10},
            {"verdict": "REAL", "fake_score": 20},
        )
        self.assertEqual(result["final_verdict"], "REAL")
        self.assertEqual(result["fake_score"], 14.0)


if __name__ == "__main__":
    unittest.main()
