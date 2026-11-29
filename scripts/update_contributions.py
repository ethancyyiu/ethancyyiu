"""Refresh the README with recent public, merged pull requests to external repos."""
import argparse
from datetime import datetime
import html
import json
import os
from pathlib import Path
import re
from urllib.parse import urlencode
from urllib.request import Request, urlopen

README = Path(__file__).resolve().parents[1] / "README.md"
START = "<!-- OPEN_SOURCE:START -->"
END = "<!-- OPEN_SOURCE:END -->"
PR_URL = re.compile(r"https://github\.com/([\w.-]+)/([\w.-]+)/pull/([1-9]\d*)")
LIMIT = 6


def query_github(owner):
    token = os.getenv("GH_TOKEN")
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "profile-contribution-feed",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    params = urlencode({
        "q": f"is:pr is:merged is:public author:{owner} -user:{owner}",
        "sort": "merged",
        "order": "desc",
        "per_page": LIMIT,
    })
    with urlopen(Request(f"https://api.github.com/search/issues?{params}", headers=headers),
                 timeout=25) as response:
        return json.load(response)


def markdown_text(value):
    value = html.escape(" ".join(value.split()), quote=False)
    return re.sub(r'([\\`*_{}\[\]()!|~])', r'\\\1', value).replace("@", "&#64;")


def format_feed(payload, owner):
    if payload["incomplete_results"]:
        raise ValueError("GitHub returned incomplete results. The README was preserved.")
    pulls = {}
    for item in payload["items"]:
        url = item["html_url"]
        match = PR_URL.fullmatch(url)
        merged_at = item["pull_request"]["merged_at"]
        if not match or not merged_at:
            raise ValueError("Expected a merged GitHub pull request")
        org, repo, number = match.groups()
        if item["user"]["login"].casefold() != owner.casefold():
            raise ValueError("Unexpected pull request author")
        if org.casefold() == owner.casefold():
            continue
        merged = datetime.fromisoformat(merged_at)
        label = markdown_text(f"{org}/{repo}#{number}")
        title = markdown_text(item["title"])
        pulls[url] = (merged, f"- {merged:%Y-%m-%d} · [{label}]({url}) · {title}")
    if not pulls:
        return "_No public merged pull requests to external repositories yet._"
    return "\n".join(line for _, line in sorted(pulls.values(), reverse=True)[:LIMIT])


def replace_feed(readme, feed):
    if readme.count(START) != 1 or readme.count(END) != 1:
        raise ValueError("README must have exactly one pair of contribution markers")
    before, remainder = readme.split(START)
    if END not in remainder:
        raise ValueError("Contribution markers are out of order")
    _, after = remainder.split(END)
    return f"{before}{START}\n\n{feed}\n\n{END}{after}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--owner", default="ethancyyiu")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})", args.owner):
        parser.error("invalid GitHub owner")
    readme = README.read_text(encoding="utf-8")
    updated = replace_feed(readme, format_feed(query_github(args.owner), args.owner))
    if updated != readme:
        if args.check:
            raise SystemExit("Contribution feed needs refreshing")
        README.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
