import json
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

import activity
from style import OUT, ROOT


class ProfileTests(unittest.TestCase):
    def test_local_assets(self):
        md = (ROOT / "README.md").read_text(encoding="utf-8")
        paths = re.findall(r'(?:src|href)="([^"]+)"', md)
        for path in paths:
            if not path.startswith("https://"):
                self.assertTrue((ROOT / path).is_file(), path)
        svgs = [p for p in paths if p.endswith(".svg")]
        self.assertEqual(set(svgs), {f"profile/{p.name}" for p in OUT.glob("*.svg")})
        for path in svgs:
            root = ElementTree.parse(ROOT / path).getroot()
            self.assertTrue(root.find("{*}title").text)
            self.assertIsNone(root.find(".//{*}script"))

    def test_calendars(self):
        flat = ElementTree.parse(OUT / "heatmap.svg")
        iso = ElementTree.parse(OUT / "heatmap-3d.svg")
        self.assertEqual(len(flat.findall('.//{*}rect[@width="12"]')), 365 + 5)
        self.assertEqual(len(iso.findall(".//{*}g")), 365)

    def test_public_calendar_order(self):
        source = """<td data-date="2026-02-02" id="b"></td><td data-date="2026-02-01" id="a"></td>
        <tool-tip for="a">No contributions on February 1st.</tool-tip>
        <tool-tip for="b">1 contribution on February 2nd.</tool-tip>"""
        self.assertEqual(activity.public_days(source), {"2026-02-01": 0, "2026-02-02": 1})

    @patch("activity.fetch")
    def test_private_pagination(self, fetch):
        def page(more):
            return json.dumps({"data": {"viewer": {"login": activity.USER}, "user": {
                "contributionsCollection": {"contributionCalendar": {"weeks": [
                    {"contributionDays": [{"date": "2026-01-02", "contributionCount": 3}]}]}},
                "repositories": {"pageInfo": {"hasNextPage": more, "endCursor": "cursor"},
                                 "nodes": [{"isPrivate": more, "isFork": not more, "stargazerCount": 2,
                                            "languages": {"edges": [{"size": 200, "node": {"name": "Java"}}]}}]}}}})
        fetch.side_effect = [page(True), page(False)]
        self.assertEqual(activity.graphql_snapshot("test", True), (2, 4, {"Java": 200}, {"2026-01-02": 3}, True))
        self.assertEqual(fetch.call_args.args[1]["variables"]["after"], "cursor")

    @patch("activity.fetch", return_value='{"data":{"viewer":{"login":"another-user"}}}')
    def test_wrong_account(self, fetch):
        with self.assertRaises(ValueError):
            activity.graphql_snapshot("test", True)

    @patch("activity.public_snapshot", return_value=(1, 0, {"Java": 10}, {}, False))
    @patch.dict("os.environ", {}, clear=True)
    def test_incomplete_data(self, fetch):
        with self.assertRaises(ValueError):
            activity.snapshot()
