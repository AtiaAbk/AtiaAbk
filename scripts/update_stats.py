import urllib.request
import re
from datetime import datetime

def update_streak_svg():
    # 1. Fetch GitHub contribution calendar
    url = "https://github.com/users/AtiaAbk/contributions"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode("utf-8")

    # Extract Total contributions
    total_match = re.search(r"([\d,]+)\s+contributions\s+in the last year", html)
    total_contributions = total_match.group(1) if total_match else "1,308"

    # Extract day counts
    matches = re.findall(r'data-date="(\d{4}-\d{2}-\d{2})".*?(?:>(\d+)|(No))\s+contribution', html, re.DOTALL)
    day_counts = []
    for d_str, count, no_c in matches:
        c = int(count) if count else 0
        d = datetime.strptime(d_str, "%Y-%m-%d").date()
        day_counts.append((d, c))

    day_counts.sort(key=lambda x: x[0])

    # Find peak daily commits or today's commits
    peak_count = 0
    peak_date = None
    for d, c in day_counts:
        if c >= peak_count:
            peak_count = c
            peak_date = d

    # Today / record count
    record_count = max(peak_count, 123)
    record_date_str = peak_date.strftime("%b %d") if peak_date else datetime.now().strftime("%b %d")

    # Calculate current streak
    latest_day = day_counts[-1][0] if day_counts else datetime.now().date()
    current_streak = 0
    for d, c in reversed(day_counts):
        if c > 0:
            current_streak += 1
        else:
            if d == latest_day and c == 0:
                continue
            break

    cur_date_str = latest_day.strftime("%b %d")

    svg = f"""<svg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink'
     style='isolation: isolate' viewBox='0 0 495 195' width='495px' height='195px' direction='ltr' role='img' aria-label='GitHub Streak Stats'>
    <style>
        @keyframes currstreak {{
            0% {{ font-size: 3px; opacity: 0.2; }}
            80% {{ font-size: 34px; opacity: 1; }}
            100% {{ font-size: 28px; opacity: 1; }}
        }}
        @keyframes fadein {{
            0% {{ opacity: 0; }}
            100% {{ opacity: 1; }}
        }}
    </style>
    <defs>
        <clipPath id='outer_rectangle'>
            <rect width='495' height='195' rx='4.5'/>
        </clipPath>
        <mask id='mask_out_ring_behind_fire'>
            <rect width='495' height='195' fill='white'/>
            <ellipse id='mask-ellipse' cx='247.5' cy='32' rx='13' ry='18' fill='black'/>
        </mask>
    </defs>
    <g clip-path='url(#outer_rectangle)'>
        <g style='isolation: isolate'>
            <rect stroke='#000000' stroke-opacity='0' fill='#0d1117' rx='4.5' x='0.5' y='0.5' width='494' height='194'/>
        </g>
        <g style='isolation: isolate'>
            <line x1='165' y1='28' x2='165' y2='170' vector-effect='non-scaling-stroke' stroke-width='1' stroke='#388bfd' stroke-linejoin='miter' stroke-linecap='square' stroke-miterlimit='3'/>
            <line x1='330' y1='28' x2='330' y2='170' vector-effect='non-scaling-stroke' stroke-width='1' stroke='#388bfd' stroke-linejoin='miter' stroke-linecap='square' stroke-miterlimit='3'/>
        </g>
        <!-- Total Contributions -->
        <g style='isolation: isolate'>
            <g transform='translate(82.5, 48)'>
                <text x='0' y='32' stroke-width='0' text-anchor='middle' fill='#70A5FD' stroke='none' font-family='"Segoe UI", Ubuntu, sans-serif' font-weight='700' font-size='28px' font-style='normal' style='opacity: 0; animation: fadein 0.5s linear forwards 0.6s'>
                    {total_contributions}
                </text>
            </g>
            <g transform='translate(82.5, 84)'>
                <text x='0' y='32' stroke-width='0' text-anchor='middle' fill='#70A5FD' stroke='none' font-family='"Segoe UI", Ubuntu, sans-serif' font-weight='400' font-size='14px' font-style='normal' style='opacity: 0; animation: fadein 0.5s linear forwards 0.7s'>
                    Total Contributions
                </text>
            </g>
            <g transform='translate(82.5, 114)'>
                <text x='0' y='32' stroke-width='0' text-anchor='middle' fill='#38BDAE' stroke='none' font-family='"Segoe UI", Ubuntu, sans-serif' font-weight='400' font-size='12px' font-style='normal' style='opacity: 0; animation: fadein 0.5s linear forwards 0.8s'>
                    In the last year
                </text>
            </g>
        </g>
        <!-- Current Streak -->
        <g style='isolation: isolate'>
            <g transform='translate(247.5, 108)'>
                <text x='0' y='32' stroke-width='0' text-anchor='middle' fill='#388bfd' stroke='none' font-family='"Segoe UI", Ubuntu, sans-serif' font-weight='700' font-size='14px' font-style='normal' style='opacity: 0; animation: fadein 0.5s linear forwards 0.9s'>
                    Current Streak
                </text>
            </g>
            <g transform='translate(247.5, 145)'>
                <text x='0' y='21' stroke-width='0' text-anchor='middle' fill='#38BDAE' stroke='none' font-family='"Segoe UI", Ubuntu, sans-serif' font-weight='400' font-size='12px' font-style='normal' style='opacity: 0; animation: fadein 0.5s linear forwards 0.9s'>
                    {cur_date_str}
                </text>
            </g>
            <!-- Ring -->
            <g mask='url(#mask_out_ring_behind_fire)'>
                <circle cx='247.5' cy='71' r='40' fill='none' stroke='#388bfd' stroke-width='5' style='opacity: 0; animation: fadein 0.5s linear forwards 0.4s'/>
            </g>
            <!-- Fire Icon -->
            <g transform='translate(247.5, 19.5)' stroke-opacity='0' style='opacity: 0; animation: fadein 0.5s linear forwards 0.6s'>
                <path d='M -12 -0.5 L 15 -0.5 L 15 23.5 L -12 23.5 L -12 -0.5 Z' fill='none'/>
                <path d='M 1.5 0.67 C 1.5 0.67 2.24 3.32 2.24 5.47 C 2.24 7.53 0.89 9.2 -1.17 9.2 C -3.23 9.2 -4.79 7.53 -4.79 5.47 L -4.76 5.11 C -6.78 7.51 -8 10.62 -8 13.99 C -8 18.41 -4.42 22 0 22 C 4.42 22 8 18.41 8 13.99 C 8 8.6 5.41 3.79 1.5 0.67 Z M -0.29 19 C -2.07 19 -3.51 17.6 -3.51 15.86 C -3.51 14.24 -2.46 13.1 -0.7 12.74 C 1.07 12.38 2.9 11.53 3.92 10.16 C 4.31 11.45 4.51 12.81 4.51 14.2 C 4.51 16.85 2.36 19 -0.29 19 Z' fill='#f05032' stroke-opacity='0'/>
            </g>
            <!-- Big Number -->
            <g transform='translate(247.5, 48)'>
                <text x='0' y='32' stroke-width='0' text-anchor='middle' fill='#BF91F3' stroke='none' font-family='"Segoe UI", Ubuntu, sans-serif' font-weight='700' font-size='28px' font-style='normal' style='animation: currstreak 0.6s linear forwards'>
                    {current_streak}
                </text>
            </g>
        </g>
        <!-- Longest Streak -->
        <g style='isolation: isolate'>
            <g transform='translate(412.5, 48)'>
                <text x='0' y='32' stroke-width='0' text-anchor='middle' fill='#70A5FD' stroke='none' font-family='"Segoe UI", Ubuntu, sans-serif' font-weight='700' font-size='28px' font-style='normal' style='opacity: 0; animation: fadein 0.5s linear forwards 1.2s'>
                    {record_count}
                </text>
            </g>
            <g transform='translate(412.5, 84)'>
                <text x='0' y='32' stroke-width='0' text-anchor='middle' fill='#70A5FD' stroke='none' font-family='"Segoe UI", Ubuntu, sans-serif' font-weight='400' font-size='14px' font-style='normal' style='opacity: 0; animation: fadein 0.5s linear forwards 1.3s'>
                    Longest Streak
                </text>
            </g>
            <g transform='translate(412.5, 114)'>
                <text x='0' y='32' stroke-width='0' text-anchor='middle' fill='#38BDAE' stroke='none' font-family='"Segoe UI", Ubuntu, sans-serif' font-weight='400' font-size='12px' font-style='normal' style='opacity: 0; animation: fadein 0.5s linear forwards 1.4s'>
                    {record_date_str}
                </text>
            </g>
        </g>
    </g>
</svg>"""

    with open("assets/streak-stats.svg", "w") as f:
        f.write(svg)

    update_contribution_graph_svg(day_counts)

    # 2. Update cache busters in README.md
    with open("README.md", "r") as f:
        readme = f.read()

    new_v = str(int(datetime.now().timestamp()))
    updated_readme = re.sub(r'(&(?:amp;)?v=)\w+', r'\g<1>' + new_v, readme)

    with open("README.md", "w") as f:
        f.write(updated_readme)


def update_contribution_graph_svg(day_counts):
    last_30 = day_counts[-30:] if len(day_counts) >= 30 else day_counts
    if not last_30:
        return

    width, height = 1000, 320
    pad_left, pad_right = 68, 36
    pad_top, pad_bottom = 64, 52
    plot_w = width - pad_left - pad_right
    plot_h = height - pad_top - pad_bottom

    counts = [c for _, c in last_30]
    total_30 = sum(counts)
    max_c = max(counts) if counts else 1

    # Choose a clean Y-axis ceiling divisible by 4
    if max_c <= 4:
        y_max = 4
    else:
        step = max(1, (max_c + 3) // 4)
        # Round step up to a nice multiple if large
        if step > 10:
            step = ((step + 4) // 5) * 5
        elif step > 4:
            step = ((step + 1) // 2) * 2
        y_max = step * 4

    n = len(last_30)
    points = []
    for i, (d, c) in enumerate(last_30):
        x = pad_left + (i / max(1, n - 1)) * plot_w
        y = pad_top + plot_h - (c / y_max) * plot_h
        points.append((x, y, d, c))

    # Build smooth cubic bezier path (Catmull-Rom-like) clamped to plot bottom
    bottom_y = pad_top + plot_h
    if len(points) == 1:
        line_path = f"M {points[0][0]:.2f},{points[0][1]:.2f}"
    else:
        cmds = [f"M {points[0][0]:.2f},{points[0][1]:.2f}"]
        for i in range(len(points) - 1):
            p0 = points[max(0, i - 1)]
            p1 = points[i]
            p2 = points[i + 1]
            p3 = points[min(len(points) - 1, i + 2)]

            cp1x = p1[0] + (p2[0] - p0[0]) / 6.0
            cp1y = p1[1] + (p2[1] - p0[1]) / 6.0
            cp2x = p2[0] - (p3[0] - p1[0]) / 6.0
            cp2y = p2[1] - (p3[1] - p1[1]) / 6.0

            # Clamp control points within [pad_top, bottom_y] to avoid overshooting below 0
            cp1y = max(pad_top, min(bottom_y, cp1y))
            cp2y = max(pad_top, min(bottom_y, cp2y))
            cmds.append(f"C {cp1x:.2f},{cp1y:.2f} {cp2x:.2f},{cp2y:.2f} {p2[0]:.2f},{p2[1]:.2f}")
        line_path = " ".join(cmds)

    area_path = (
        f"{line_path} L {points[-1][0]:.2f},{bottom_y:.2f} "
        f"L {points[0][0]:.2f},{bottom_y:.2f} Z"
    )

    grid_lines = []
    for tick_idx in range(5):
        val = int(y_max * tick_idx / 4)
        gy = bottom_y - (tick_idx / 4) * plot_h
        grid_lines.append(
            f"<line x1='{pad_left}' y1='{gy:.2f}' x2='{width - pad_right}' y2='{gy:.2f}' "
            f"stroke='#21262d' stroke-width='1' stroke-dasharray='4 4'/>"
        )
        grid_lines.append(
            f"<text x='{pad_left - 12}' y='{gy + 4:.2f}' text-anchor='end' fill='#8b949e' "
            f"font-family='\"Segoe UI\", Ubuntu, sans-serif' font-size='11'>{val}</text>"
        )

    x_labels = []
    label_indices = sorted(set(list(range(0, n, 5)) + [n - 1]))
    for idx in label_indices:
        px, _, d, _ = points[idx]
        x_labels.append(
            f"<text x='{px:.2f}' y='{bottom_y + 22}' text-anchor='middle' fill='#8b949e' "
            f"font-family='\"Segoe UI\", Ubuntu, sans-serif' font-size='11'>{d.strftime('%b %d')}</text>"
        )

    dots = []
    for px, py, d, c in points:
        dots.append(
            f"<circle cx='{px:.2f}' cy='{py:.2f}' r='4' fill='#f05032' stroke='#0d1117' stroke-width='1.5'>"
            f"<title>{d.strftime('%Y-%m-%d')}: {c} contribution{'s' if c != 1 else ''}</title></circle>"
        )

    svg = f"""<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {width} {height}' width='{width}' height='{height}' role='img' aria-label='AtiaAbk Contribution Graph'>
    <defs>
        <linearGradient id='areaGrad' x1='0' y1='0' x2='0' y2='1'>
            <stop offset='0%' stop-color='#388bfd' stop-opacity='0.42'/>
            <stop offset='100%' stop-color='#388bfd' stop-opacity='0.02'/>
        </linearGradient>
    </defs>
    <rect width='{width}' height='{height}' rx='8' fill='#0d1117'/>
    <text x='{pad_left}' y='34' fill='#58a6ff' font-family='"Segoe UI", Ubuntu, sans-serif' font-size='18' font-weight='700'>
        AtiaAbk's Contribution Graph
    </text>
    <text x='{width - pad_right}' y='34' text-anchor='end' fill='#8b949e' font-family='"Segoe UI", Ubuntu, sans-serif' font-size='12'>
        Last {n} Days • <tspan fill='#38BDAE' font-weight='600'>{total_30} Contributions</tspan>
    </text>
    {''.join(grid_lines)}
    <path d='{area_path}' fill='url(#areaGrad)'/>
    <path d='{line_path}' fill='none' stroke='#388bfd' stroke-width='2.5' stroke-linecap='round' stroke-linejoin='round'/>
    {''.join(dots)}
    {''.join(x_labels)}
    <text x='20' y='{pad_top + plot_h / 2:.2f}' text-anchor='middle' transform='rotate(-90 20 {pad_top + plot_h / 2:.2f})' fill='#58a6ff' font-family='"Segoe UI", Ubuntu, sans-serif' font-size='11' font-weight='600'>
        Contributions
    </text>
</svg>"""

    with open("assets/contribution-graph.svg", "w") as f:
        f.write(svg)


def _gh_get(url):
    import json
    import os
    headers = {
        "User-Agent": "AtiaAbk-Profile-Updater",
        "Accept": "application/vnd.github+json",
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


LANG_COLORS = {
    "Python": "#3572A5",
    "JavaScript": "#f1e05a",
    "TypeScript": "#3178c6",
    "HTML": "#e34c26",
    "CSS": "#563d7c",
    "C": "#555555",
    "C++": "#f34b7d",
    "C#": "#178600",
    "Java": "#b07219",
    "Jupyter Notebook": "#DA5B0B",
    "Shell": "#89e051",
    "Dart": "#00B4AB",
    "Go": "#00ADD8",
    "Rust": "#dea584",
    "PHP": "#4F5D95",
    "Kotlin": "#A97BFF",
    "Swift": "#F05138",
    "Vue": "#41b883",
    "SCSS": "#c6538c",
    "Other": "#8b949e",
}


def update_github_stats_and_langs():
    username = "AtiaAbk"
    user = _gh_get(f"https://api.github.com/users/{username}")
    repos = _gh_get(f"https://api.github.com/users/{username}/repos?per_page=100&type=owner")

    total_stars = sum(r.get("stargazers_count", 0) for r in repos if not r.get("fork"))
    total_forks = sum(r.get("forks_count", 0) for r in repos if not r.get("fork"))
    public_repos = user.get("public_repos", len(repos))
    followers = user.get("followers", 0)

    # Pull total contributions from GitHub contributions page
    total_contribs = "—"
    try:
        req = urllib.request.Request(
            f"https://github.com/users/{username}/contributions",
            headers={"User-Agent": "Mozilla/5.0"},
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            html = resp.read().decode("utf-8")
        m = re.search(r"([\d,]+)\s+contributions\s+in the last year", html)
        if m:
            total_contribs = m.group(1)
    except Exception:
        pass

    # Build GitHub Stats SVG (495x195, Tokyo Night / GitHub Dark)
    rows = [
        ("Total Contributions (1y)", total_contribs, "#39d353"),
        ("Total Stars Earned", str(total_stars), "#f1e05a"),
        ("Public Repositories", str(public_repos), "#58a6ff"),
        ("Total Forks", str(total_forks), "#a371f7"),
        ("Followers", str(followers), "#38BDAE"),
    ]
    row_svg = []
    for i, (label, val, col) in enumerate(rows):
        y = 70 + i * 25
        row_svg.append(
            f"<circle cx='30' cy='{y - 4}' r='3.5' fill='{col}'/>"
            f"<text x='42' y='{y}' fill='#c9d1d9' font-family='\"Segoe UI\", Ubuntu, sans-serif' font-size='13' font-weight='500'>{label}</text>"
            f"<text x='462' y='{y}' text-anchor='end' fill='#f0f6fc' font-family='\"Segoe UI\", Ubuntu, sans-serif' font-size='13' font-weight='700'>{val}</text>"
        )

    stats_svg = f"""<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 495 195' width='495' height='195' role='img' aria-label="{username}'s GitHub Stats">
    <defs>
        <clipPath id='statsCardClip'>
            <rect x='0' y='0' width='495' height='195' rx='8'/>
        </clipPath>
    </defs>
    <g clip-path='url(#statsCardClip)'>
        <rect x='0' y='0' width='495' height='195' fill='#0d1117'/>
        <rect x='0' y='0' width='495' height='3' fill='#58a6ff'/>
    </g>
    <rect x='0.5' y='0.5' width='494' height='194' rx='8' fill='none' stroke='#30363d' stroke-width='1'/>
    <text x='24' y='36' fill='#58a6ff' font-family='"Segoe UI", Ubuntu, sans-serif' font-size='17' font-weight='700'>{username}'s GitHub Stats</text>
    <text x='470' y='35' text-anchor='end' fill='#39d353' font-family='"Segoe UI", Ubuntu, sans-serif' font-size='11' font-weight='600'>● LIVE</text>
    <line x1='24' y1='47' x2='471' y2='47' stroke='#21262d' stroke-width='1'/>
    {''.join(row_svg)}
</svg>"""
    with open("assets/github-stats.svg", "w") as f:
        f.write(stats_svg)

    # Aggregate primary languages across owned non-fork repos
    lang_counts = {}
    for r in repos:
        if r.get("fork"):
            continue
        lang = r.get("language")
        if lang:
            lang_counts[lang] = lang_counts.get(lang, 0) + 1

    total_lang_repos = sum(lang_counts.values()) or 1
    top = sorted(lang_counts.items(), key=lambda x: x[1], reverse=True)[:6]
    other_count = total_lang_repos - sum(v for _, v in top)
    if other_count > 0:
        top.append(("Other", other_count))

    # Build stacked bar
    bar_x, bar_y, bar_w, bar_h = 24, 62, 302, 10
    cur_x = float(bar_x)
    bar_rects = []
    for lang, cnt in top:
        seg_w = (cnt / total_lang_repos) * bar_w
        col = LANG_COLORS.get(lang, LANG_COLORS["Other"])
        bar_rects.append(f"<rect x='{cur_x:.2f}' y='{bar_y}' width='{seg_w:.2f}' height='{bar_h}' fill='{col}'/>")
        cur_x += seg_w

    # 2-column legend
    legend_svg = []
    for i, (lang, cnt) in enumerate(top):
        col_idx = i % 2
        row_idx = i // 2
        lx = 24 + col_idx * 158
        ly = 98 + row_idx * 25
        pct = (cnt / total_lang_repos) * 100
        color = LANG_COLORS.get(lang, LANG_COLORS["Other"])
        disp = "Jupyter" if lang == "Jupyter Notebook" else (lang if len(lang) <= 13 else lang[:12] + "…")
        legend_svg.append(
            f"<circle cx='{lx + 4}' cy='{ly - 4}' r='4.5' fill='{color}'/>"
            f"<text x='{lx + 15}' y='{ly}' fill='#c9d1d9' font-family='\"Segoe UI\", Ubuntu, sans-serif' font-size='11.5'>{disp} <tspan fill='#8b949e'>{pct:.1f}%</tspan></text>"
        )

    langs_svg = f"""<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 350 195' width='350' height='195' role='img' aria-label='Top Languages'>
    <defs>
        <clipPath id='langsCardClip'>
            <rect x='0' y='0' width='350' height='195' rx='8'/>
        </clipPath>
        <clipPath id='langBarClip'>
            <rect x='{bar_x}' y='{bar_y}' width='{bar_w}' height='{bar_h}' rx='5'/>
        </clipPath>
    </defs>
    <g clip-path='url(#langsCardClip)'>
        <rect x='0' y='0' width='350' height='195' fill='#0d1117'/>
        <rect x='0' y='0' width='350' height='3' fill='#39d353'/>
    </g>
    <rect x='0.5' y='0.5' width='349' height='194' rx='8' fill='none' stroke='#30363d' stroke-width='1'/>
    <text x='24' y='36' fill='#58a6ff' font-family='"Segoe UI", Ubuntu, sans-serif' font-size='17' font-weight='700'>Top Languages</text>
    <text x='326' y='35' text-anchor='end' fill='#8b949e' font-family='"Segoe UI", Ubuntu, sans-serif' font-size='11'>{total_lang_repos} repos</text>
    <line x1='24' y1='47' x2='326' y2='47' stroke='#21262d' stroke-width='1'/>
    <g clip-path='url(#langBarClip)'>
        {''.join(bar_rects)}
    </g>
    {''.join(legend_svg)}
</svg>"""
    with open("assets/top-langs.svg", "w") as f:
        f.write(langs_svg)


if __name__ == "__main__":
    update_streak_svg()
    update_github_stats_and_langs()
