"""Refresh only the marked sections of the two WhiteSailLabs profile pages."""

import json
import os
from pathlib import Path
import re
import subprocess
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- contributions:start -->", "<!-- contributions:end -->"
PAGES = {"en": "README.md", "zh": "README.zh-CN.md"}
# Keep the featured projects independent of individual pull requests.
FEATURED = (
    "CherryHQ/cherry-studio",
    "wuisabel-gif/MemWhale",
    "Siddhant-K-code/agent-trace",
    "mikutyan4/P-Accept",
)
QUERY = """
query($endCursor: String) {
  search(type: ISSUE, first: 100, after: $endCursor,
         query: "author:WhiteSailLabs is:pr is:merged is:public -user:WhiteSailLabs") {
    issueCount
    pageInfo { hasNextPage endCursor }
    nodes {
      ... on PullRequest {
        number mergedAt author { login }
        repository { nameWithOwner visibility stargazerCount }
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
    """Escape Markdown in a project name."""
    return re.sub(r"([\\`*_{}\[\]()<>!|&~@])", r"\\\1", " ".join(text.split()))


def render(pulls, notes, lang):
    english = lang == "en"
    groups = {}
    for key in sorted(pulls, key=lambda k: (pulls[k]["mergedAt"], k), reverse=True):
        name = pulls[key]["repository"]["nameWithOwner"]
        groups.setdefault(name, []).append(key)

    # Only project names appear on the profile. The directory links to GitHub
    # for the author's full activity, without republishing individual changes.
    order = [name for name in FEATURED if name in groups]

    def project(name, *, compact=False):
        label = next((notes[k]["project"] for k in groups[name]
                      if notes.get(k, {}).get("project")), name.split("/")[1])
        label = literal(label).replace(" ", "\u00a0")
        if compact:
            label = label.replace("-", "\u2011")
        return f"[**{label}**](https://github.com/{name})"

    order.extend(sorted(set(groups).difference(order),
                        key=lambda name: (name.split("/")[1].casefold(), name.casefold())))
    # Let narrow screens wrap between pairs, not within a project name.
    featured = [project(name, compact=True) for name in order[:len(FEATURED)]]
    highlights = " \u2002".join("\u00a0·\u00a0".join(featured[i:i+2])
                               for i in range(0, len(featured), 2))
    if english:
        title = f"Contributions across {len(order)} projects"
        header = "| Project | Stars | Activity |"
        link = "View ↗"
    else:
        title = f"全部 {len(order)} 个项目"
        header = "| 项目 | Stars | 贡献记录 |"
        link = "查看 ↗"

    rows = [header, "| --- | ---: | --- |"]
    for name in order:
        stars = pulls[groups[name][0]]["repository"]["stargazerCount"]
        url = f"https://github.com/{name}/pulls?q=is%3Apr+author%3AWhiteSailLabs"
        rows.append(f"| {project(name)} | ★ {stars:,} | [{link}]({url}) |")
    return "\n\n".join([highlights, f"<details>\n<summary>{title}</summary>",
                        "\n".join(rows), "</details>"])


def update(pulls, refresh_stars):
    notes = json.loads((ROOT / ".github/contributions.json").read_text(encoding="utf-8"))
    edits = {}
    for lang, filename in PAGES.items():
        path = ROOT / filename
        text = path.read_text(encoding="utf-8")
        if text.count(START) != 1 or text.count(END) != 1 or text.index(START) > text.index(END):
            raise ValueError(f"Check contribution markers in {filename}")
        before, rest = text.split(START)
        current, after = rest.split(END)
        new = "\n\n" + render(pulls, notes, lang) + "\n\n"
        edits[path] = (before + START, current, new, END + after)

    # Batch star-only changes weekly. A new project refreshes both pages immediately.
    def without_stars(block):
        return re.sub(r"★ [0-9,]+", "", block)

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
