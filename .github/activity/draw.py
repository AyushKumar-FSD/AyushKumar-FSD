"""Render GitHub's public contribution days as a looping pixel-art scoreboard."""
import json
import sys
from datetime import date, timedelta
from itertools import groupby
from pathlib import Path
from string import Template

TICK = 115  # milliseconds per square
COLORS = {
    "FIRST_QUARTILE": "#9371ec", "SECOND_QUARTILE": "#dc7cca",
    "THIRD_QUARTILE": "#ff8a8c", "FOURTH_QUARTILE": "#ffce80",
}


def route(weeks):
    # Alternate vertical sweeps. Turn far enough to enter the next week above or below every dot.
    columns = sorted(weeks)
    y = min(weeks[columns[0]]) if columns else 3
    path = [(-2, y)]
    for i, x in enumerate(columns):
        path.extend((col, y) for col in range(path[-1][0] + 1, x + 1))
        rows = [r for col in columns[i:i + 2] for r in weeks[col]]
        end = min(rows) if i % 2 else max(rows)
        while y != end:
            y += 1 if end > y else -1
            path.append((x, y))
    path.extend((col, y) for col in range(path[-1][0] + 1, 66))
    return path


def render(days):
    dates = [date.fromisoformat(day["date"]) for day in days]
    if not 365 <= len(dates) <= 371 or any(b - a != timedelta(days=1) for a, b in zip(dates, dates[1:])):
        raise ValueError("Incomplete GitHub calendar")
    counts = [day["contributionCount"] for day in days]
    if not all(type(n) is int and n >= 0 for n in counts):
        raise ValueError("Invalid contribution count")

    weeks, dots = {}, {}
    sunday = dates[-1] - timedelta(weeks=52, days=(dates[-1].weekday() + 1) % 7)
    for d, day, count in zip(dates, days, counts):
        if count and d >= sunday:
            x, y = divmod((d - sunday).days, 7)
            weeks.setdefault(x, []).append(y)
            dots[x, y] = COLORS[day["contributionLevel"]]

    path = route(weeks)
    steps = len(path) - 1
    assert len(set(path)) == len(path) and dots.keys() <= set(path)
    assert all(abs(x - a) + abs(y - b) == 1 for (x, y), (a, b) in zip(path, path[1:]))

    turns, angles, bites, cells, snake = [], [], [], [], []
    direction = None
    for i, (x, y) in enumerate(path):
        pct = f"{100 * i / steps:.4f}%"
        if (x, y) in dots:
            cells.append(f'<rect class="c{i}" x="{16*x+1}" y="{16*y+1}" width="13" height="13" rx="2" fill="{dots[x, y]}"/>')
            bites.append(f'.c{i} {{animation: eat{i} {steps * TICK}ms steps(1) infinite}}')
            bites.append(f'@keyframes eat{i} {{{pct} {{opacity:0}}}}')
        nxt = None if i == steps else (path[i + 1][0] - x, path[i + 1][1] - y)
        if nxt != direction:
            turns.append(f'{pct} {{transform:translate({16*x+7.5}px,{16*y+7.5}px)}}')
            if nxt:
                angles.append(f'{pct} {{transform:rotate({90 * nxt[1]}deg)}}')
            direction = nxt

    for i in range(8, 0, -1):
        size = 16 - i
        snake.append(f'<rect class="part" x="{-size/2}" y="{-size/2}" width="{size}" height="{size}" rx="2" fill="hsl({144 + 7*i},80%,{74 - 3*i}%)" style="animation-delay:{i * TICK}ms"/>')
    snake.append('<g class="part"><use class="face" xlink:href="#head"/></g>')
    streak = max((len(list(run)) for active, run in groupby(counts, bool) if active), default=0)
    template = Template(Path(__file__).with_name("snake.svg.in").read_text(encoding="utf-8"))
    return template.substitute(total=sum(counts), active=sum(map(bool, counts)), streak=streak,
                               angles="\n        ".join(angles), peak=max(counts), duration=f"{steps * TICK}ms",
                               turns="\n        ".join(turns), bites="\n        ".join(bites),
                               cells="\n    ".join(cells), snake="\n    ".join(snake))


if __name__ == "__main__":
    sys.stdout.buffer.write(render(json.load(sys.stdin)).encode("utf-8"))
