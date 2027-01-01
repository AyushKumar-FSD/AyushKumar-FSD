"""Build the daily Midnight Metro puzzles alongside the contribution snake."""
import sys
from datetime import date
from pathlib import Path
from random import Random
from string import Template
from xml.sax.saxutils import escape

from daily import JOKES, QUOTES


def puzzles(day):
    rng = Random(day.toordinal())
    platforms = [p for p in range(32) if 2 <= p.bit_count() <= 4]
    # Cycle through every platform once before repeating the sequence.
    Random(42).shuffle(platforms)
    platform = platforms[day.toordinal() % len(platforms)]
    # Pick the winner first so transfers are as likely to win as direct trips.
    paths = ("ABD", "ACD", "ABCD", "ACBD")
    winner = rng.choice(paths)
    while True:
        edges = {link: rng.randint(1, 9) for link in ("AB", "BD", "AC", "CD", "BC")}
        routes = {}
        for route in paths:
            routes[route] = [edges["".join(sorted(pair))] for pair in zip(route, route[1:])]
        times = routes.pop(winner)
        if sum(times) < min(map(sum, routes.values())):
            return platform, edges, winner, times


def render(day, dest):
    platform, edges, winner, times = puzzles(day)
    bits = f"{platform:05b}"
    values = (16, 8, 4, 2, 1)
    addition = " + ".join(str(v) for v in values if v & platform)
    journey = " → ".join(winner)
    legs = " + ".join(map(str, times))
    duration = f"{sum(times)} min"
    cost = f"{legs} = {duration}"
    stamp = day.strftime("%d %b").upper()

    def artwork(name, **data):
        source = Path(__file__).with_name(name + ".svg.in").read_text(encoding="utf-8")
        (dest / (name + ".svg")).write_text(Template(source).substitute(stamp=stamp, **data), encoding="utf-8")

    lights = "".join(
        f'<g transform="translate({389 + 107*i} 174)"><use xlink:href="#bit{bit}" transform="scale(.86)"/>'
        f'<text y="78" fill="#d4c8ff">{value}</text></g>'
        for i, (bit, value) in enumerate(zip(bits, values))
    )
    artwork("platform", lights=lights, bits=bits)
    artwork("route", platform=platform, addition=addition, **edges)
    artwork("home", journey=journey, cost=cost, legs=legs, duration=duration)
    quote = QUOTES[day.toordinal() % len(QUOTES)]
    joke = JOKES[day.toordinal() % len(JOKES)]
    artwork("daily", quote1=escape(quote[0]), quote2=escape(quote[1]),
            joke1=escape(joke[0]), joke2=escape(joke[1]))

    links = "\n".join(f"- {a} to {b} takes {n} min" for (a, b), n in edges.items())
    text = f"""### Midnight Metro · {stamp}

**1. Find the platform**

Read the five bits from left to right. What decimal number do they represent?

`{bits}` · The places are worth 16, 8, 4, 2 and 1.

<details>
<summary><kbd>&nbsp;01 &nbsp;│&nbsp; Show platform&nbsp;</kbd></summary>

**Platform {platform}**. Add the places marked 1. {addition} = {platform}.

**2. Find the quickest route from A to D**

Each line runs both ways. Travel times are in minutes.

{links}

<details>
<summary><kbd>&nbsp;02 &nbsp;│&nbsp; Fastest route&nbsp;</kbd></summary>

**{journey}** takes {cost}. Compare the total time for all four possible routes, including the two that use the B–C transfer.

</details>
</details>

### Quote of the day

> {" ".join(quote)}

### Joke of the day

{" ".join(joke)}

[Back to Ayush’s profile](https://github.com/AyushKumar-FSD)
"""
    (dest / "midnight-metro.md").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    render(date.today(), Path(sys.argv[1]))
