"""Refresh only the marked sections of the two WhiteSailLabs profile pages."""

import json
import os
from pathlib import Path
import re
import subprocess
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- contributions:start -->", "<!-- contributions:end -->"
PAGES = {
    "en": ("README.md", "Project | Stack | What changed | Merged PR"),
    "zh": ("README.zh-CN.md", "项目 | 技术栈 | 解决的问题 | 已合并 PR"),
}
QUERY = """
query($endCursor: String) {
  search(type: ISSUE, first: 100, after: $endCursor,
         query: "author:WhiteSailLabs is:pr is:merged is:public -user:WhiteSailLabs") {
    issueCount
    pageInfo { hasNextPage endCursor }
    nodes {
      ... on PullRequest {
        number title mergedAt author { login }
        repository { nameWithOwner visibility stargazerCount primaryLanguage { name } }
      }
    }
  }
}
"""


def fetch():
    raw = subprocess.check_output([
        "gh", "api", "graphql", "--paginate", "--slurp", "-f", "query=" + QUERY,
    ])
    pages = [p["data"]["search"] for p in json.loads(raw)]
    pulls = {}
    for page in pages:
        for pr in page["nodes"]:
            repo = pr["repository"]
            name = repo["nameWithOwner"]
            if (not pr["mergedAt"] or repo["visibility"] != "PUBLIC"
                    or pr["author"]["login"].lower() != "whitesaillabs"
                    or name.lower().startswith("whitesaillabs/")
                    or not re.fullmatch(r"[\w.-]+/[\w.-]+", name)):
                raise ValueError("Unexpected PR in public contribution search")
            pulls[f"{name}#{pr['number']}"] = pr
    if not pulls or any(len(pulls) != p["issueCount"] for p in pages):
        raise ValueError("Incomplete search results, keeping existing profiles")
    return pulls


def literal(text):
    """Keep an upstream PR title from adding links, images or table cells."""
    return re.sub(r"([\\`*_{}\[\]()<>!|&~@])", r"\\\1", " ".join(text.split()))


def render(pulls, notes, lang):
    rows = []
    for key in sorted(pulls, key=lambda k: (pulls[k]["mergedAt"], k), reverse=True):
        pr = pulls[key]
        repo = pr["repository"]
        name = repo["nameWithOwner"]
        url = "https://github.com/" + name
        number = pr["number"]
        note = notes.get(key, {})
        project = note.get("project", literal(name.split("/")[1]))
        stack = note.get("stack", (repo["primaryLanguage"] or {}).get("name", "—"))
        summary = note.get(lang, literal(pr["title"]))
        label = f"[**{project}**]({url})<br>★ {repo['stargazerCount']:,}"
        row = f"| {label} | {stack} | {summary} | [#{number}]({url}/pull/{number}) |"
        rows.append(row)

    def table(data):
        return "\n".join([f"| {PAGES[lang][1]} |", "| --- | --- | --- | --- |", *data])

    # Keep recent work visible as the list grows.
    result = table(rows[:6])
    if len(rows) > 6:
        more = "Earlier contributions" if lang == "en" else "更早的贡献"
        result += f"\n\n<details>\n<summary>{more} ({len(rows) - 6})</summary>\n\n"
        result += table(rows[6:]) + "\n\n</details>"
    return result


def update(pulls, refresh_stars):
    notes = json.loads((ROOT / ".github/contributions.json").read_text(encoding="utf-8"))
    edits = {}
    for lang, (filename, _) in PAGES.items():
        path = ROOT / filename
        text = path.read_text(encoding="utf-8")
        if text.count(START) != 1 or text.count(END) != 1 or text.index(START) > text.index(END):
            raise ValueError(f"Check contribution markers in {filename}")
        before, rest = text.split(START)
        current, after = rest.split(END)
        new = "\n\n" + render(pulls, notes, lang) + "\n\n"
        edits[path] = (before + START, current, new, END + after)

    # Batch star-only changes weekly. A new merge refreshes both pages immediately.
    def without_stars(block):
        return re.sub(r"<br>★ [0-9,]+", "", block)

    if refresh_stars or any(without_stars(old) != without_stars(new)
                            for _, old, new, _ in edits.values()):
        for path, (prefix, old, new, suffix) in edits.items():
            if old != new:
                path.write_text(prefix + new + suffix, encoding="utf-8")


if __name__ == "__main__":
    now = datetime.now(timezone.utc)
    weekly = now.weekday() == 0 and now.hour < 7
    merged = fetch()
    print(f"Verified {len(merged)} public, merged external PRs.")
    update(merged, weekly or os.getenv("GITHUB_EVENT_NAME") != "schedule")
