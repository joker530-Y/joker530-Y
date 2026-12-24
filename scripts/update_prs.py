"""Sync public open-source PRs into README.md, grouped by Merged and In Review."""

from __future__ import annotations

import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

START_MARKER = "<!-- PR_LIST:START -->"
END_MARKER = "<!-- PR_LIST:END -->"
API_BASE = "https://api.github.com/search/issues"


def parse_iso_timestamp(value: str | None) -> float:
    if not value:
        return 0.0
    normalized = value[:-1] + "+00:00" if value.endswith("Z") else value
    return datetime.fromisoformat(normalized).timestamp()


def fetch_prs(query: str, token: str | None) -> list[dict]:
    params = urllib.parse.urlencode(
        {
            "q": query,
            "sort": "updated",
            "order": "desc",
            "per_page": 100,
        }
    )
    url = f"{API_BASE}?{params}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "joker530-Y-readme-sync",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    return payload.get("items", [])


def extract_repo(item: dict) -> str:
    repo_url = item.get("repository_url", "")
    marker = "/repos/"
    idx = repo_url.find(marker)
    return repo_url[idx + len(marker) :] if idx != -1 else repo_url


def filter_prs(items: list[dict], username: str, exclude: set[str]) -> list[dict]:
    owner_prefix = f"{username.lower()}/"
    result: list[dict] = []
    for item in items:
        repo = extract_repo(item)
        if repo.lower().startswith(owner_prefix):
            continue
        key = f"{repo}#{item['number']}"
        if key in exclude:
            continue
        result.append(item)
    return result


def format_item(item: dict, config: dict, *, is_merged: bool) -> str:
    repo = extract_repo(item)
    number = item["number"]
    key = f"{repo}#{number}"
    display_names = config.get("repo_display_names", {})
    notes = config.get("notes", {})
    note = notes.get(key, {})

    display_repo = display_names.get(repo, repo)
    html_url = item["html_url"]
    extra_link = note.get("extra_link", "")
    tag = note.get("tag", "")
    tag_part = f" · `{tag}`" if tag else ""
    summary = note.get("summary") or item.get("title", "").strip()

    if is_merged:
        merged_at = (item.get("pull_request") or {}).get("merged_at") or item.get("updated_at", "")
        meta = merged_at[:10] if merged_at else "Merged"
    else:
        meta = "Draft" if item.get("draft") else "Open"

    return f"- **[{display_repo} #{number}]({html_url})**{extra_link} · `{meta}`{tag_part}<br>\n  {summary}"


def render_section(merged: list[dict], open_prs: list[dict], config: dict) -> str:
    lines: list[str] = [f"### 已合并（Merged · {len(merged)}）", ""]
    if merged:
        lines.extend(format_item(item, config, is_merged=True) for item in merged)
    else:
        lines.append("- 暂无。")

    lines.extend(["", f"### 审核中（In Review · {len(open_prs)}）", ""])
    if open_prs:
        lines.extend(format_item(item, config, is_merged=False) for item in open_prs)
    else:
        lines.append("- 暂无。")

    return "\n".join(lines)


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    config_path = root / "scripts" / "pr-notes.json"
    readme_path = root / "README.md"

    config = json.loads(config_path.read_text(encoding="utf-8"))
    username = config["username"]
    exclude = set(config.get("exclude", []))
    priority_map = config.get("repo_priority", {})
    token = os.environ.get("GITHUB_TOKEN") or None

    raw_merged = fetch_prs(f"author:{username} is:pr is:public is:merged", token)
    raw_open = fetch_prs(f"author:{username} is:pr is:public is:open", token)

    merged = filter_prs(raw_merged, username, exclude)
    open_prs = filter_prs(raw_open, username, exclude)

    merged.sort(
        key=lambda item: (
            priority_map.get(extract_repo(item), 50),
            -parse_iso_timestamp(
                (item.get("pull_request") or {}).get("merged_at") or item.get("updated_at")
            ),
        )
    )
    open_prs.sort(
        key=lambda item: (
            1 if item.get("draft") else 0,
            priority_map.get(extract_repo(item), 50),
            -parse_iso_timestamp(item.get("updated_at")),
        )
    )

    readme_text = readme_path.read_text(encoding="utf-8").replace("\r\n", "\n")
    start_idx = readme_text.find(START_MARKER)
    end_idx = readme_text.find(END_MARKER)
    if start_idx == -1 or end_idx == -1 or end_idx < start_idx:
        print(f"Error: markers {START_MARKER} / {END_MARKER} not found in README.md", file=sys.stderr)
        return 1

    rendered = render_section(merged, open_prs, config)
    new_readme = (
        readme_text[: start_idx + len(START_MARKER)]
        + "\n"
        + rendered
        + "\n"
        + readme_text[end_idx:]
    )

    if new_readme == readme_text:
        print(f"No changes: {len(merged)} merged, {len(open_prs)} open")
        return 0

    with readme_path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(new_readme)
    print(f"Updated README.md: {len(merged)} merged, {len(open_prs)} open")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
