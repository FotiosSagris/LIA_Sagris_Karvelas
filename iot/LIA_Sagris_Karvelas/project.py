# project.py: 1 · Smart night light. Board: UNO R4 WiFi 
# Team Fotios Sagris and Konstantinos Karvelas
#Changes: 1. Lamp on time as "on_seconds"
# 2. Switch log appended to data/switches.csv
import csv
from datetime import datetime
from pathlib import Path
import time
from bench import Board, Link

board = Board()
link = Link(
    title="Smart night light",
    chart="light",
    line="threshold",
    controls={"threshold": 30, "margin": 5},
    board=board,
)

log_path = Path("data/switches.csv")
log_path.parent.mkdir(parents=True, exist_ok=True)
if not log_path.exists():
    with log_path.open("w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow(["timestamp", "state", "switches", "light"])

lamp = False
switches = 0
on_seconds = 0.0
last_tick = time.monotonic()

try:
    while True:
        now = time.monotonic()
        dt = now - last_tick
        last_tick = now

        light = board.light()
        threshold = link.get("threshold")
        margin = link.get("margin")

        if not lamp and light < threshold - margin:      # clearly dark
            lamp = True
            switches = switches + 1
            with log_path.open("a", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow([
                    datetime.now().isoformat(timespec="seconds"),
                    "ON",
                    switches,
                    light,
                ])
        elif lamp and light > threshold + margin:        # clearly bright
            lamp = False

        if lamp:
            on_seconds += dt

        board.led(100 if lamp else 0)
        link.send("light", light)
        link.send("lamp", "ON" if lamp else "OFF")
        link.send("switches", switches)
        link.send("on_seconds", round(on_seconds, 1))
        time.sleep(0.5)
except KeyboardInterrupt:
    print("stopped")


