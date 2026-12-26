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
# Editorial picks stay in view while new work is added to the archive.
FEATURED = (
    "CherryHQ/cherry-studio#27638",
    "wuisabel-gif/MemWhale#946",
    "Siddhant-K-code/agent-trace#916",
    "mikutyan4/P-Accept#124",
)
SEARCH = "https://github.com/search?q=author%3AWhiteSailLabs+is%3Apr+is%3Amerged+is%3Apublic+-user%3AWhiteSailLabs&type=pullrequests"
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
    english = lang == "en"
    groups = {}
    for key in sorted(pulls, key=lambda k: (pulls[k]["mergedAt"], k), reverse=True):
        name = pulls[key]["repository"]["nameWithOwner"]
        groups.setdefault(name, []).append(key)

    selected = [key for key in FEATURED if key in pulls]
    # Fill gaps if an upstream repository is renamed or withdrawn.
    used = {pulls[key]["repository"]["nameWithOwner"] for key in selected}
    for name, keys in groups.items():
        if len(selected) >= len(FEATURED):
            break
        if name not in used:
            selected.append(keys[0])

    def project(repo):
        name = repo["nameWithOwner"]
        key = next((k for k in groups[name] if notes.get(k, {}).get("project")), None)
        label = notes.get(key, {}).get("project", literal(name.split("/")[1]))
        label = label.replace(' ', '\u00a0')
        return f"[**{label}**](https://github.com/{name})<br>★ {repo['stargazerCount']:,}"

    def row(key, first=True):
        pr = pulls[key]
        repo = pr["repository"]
        summary = notes.get(key, {}).get(lang) or literal(pr["title"])
        url = f"https://github.com/{repo['nameWithOwner']}/pull/{pr['number']}"
        return f"| {project(repo) if first else ''} | {summary} [#{pr['number']}]({url}) |"

    def table(rows):
        header = "| Project | Merged contribution |" if english else "| 项目 | 已合并的贡献 |"
        return "\n".join([header, "| --- | --- |", *rows])

    total = len(pulls)
    if english:
        summary = f"[**{total} merged PRs**]({SEARCH}) across **{len(groups)} external repositories**"
    else:
        summary = f"**{len(groups)} 个外部开源项目** 合并了我的 [**{total} 个 PR**]({SEARCH})"
    # Recurring collaboration, counted from the same verified set as the total.
    name = "wuisabel-gif/MemWhale"
    if len(groups.get(name, [])) > 1:
        count = len(groups[name])
        url = f"https://github.com/{name}/pulls?q=is%3Apr+is%3Amerged+author%3AWhiteSailLabs"
        summary += (f", including [**{count} in MemWhale**]({url})" if english
                    else f"，其中 [**MemWhale 合并了 {count} 个**]({url})")
    summary += "." if english else "。"

    sections = [summary, table([row(k) for k in selected])]
    # Each merge is linked once. Groups with the latest work come first.
    other = []
    for keys in groups.values():
        remaining = [k for k in keys if k not in selected]
        other.extend(row(key, i == 0) for i, key in enumerate(remaining))
    if other:
        title = (f"{len(other)} more merged PRs, grouped by project" if english
                 else f"按项目查看其余 {len(other)} 个已合并 PR")
        sections.extend([f"<details>\n<summary>{title}</summary>", table(other), "</details>"])
    return "\n\n".join(sections)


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
