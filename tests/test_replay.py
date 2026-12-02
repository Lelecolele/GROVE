import sys
import unittest
from unittest.mock import patch
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT))
from replay_results import compute, eligible, index_rows, number, rows
from verify_package import compare_payload


class ReplayTests(unittest.TestCase):
    def test_result_comparison_allows_only_float_roundoff(self):
        compare_payload({"x": 0.13054683595845684}, {"x": 0.1305468359584569})
        with self.assertRaises(ValueError):
            compare_payload({"x": 0.13}, {"x": 0.1300000001})
        with self.assertRaises(ValueError):
            compare_payload({"x": 1.0}, {"x": float("nan")})

    def test_result_comparison_keeps_counts_and_structure_exact(self):
        for actual in ({"n": 211}, {"n": 210.0}, {}, {"n": 210, "extra": 0}):
            with self.assertRaises(ValueError):
                compare_payload({"n": 210}, actual)

    def test_published_keyword_table(self):
        expected = {
            "retrieval": (131, .939, .000, .000, .425),
            "cfpgen": (260, .773, .812, .612, .190),
            "esm3_cond": (210, .724, .876, .633, .152),
            "esm3": (260, .531, .988, .512, .026),
            "progen2": (260, .469, .958, .454, .024),
            "protgpt2": (260, .504, .950, .465, .021),
        }
        results = compute()
        for system, values in expected.items():
            row = results[system]
            for key, value in zip(("n", "margin_positive", "reference_gate", "complete_rc", "mrr"), values):
                self.assertAlmostEqual(row[key], value, delta=.00051, msg=f"{system}/{key}")

    def test_invalid_candidate_cannot_pass_eligibility(self):
        self.assertFalse(eligible("A" * 39))
        self.assertTrue(eligible("A" * 40))
        self.assertTrue(eligible("A" * 400))
        self.assertFalse(eligible("A" * 401))
        self.assertFalse(eligible("A" * 39 + "X"))
        invalid = index_rows(rows("grove_w2_candidates_5sys.csv"))["esm3_255"]
        self.assertFalse(eligible(invalid["seq"]))

    def test_duplicate_ids_and_missing_scores_fail(self):
        with self.assertRaises(ValueError):
            index_rows([{"cand_id": "x"}, {"cand_id": "x"}])
        for value in ("", "nan", "inf", "-inf"):
            with self.assertRaises(ValueError):
                number(value)

    def test_retained_ranks_and_scope(self):
        table = rows("grove_target_specificity_protrek.csv")
        self.assertEqual(len(table), 3061)
        for row in table:
            self.assertFalse(row["err"])
            rank = int(row["rank"])
            self.assertAlmostEqual(float(row["reciprocal_rank"]), 1 / rank, delta=5.1e-7)
        texts = [row for row in rows("grove_target_specificity_texts.csv") if row["task"] == "keyword_w2"]
        self.assertEqual(len(texts), 260)
        self.assertEqual(len({row["function_text"] for row in texts}), 195)

    def test_missing_join_fails(self):
        def missing_scores(name):
            return [] if name == "grove_esm3_cond_protrek.csv" else rows(name)
        with patch("replay_results.rows", side_effect=missing_scores):
            with self.assertRaises(KeyError):
                compute()

    def test_portable_scorer_paths(self):
        sys.path.insert(0, str(ROOT / "scripts" / "h20"))
        from grove_paths import configured_path
        with patch.dict("os.environ", {"GROVE_ASSET_ROOT": "assets", "GROVE_MMSEQS": "test-mmseqs"}):
            self.assertEqual(configured_path("/path/to/grove/ProTrek"), str(Path("assets") / "ProTrek"))
            self.assertEqual(configured_path("/path/to/tools/mmseqs/bin/mmseqs"), "test-mmseqs")


if __name__ == "__main__":
    unittest.main()
