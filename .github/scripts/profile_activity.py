"""Render the account's GitHub activity as theme-aware profile images."""

from collections import Counter
from datetime import date
from html import escape
import json
from pathlib import Path
import subprocess
import sys


QUERY = """
query($login: String!, $endCursor: String) {
  user(login: $login) {
    repositories(first: 100, after: $endCursor, ownerAffiliations: OWNER,
                 privacy: PUBLIC, isFork: false) {
      pageInfo { hasNextPage endCursor }
      nodes { stargazerCount primaryLanguage { name } }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar {
        weeks { contributionDays { date contributionCount contributionLevel } }
      }
    }
  }
}
"""

STYLE = """
.card { fill: #fbfdff; stroke: #d8e2eb; }
text { font-family: system-ui, sans-serif; fill: #1e293b; }
.muted { fill: #526177; }
.rule { stroke: #d8e2eb; }
.track { fill: none; stroke: #e7edf4; }
.teal { --accent: #09796e; }
.series { fill: none; stroke: #09796e; }
.area { fill: #79cec2; opacity: 0.23; }
.series-dot { fill: #09796e; }
.purple { --accent: #7148ae; }
.blue { --accent: #346ec5; }
.orange { --accent: #bd591d; }
.pink { --accent: #b34f83; }
.gray { --accent: #697b91; }
.teal, .purple, .blue, .orange, .pink, .gray { fill: var(--accent); }
.ring { fill: none; stroke: var(--accent); }
.level-0 { fill: #e9eff4; }
.level-1 { fill: #c0e9e3; }
.level-2 { fill: #7fcdc3; }
.level-3 { fill: #399c92; }
.level-4 { fill: #09796e; }
@media (prefers-color-scheme: dark) {
  .card { fill: #131b27; stroke: #354152; }
  text { fill: #e7edf5; }
  .muted { fill: #aab8cc; }
  .rule { stroke: #354152; }
  .track { stroke: #29364a; }
  .teal { --accent: #7bdfd4; }
  .series { stroke: #7bdfd4; }
  .area { fill: #39a7a0; }
  .series-dot { fill: #7bdfd4; }
  .purple { --accent: #c6a5f5; }
  .blue { --accent: #90b9ff; }
  .orange { --accent: #ffb783; }
  .pink { --accent: #f4a9cc; }
  .gray { --accent: #aab8cc; }
  .level-0 { fill: #263243; }
  .level-1 { fill: #1e4c4e; }
  .level-2 { fill: #267072; }
  .level-3 { fill: #39a7a0; }
  .level-4 { fill: #7bdfd4; }
}
"""

PALETTE = ("teal", "purple", "blue", "orange", "pink", "gray")
LEVELS = ("NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE")


def label(x, y, text, size=14, css="", anchor="start", weight=400):
    return (f'<text x="{x}" y="{y}" font-size="{size}" class="{css}" '
            f'text-anchor="{anchor}" font-weight="{weight}">{escape(str(text))}</text>')


def svg(width, height, title, description, contents):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" aria-labelledby="title desc">\n'
        f'<title id="title">{escape(title)}</title>\n'
        f'<desc id="desc">{escape(description)}</desc>\n<style>{STYLE}</style>\n'
        f'<rect class="card" x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="13"/>\n'
        f'{contents}\n</svg>\n'
    )


def overview(repos, contributions):
    metrics = [
        ("Stars earned", sum(repo["stargazerCount"] for repo in repos)),
        ("Public repositories", len(repos)),
        ("Commit contributions", contributions["totalCommitContributions"]),
        ("Pull requests opened", contributions["totalPullRequestContributions"]),
        ("Issues opened", contributions["totalIssueContributions"]),
    ]
    heading = label(24, 36, "Account overview", 21, "teal", weight=650)
    subheading = label(24, 58, "Public projects · Last year of activity", 13, "muted")
    rows = []
    for index, (name, value) in enumerate(metrics):
        y = 91 + index * 26
        rows.extend((label(24, y, name), label(356, y, f"{value:,}", anchor="end", weight=650)))
    return svg(380, 218, "Account overview", "; ".join(f"{name}: {value}" for name, value in metrics),
               "\n".join([heading, subheading, *rows]))


def languages(repos):
    counts = Counter(repo["primaryLanguage"]["name"] for repo in repos if repo["primaryLanguage"])
    total = sum(counts.values())
    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0].casefold()))
    if len(ranked) > len(PALETTE):
        ranked = ranked[:5] + [("Other", sum(count for _, count in ranked[5:]))]
    contents = [
        label(24, 36, "Languages by repository", 21, "purple", weight=650),
        label(24, 58, "Primary language of each public repository", 13, "muted"),
        '<circle class="track" cx="87" cy="140" r="44" stroke-width="14"/>',
        label(87, 146, total, 22, anchor="middle", weight=650),
    ]
    offset = 0
    for index, (name, count) in enumerate(ranked):
        color = PALETTE[index]
        percent = 100 * count / total
        y = 89 + 20 * index
        contents.extend((
            f'<circle class="{color} ring" cx="87" cy="140" r="44" pathLength="100" '
            f'transform="rotate(-90 87 140)" stroke-width="14" '
            f'stroke-dasharray="{percent:.5f} {100 - percent:.5f}" stroke-dashoffset="{-offset:.5f}"/>',
            f'<rect class="{color}" x="160" y="{y - 9}" width="9" height="9" rx="2"/>',
            label(177, y, name, 13),
            label(356, y, count, 13, "muted", "end"),
        ))
        offset += percent
    if not ranked:
        contents.append(label(160, 145, "No language data", 13, "muted"))
    description = ", ".join(f"{name}: {count}" for name, count in ranked) or "No language data"
    return svg(380, 218, "Languages by repository", description, "\n".join(contents))


def trend(weeks):
    counts = [sum(day["contributionCount"] for day in week) for week in weeks]
    total = sum(counts)
    peak = max(counts)
    step = max(1, (peak + 3) // 4)
    left, right, top, bottom = 60, 748, 76, 196
    points = [
        (left + (right - left) * index / max(1, len(weeks) - 1),
         bottom - (bottom - top) * count / (4 * step))
        for index, count in enumerate(counts)
    ]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    contents = [
        label(24, 35, "Weekly contributions", 21, "teal", weight=650),
        label(24, 57, f"{total:,} contributions over the past year", 13, "muted"),
    ]
    for index in range(5):
        y = bottom - index * (bottom - top) / 4
        contents.extend((
            f'<path class="rule" d="M{left} {y}H{right}"/>',
            label(left - 10, y + 4, index * step, 12, "muted", "end"),
        ))
    contents.extend((
        f'<polygon class="area" points="{left},{bottom} {line} {right},{bottom}"/>',
        f'<polyline class="series" points="{line}" stroke-width="2.4" stroke-linejoin="round"/>',
        f'<circle class="series-dot" cx="{points[-1][0]:.1f}" cy="{points[-1][1]:.1f}" r="3"/>',
    ))
    for index in sorted({round((len(weeks) - 1) * tick / 4) for tick in range(5)}):
        day = date.fromisoformat(weeks[index][0]["date"])
        anchor = "start" if index == 0 else "end" if index == len(weeks) - 1 else "middle"
        contents.append(label(points[index][0], 222, day.strftime("%b '%y"), 12, "muted", anchor))
    return svg(780, 241, "Weekly GitHub contributions", f"{total} contributions. Peak week: {peak}.",
               "\n".join(contents))


def calendar(weeks):
    step = 14
    contents = []
    for index, week in enumerate(weeks):
        for day in week:
            row = (date.fromisoformat(day["date"]).weekday() + 1) % 7
            level = LEVELS.index(day["contributionLevel"])
            contents.append(f'<rect x="{12 + index * step}" y="{12 + row * step}" width="11" height="11" '
                            f'rx="2" class="level-{level}"/>')
    return svg(21 + len(weeks) * step, 119, "GitHub contribution calendar",
               "A calendar of daily GitHub contributions over the past year.", "\n".join(contents))


def main(login):
    response = subprocess.check_output([
        "gh", "api", "graphql", "--paginate", "--slurp", "-f", f"query={QUERY}", "-f", f"login={login}",
    ], encoding="utf-8")
    users = [page["data"]["user"] for page in json.loads(response)]
    repos = [repo for user in users for repo in user["repositories"]["nodes"]]
    contributions = users[0]["contributionsCollection"]
    weeks = [week["contributionDays"] for week in contributions["contributionCalendar"]["weeks"]]
    output = Path(__file__).resolve().parents[2] / "assets" / "activity"
    output.mkdir(parents=True, exist_ok=True)
    for filename, contents in {
        "overview.svg": overview(repos, contributions),
        "languages.svg": languages(repos),
        "trend.svg": trend(weeks),
        "calendar.svg": calendar(weeks),
    }.items():
        (output / filename).write_text(contents, encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
