import json
import shutil
import tempfile
import unittest
from pathlib import Path

from hpc_agent_toolkit.demo import digest, plan, points, read_cache, run, statistics, valid_stats


class DemoTests(unittest.TestCase):
    def test_plan_is_stable_and_complete(self):
        p = plan()
        self.assertEqual(p, plan())
        covered = [x for t in p["tasks"] for x in range(t["start"], t["end"])]
        self.assertEqual(covered, list(range(p["spec"]["rows"])))
        self.assertEqual(len({t["cache_key"] for t in p["tasks"]}), 4)

    def test_recovery_and_serial_validation(self):
        result = run()
        root = Path(result["workspace"])
        try:
            self.assertEqual(len(result["attempts"][0]["computed"]), 2)
            self.assertEqual(result["attempts"][1]["reused"], result["attempts"][0]["computed"])
            self.assertEqual(len(result["attempts"][1]["computed"]), 2)
            self.assertEqual(result["total_rows"], 120)
            self.assertEqual(result["validation"]["serial_reference"], "matched")
            self.assertEqual(json.loads((root/"result.json").read_text()), result)
            self.assertFalse(result["live_hpc"])
        finally:
            shutil.rmtree(root)

    def test_invalid_cache(self):
        t = plan()["tasks"][0]
        stats = statistics(points(t["start"], t["end"]))
        record = {"schema_version": 1, "task_id": t["task_id"], "cache_key": t["cache_key"],
                  "statistics": stats, "output_digest": digest(stats)}
        self.assertTrue(valid_stats(record, t))
        self.assertFalse(valid_stats({**record, "cache_key": "wrong"}, t))
        self.assertFalse(valid_stats({**record, "statistics": {**stats, "x": -1}}, t))
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/"cache.json"
            path.write_text("{bad")
            self.assertIsNone(read_cache(path, t))


if __name__ == "__main__":
    unittest.main()
