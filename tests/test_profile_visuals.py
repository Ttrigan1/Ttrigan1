import datetime as dt
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import city
import fish
import stats


SVG = "{http://www.w3.org/2000/svg}"


def sample_week():
    today = dt.date(2026, 12, 22)
    counts = [0, 2, 0, 1, 0, 0, 3]
    days = [
        {
            "date": (today - dt.timedelta(days=6 - weekday)).isoformat(),
            "weekday": weekday,
            "contributionCount": count,
        }
        for weekday, count in enumerate(counts)
    ]
    return [{"contributionDays": days}]


class ProfileVisualTests(unittest.TestCase):
    def test_current_and_longest_streaks_use_different_ranges(self):
        today = dt.date(2026, 12, 22)
        counts = [1, 1, 1, 0, 1, 1, 0]
        days = [
            {"date": (today - dt.timedelta(days=6 - index)).isoformat(), "contributionCount": count}
            for index, count in enumerate(counts)
        ]
        self.assertEqual(city.contribution_streaks(days, today), (2, 3))

    def test_fish_food_is_created_only_for_empty_contribution_days(self):
        weeks = sample_week()
        empty_dates = {
            day["date"] for day in weeks[0]["contributionDays"] if day["contributionCount"] == 0
        }
        svg = ET.fromstring(fish.render(weeks, total=6))
        food_dates = {
            circle.find(f"{SVG}title").text.split(":", 1)[0]
            for circle in svg.findall(f".//{SVG}circle")
            if circle.get("fill") == fish.FOOD
        }
        self.assertEqual(food_dates, empty_dates)

    def test_city_and_stats_svg_are_well_formed_and_data_labeled(self):
        weeks = sample_week()
        days = weeks[0]["contributionDays"]
        data = {
            "weeks": weeks,
            "peak": max(days, key=lambda day: day["contributionCount"]),
            "total": 6,
            "active": 3,
            "commits": 4,
            "prs": 1,
            "issues": 1,
            "stars": 2,
            "forks": 1,
            "repos": 12,
            "followers": 1,
            "following": 0,
            "current_streak": 2,
            "longest_streak": 3,
            "langs": [("Python", (1000, "#3572A5")), ("JavaScript", (1, "#f1e05a"))],
        }
        city_svg = ET.fromstring(city.render(data))
        city_titles = [node.text for node in city_svg.findall(f".//{SVG}polygon/{SVG}title")]
        self.assertEqual(len(city_titles), len(days) * 3)
        self.assertTrue(any("3 contributions" in title for title in city_titles))
        self.assertIn("<0.1%", [node.text for node in city_svg.findall(f".//{SVG}text")])

        stats_svg = ET.fromstring(stats.render(data))
        self.assertIn("Tanim’s live GitHub statistics", stats_svg.find(f"{SVG}title").text)
        self.assertEqual(len(stats_svg.findall(f".//{SVG}rect[@rx='14']")), 6)


if __name__ == "__main__":
    unittest.main()
