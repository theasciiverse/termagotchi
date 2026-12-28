#!/usr/bin/env python3
"""Plays Termagotchi in a tmux pane, for the catalog preview.

  python3 -I asciiverse/drive.py SOCKET SESSION setup   an Ember egg, seconds from hatching
  python3 -I asciiverse/drive.py SOCKET SESSION play    the egg's first minute in the meadow

The mini-game is played by looking: the falling things have colors of their own.
"""
import re
import subprocess
import sys
import time

SOCKET, SESSION, PART = sys.argv[1:4]
FRUIT, STAR, GOLDEN, ROCK = (255, 127, 168), (255, 216, 107), (255, 201, 77), (154, 160, 184)
VALUE = {FRUIT: 2, STAR: 4, GOLDEN: 8}
LANES = 9
TOKEN = re.compile(r"\x1b\[([0-9;]*)m|(.)")


def tmux(*args):
    return subprocess.run(["tmux", "-L", SOCKET, *args], capture_output=True, text=True).stdout


def key(name, wait=0.0):
    tmux("send-keys", "-t", SESSION, name)
    time.sleep(wait)


def typed(text):
    tmux("send-keys", "-t", SESSION, "-l", text)
    key("Enter", 0.3)


def screen(*flags):
    return tmux("capture-pane", "-p", *flags, "-t", SESSION)


def pixels():
    """Yields (column, row, color), two half-block pixels a cell."""
    fg = bg = None
    for y, line in enumerate(screen("-e", "-N").split("\n")):
        x = 0
        for codes, char in TOKEN.findall(line):
            if char:
                yield x, 2 * y, fg if char in "▀█" else bg
                yield x, 2 * y + 1, fg if char in "▄█" else bg
                x += 1
                continue
            for kind, r, g, b in re.findall(r"([34]8);2;(\d+);(\d+);(\d+)", codes):
                color = (int(r), int(g), int(b))
                fg, bg = (color, bg) if kind == "38" else (fg, color)


def falling(width=100):
    """What falls in each lane: {lane: (height, color)}, the lowest one."""
    seen = {}
    for x, y, color in pixels():
        if color in VALUE or color == ROCK:
            if 2 <= y < 52:
                seen.setdefault((x * LANES // width, color), []).append(y)
    lanes = {}
    for (lane, color), ys in seen.items():
        if len(ys) >= 6 and max(ys) > lanes.get(lane, (0, None))[0]:
            lanes[lane] = (max(ys), color)
    return lanes


def catch_stars():
    lane, end = LANES // 2, time.time() + 25
    while time.time() < end and "TIME'S UP" not in screen():
        lanes = falling()
        good = [(height + 3 * VALUE[color] - 4 * abs(at - lane), at)
                for at, (height, color) in lanes.items() if color in VALUE]
        goal = max(good)[1] if good else lane
        if lanes.get(goal, (0, None))[1] == ROCK:
            goal = lane
        if goal != lane:
            step = 1 if goal > lane else -1
            key("d" if step > 0 else "a")
            lane += step
        time.sleep(0.05)


def setup():
    time.sleep(1)
    for _ in range(2):
        key("Right", 0.2)
    typed("Biscuit")
    key("F2", 0.3)
    typed("age 53")
    key("Escape", 0.2)
    key("q", 0.3)
    key("y", 0.5)


def play():
    end = time.time() + 20
    while time.time() < end and "Egg" in screen():
        time.sleep(0.2)
    time.sleep(3.5)
    key("1", 2.3)
    key("8", 2.3)
    key("4", 2.6)
    key("3")
    catch_stars()
    time.sleep(3)
    key("Enter", 1)
    key("j", 2)
    key("6", 1.3)
    key("Enter", 1.5)
    key("Escape", 2.5)
    key("t", 0.7)
    for _ in range(4):
        key("Right", 0.5)
    key("Enter", 0.8)
    key("5", 5)


{"setup": setup, "play": play}[PART]()
