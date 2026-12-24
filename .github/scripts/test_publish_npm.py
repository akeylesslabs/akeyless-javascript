import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import publish_npm


class PublishTest(unittest.TestCase):
    def run_main(self, version, ref, published, latest):
        calls = []

        def fake_npm(*args):
            calls.append(args)
            if args[:1] == ("view",):
                return json.dumps(published) if args[2] == "versions" else latest
            return ""

        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, "package.json"), "w") as f:
                json.dump({"name": "akeyless", "version": version}, f)
            env = {"GITHUB_REF_NAME": ref, "GITHUB_REPOSITORY": "o/r"}
            cwd = os.getcwd()
            os.chdir(tmp)
            try:
                with mock.patch.object(publish_npm, "npm", fake_npm), mock.patch.dict(os.environ, env):
                    publish_npm.main()
            finally:
                os.chdir(cwd)
        return calls

    def test_new_version_is_latest(self):
        calls = self.run_main("5.0.100", "v5.0.100", ["5.0.99"], "5.0.99")
        self.assertIn(("pkg", "set", "repository.type=git", "repository.url=git+https://github.com/o/r.git"), calls)
        self.assertEqual(calls[-1], ("publish", "--tag", "latest"))

    def test_old_line_keeps_latest(self):
        calls = self.run_main("4.9.3", "v4.9.3", ["4.9.2", "5.0.0"], "5.0.0")
        self.assertEqual(calls[-1], ("publish", "--tag", "line-4.9"))

    def test_published_version_is_skipped(self):
        calls = self.run_main("5.0.0", "v5.0.0", ["5.0.0"], "5.0.0")
        self.assertEqual([c[0] for c in calls], ["view"])

    def test_tag_mismatch_fails(self):
        with self.assertRaises(SystemExit):
            self.run_main("5.0.1", "v5.0.0", [], "5.0.0")


if __name__ == "__main__":
    unittest.main()
