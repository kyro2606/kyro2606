"""Draw the stat cards of the profile README, in light and dark.

GITHUB_TOKEN gives the weekly chart from the public contribution calendar.
STATS_TOKEN gives the monthly changes and the focus card. It needs read access to
the contents of the repositories in PROJECTS. Without it, those two cards stay as they are.
If a request fails, the script stops before it writes, so the last good cards stay.
"""

import concurrent.futures
import datetime as dt
import json
import os
import pathlib
import sys
import urllib.request

LOGIN = "kyro2606"
ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"
WEEKS = 26
MONTHS = 6
FOCUS_DAYS = 90
MAX_LINES = 10_000  # A larger commit is an import or generated files, not written code.
PROJECTS = {  # Only these repositories are read. The value is the main language.
    "clonesome": "Rust",
    "wynn-brain": "Python",
    "atsc-predictive-interface": "Python",
    "legal-text-aid-vn": "Research",
    "dimensionality-reduction-benchmark": "Python",
}
QUERY = """query($login: String!) {
  user(login: $login) { contributionsCollection { contributionCalendar {
    totalContributions
    weeks { firstDay contributionDays { date contributionCount } }
  } } }
}"""

COMMITS = """query($login: String!, $name: String!, $author: ID!, $since: GitTimestamp!, $after: String) {
  repository(owner: $login, name: $name) { defaultBranchRef { target { ... on Commit {
    history(first: 100, after: $after, since: $since, author: {id: $author}) {
      pageInfo { hasNextPage endCursor }
      nodes { committedDate additions deletions parents { totalCount } }
    } } } } }
}"""

THEMES = {
    "light": dict(surface="#ffffff", border="#d1d9e0", ink="#1f2328", muted="#59636e",
                  grid="#e7e7e7", axis="#c2c2c2", bar="#257de0", add="#1a7f37", cut="#d1242f"),
    "dark": dict(surface="#0d1117", border="#3d444d", ink="#f0f6fc", muted="#9198a1",
                 grid="#262c36", axis="#474e57", bar="#338ced", add="#3fb950", cut="#f85149"),
}


def query(token, text, **variables):
    body = json.dumps({"query": text, "variables": {"login": LOGIN, **variables}}).encode()
    request = urllib.request.Request(
        "https://api.github.com/graphql", data=body,
        headers={"Authorization": f"Bearer {token}", "User-Agent": "profile-stats"})
    with urllib.request.urlopen(request, timeout=40) as response:
        data = json.load(response)
    if data.get("errors") or not data.get("data"):
        raise RuntimeError("GitHub refused a query. Check the access of the token.")
    return data["data"]


def commits(token, name, author, since):
    """Each commit on the default branch: (date, added lines, deleted lines). No merges."""
    found, after = [], None
    while True:
        data = query(token, COMMITS, name=name, author=author, since=since, after=after)
        page = data["repository"]["defaultBranchRef"]["target"]["history"]
        found += [(c["committedDate"][:10], c["additions"], c["deletions"])
                  for c in page["nodes"] if c["parents"]["totalCount"] < 2]
        if not page["pageInfo"]["hasNextPage"]:
            return found
        after = page["pageInfo"]["endCursor"]


def last_months(today):
    first = today.year * 12 + today.month - 1
    return [f"{m // 12}-{m % 12 + 1:02}" for m in range(first, first - MONTHS, -1)]


def weekly_totals(calendar):
    weeks = [(w["firstDay"], sum(d["contributionCount"] for d in w["contributionDays"]))
             for w in calendar["weeks"]][-WEEKS:]
    if not weeks or not calendar["totalContributions"]:
        raise RuntimeError("The calendar is empty")
    return weeks


def card(theme, title, subtitle, body):
    t = THEMES[theme]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="400" height="220" viewBox="0 0 400 220" role="img" aria-label="{title}">
<style>text{{font-family:system-ui,-apple-system,"Segoe UI",sans-serif;fill:{t['muted']};font-size:13px}}.t{{fill:{t['ink']};font-size:16px;font-weight:600}}.n{{font-size:15px;font-variant-numeric:tabular-nums}}</style>
<rect x="0.5" y="0.5" width="399" height="219" rx="10" fill="{t['surface']}" stroke="{t['border']}"/>
<text class="t" x="20" y="32">{title}</text>
<text x="20" y="52">{subtitle}</text>
{body}
</svg>
"""


def nice_step(top):
    """The smallest clean step that covers `top` with at most 4 gridlines."""
    size = 1
    while True:
        for step in (size, 2 * size, 5 * size):
            if step * 4 >= top:
                return step
        size *= 10


def weekly_card(theme, weeks):
    t = THEMES[theme]
    left, right, top, base = 56, 384, 76, 188
    peak = max(count for _, count in weeks)
    step = nice_step(max(peak, 4))
    limit = step * -(-peak // step) or step
    band = (right - left) / len(weeks)
    out = []
    for value in range(0, limit + 1, step):
        y = base - (base - top) * value / limit
        out.append(f'<line x1="{left}" x2="{right}" y1="{y:.1f}" y2="{y:.1f}" '
                   f'stroke="{t["axis"] if value == 0 else t["grid"]}"/>'
                   f'<text x="{left - 8}" y="{y + 4:.1f}" text-anchor="end">{value:,}</text>')
    month, label_x = None, -99.0
    for i, (first, count) in enumerate(weeks):
        x = left + band * i + 1.5
        width = band - 3
        height = (base - top) * count / limit
        if height:
            r = min(3.0, height)
            out.append(f'<path fill="{t["bar"]}" d="M{x:.1f} {base}v{-(height - r):.1f}'
                       f'q0 {-r:.1f} {r:.1f} {-r:.1f}h{width - 2 * r:.1f}'
                       f'q{r:.1f} 0 {r:.1f} {r:.1f}v{height - r:.1f}z"/>')
        name = dt.date.fromisoformat(first).strftime("%b")
        if name != month and x - label_x > 32 and x < right - 24:
            out.append(f'<text x="{x:.1f}" y="{base + 18}">{name}</text>')
            label_x = x
        month = name
    return card(theme, "Contributions per week",
                f"Last {len(weeks)} weeks, current week still open", "\n".join(out))


def changes_card(theme, today, history):
    t = THEMES[theme]
    totals = {month: [0, 0] for month in last_months(today)}
    for date, added, deleted in (c for found in history.values() for c in found):
        if date[:7] in totals and added <= MAX_LINES:
            totals[date[:7]][0] += added
            totals[date[:7]][1] += deleted
    out = []
    for i, (month, (added, deleted)) in enumerate(totals.items()):
        y = 82 + 24 * i
        name = dt.date.fromisoformat(month + "-01").strftime("%b %Y")
        out.append(f'<text class="n" x="20" y="{y}">{name}</text>'
                   f'<text class="n" x="250" y="{y}" text-anchor="end" style="fill:{t["add"]}">+{added:,}</text>'
                   f'<text class="n" x="380" y="{y}" text-anchor="end" style="fill:{t["cut"]}">\u2212{deleted:,}</text>')
    return card(theme, "Lines changed per month",
                f"{len(history)} projects, commits over {MAX_LINES:,} lines left out", "\n".join(out))


def focus_card(theme, today, history):
    t = THEMES[theme]
    start = (today - dt.timedelta(days=FOCUS_DAYS)).isoformat()
    counts = sorted(((sum(c[0] >= start for c in found), name) for name, found in history.items()), reverse=True)
    peak = max(counts[0][0], 1)
    out = []
    for i, (count, name) in enumerate(counts):
        y = 78 + 29 * i
        out.append(f'<text x="20" y="{y}"><tspan style="fill:{t["ink"]}">{name}</tspan> {PROJECTS[name]}</text>'
                   f'<text x="380" y="{y}" text-anchor="end">{count:,}</text>'
                   f'<rect x="20" y="{y + 6}" width="360" height="6" rx="3" fill="{t["grid"]}"/>'
                   f'<rect x="20" y="{y + 6}" width="{max(360 * count / peak, 6 if count else 0):.1f}" height="6" rx="3" fill="{t["bar"]}"/>')
    return card(theme, "Focus now", f"Commits per project, last {FOCUS_DAYS} days", "\n".join(out))


def main():
    token, stats_token = os.environ.get("GITHUB_TOKEN"), os.environ.get("STATS_TOKEN")
    if not token:
        sys.exit("GITHUB_TOKEN is not set")
    calendar = query(token, QUERY)["user"]["contributionsCollection"]["contributionCalendar"]
    weeks = weekly_totals(calendar)
    cards = {f"stats-weekly-{theme}.svg": weekly_card(theme, weeks) for theme in THEMES}
    if stats_token:
        today = dt.datetime.now(dt.timezone.utc).date()
        author = query(stats_token, "query($login: String!) { user(login: $login) { id } }")["user"]["id"]
        since = last_months(today)[-1] + "-01T00:00:00Z"
        with concurrent.futures.ThreadPoolExecutor(len(PROJECTS)) as pool:
            history = dict(zip(PROJECTS, pool.map(
                lambda name: commits(stats_token, name, author, since), PROJECTS)))
        for theme in THEMES:
            cards[f"stats-changes-{theme}.svg"] = changes_card(theme, today, history)
            cards[f"stats-focus-{theme}.svg"] = focus_card(theme, today, history)
    else:
        print("STATS_TOKEN is not set: the changes card and the focus card stay as they are")
    for name, svg in cards.items():
        (ASSETS / name).write_text(svg, encoding="utf-8", newline="\n")
    print(f"Wrote {len(cards)} cards")


if __name__ == "__main__":
    main()
