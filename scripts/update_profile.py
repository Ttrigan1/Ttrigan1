"""Fetch one GitHub snapshot and regenerate all profile visualizations."""
import json
import os
import sys

import city
import fish
import stats


def public_snapshot(data, login):
    days = [
        {
            "date": day["date"],
            "weekday": day["weekday"],
            "contributionCount": day["contributionCount"],
        }
        for week in data["weeks"]
        for day in week["contributionDays"]
    ]
    return {
        "username": login,
        "name": data["name"],
        "period": "last 12 months",
        "totalContributions": data["total"],
        "commits": data["commits"],
        "pullRequests": data["prs"],
        "issues": data["issues"],
        "stars": data["stars"],
        "forks": data["forks"],
        "publicRepositories": data["repos"],
        "followers": data["followers"],
        "following": data["following"],
        "currentStreak": data["current_streak"],
        "longestStreak": data["longest_streak"],
        "activeDays": data["active"],
        "emptyDays": len(days) - data["active"],
        "languages": [
            {"name": name, "bytes": values[0], "color": values[1]}
            for name, values in data["langs"]
        ],
        "contributionDays": days,
    }


def main():
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 scripts/update_profile.py <github-user> <output-dir>")
    login, output_dir = sys.argv[1:]
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise SystemExit("Set GITHUB_TOKEN")

    data = city.fetch(login, token)
    os.makedirs(output_dir, exist_ok=True)
    outputs = {
        "city-3d.svg": city.render(data),
        "fish.svg": fish.render(data["weeks"], data["total"]),
        "stats.svg": stats.render(data),
        "stats.json": json.dumps(public_snapshot(data, login), ensure_ascii=False, separators=(",", ":")) + "\n",
    }
    for name, contents in outputs.items():
        with open(os.path.join(output_dir, name), "w", encoding="utf-8") as file:
            file.write(contents)
    print(f"Updated {len(outputs)} profile assets for {login}")


if __name__ == "__main__":
    main()
