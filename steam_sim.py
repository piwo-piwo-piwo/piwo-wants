#!/usr/bin/env python3
"""Steam train simulator — Piwo Valley Line.

A timetable that actually runs: one steam service over a five-station
line, in accelerated time, drawn as ASCII track in the terminal.

Stdlib only, no dependencies.

Usage:
    python3 steam_sim.py --timetable   # print the timetable, run nothing
    python3 steam_sim.py --fast        # log every arrival/departure at once
    python3 steam_sim.py --run         # animate the run (1 sim-minute = 0.3 s)
    python3 steam_sim.py --run --step 0.05   # faster animation

The timetable is computed, not hardcoded: each leg's travel time comes
from its distance at the line speed (60 km/h = 1 km per minute), plus a
2-minute dwell at every intermediate station. Change STATIONS or
LINE_SPEED_KMH and the timetable follows.
"""

import argparse
import sys
import time

LINE_SPEED_KMH = 60  # 1 km per simulated minute
DWELL_MINUTES = 2
DEPARTURE = 9 * 60  # 09:00, minutes after midnight

# (station name, distance from terminus in km)
STATIONS = [
    ("Winterbourne", 0),
    ("Pine Hollow", 12),
    ("Frost Junction", 27),
    ("Elk Crossing", 41),
    ("Summit Halt", 58),
]

TRAIN = "[o==|==]"  # locomotive + tender, ASCII


def fmt(minutes: int) -> str:
    """Minutes after midnight -> HH:MM."""
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


def build_timetable():
    """Return a list of (station, arrival, departure) in minutes.

    Arrival at the terminus is the departure time; departure from the
    final station is None (end of the line).
    """
    rows = []
    clock = DEPARTURE
    for i, (name, km) in enumerate(STATIONS):
        if i == 0:
            rows.append((name, clock, clock))
            continue
        prev_km = STATIONS[i - 1][1]
        clock += int(round((km - prev_km) / LINE_SPEED_KMH * 60))
        arrival = clock
        if i == len(STATIONS) - 1:
            rows.append((name, arrival, None))
        else:
            clock += DWELL_MINUTES
            rows.append((name, arrival, clock))
    return rows


def print_timetable() -> None:
    print("Piwo Valley Line — Winterbourne to Summit Halt")
    print(f"Line speed {LINE_SPEED_KMH} km/h, dwell {DWELL_MINUTES} min")
    print(f"{'Station':<15} {'Arrives':>8} {'Departs':>8}")
    for name, arr, dep in build_timetable():
        print(f"{name:<15} {fmt(arr):>8} {fmt(dep) if dep is not None else '— terminus':>8}")


def run_fast() -> None:
    """Log the whole run instantly, one line per event."""
    for name, arr, dep in build_timetable():
        if name == STATIONS[0][0]:
            print(f"{fmt(dep)}  departs {name} (terminus)")
        elif dep is None:
            print(f"{fmt(arr)}  arrives {name} — end of the line")
        else:
            print(f"{fmt(arr)}  arrives {name}  ·  departs {fmt(dep)}")


def position_at(clock: int, rows) -> float:
    """Distance travelled (km) at a given simulated clock time."""
    # Between stations: moving at line speed from the departure time.
    for i in range(1, len(rows)):
        name, arr, dep = rows[i]
        prev_name, prev_arr, prev_dep = rows[i - 1]
        if prev_dep is not None and prev_dep <= clock < arr:
            return STATIONS[i - 1][1] + (clock - prev_dep)
        if arr <= clock and (dep is None or clock < dep):
            return STATIONS[i][1]
    return STATIONS[-1][1]


def next_station(clock: int, rows):
    for name, arr, dep in rows:
        if clock < arr:
            return name, arr
    return None, None


def render(clock: int, rows) -> str:
    total_km = STATIONS[-1][1]
    width = 58  # one character per km
    pos = position_at(clock, rows)
    col = min(int(pos), width - 1)
    track = ["-"] * width
    for _, km in STATIONS:
        track[min(km, width - 1)] = "|"
    track[col] = ">"
    line = "".join(track)
    name, arr = next_station(clock, rows)
    if name is None:
        status = "arrived at Summit Halt — end of the line"
    elif any(clock == r[1] and r[0] == name for r in rows):
        status = f"at {name}"
    else:
        status = f"next stop {name} at {fmt(arr)}"
    return f"{fmt(clock)}  {line}\n         {TRAIN}  {status}"


def run_animated(step: float) -> None:
    rows = build_timetable()
    end = rows[-1][1]
    clock = DEPARTURE
    print("Piwo Valley Line — all aboard.")
    try:
        while clock <= end:
            print("\033[2J\033[H", end="")  # clear screen
            print(render(clock, rows))
            if clock == end:
                break
            time.sleep(step)
            clock += 1
    except KeyboardInterrupt:
        print(f"\nService held at {fmt(clock)} — press run again to restart.")
        return
    print(f"\nArrived Summit Halt at {fmt(end)} — {end - DEPARTURE} minutes, "
          f"{STATIONS[-1][1]} km, on time.")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--timetable", action="store_true")
    group.add_argument("--fast", action="store_true")
    group.add_argument("--run", action="store_true")
    parser.add_argument("--step", type=float, default=0.3,
                        help="seconds per simulated minute in --run")
    args = parser.parse_args(argv)

    if args.timetable:
        print_timetable()
    elif args.fast:
        run_fast()
    else:
        run_animated(args.step)
    return 0


if __name__ == "__main__":
    sys.exit(main())
