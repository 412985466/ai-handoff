import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import github_read as g


class Tasks(unittest.TestCase):
    def test_allowed(self):
        self.assertTrue(
            g.allowed(dict(owner=g.OWNER, repo=g.REPO, path="orders/GH01.txt"))
        )

    def test_escape(self):
        a = dict(owner=g.OWNER, repo=g.REPO, path="results/R.txt")
        for bad in [
            dict(path="orders/../X.txt"),
            dict(repo="other"),
            dict(owner="other"),
            dict(ref="main"),
            dict(path="orders/%2F.txt"),
        ]:
            with self.assertRaises(ValueError):
                g.read({**a, **bad})

    def test_no_write(self):
        with self.assertRaises(ValueError):
            g.serve("tools/call", {"name": "create_or_update_file"})

    def test_drift(self):
        with patch.object(
            g,
            "read",
            return_value={
                "content": [{"type": "resource", "resource": {"text": "different"}}]
            },
        ):
            with self.assertRaises(ValueError):
                g.verify("R", "expected")


if __name__ == "__main__":
    unittest.main()
