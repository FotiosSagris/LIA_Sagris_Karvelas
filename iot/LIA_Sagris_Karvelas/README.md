
# SMART NIGHT LIGHT

Team: Fotios Sagris, Konstantinos Karvelas
Course: 420-302-VA Internet of Things, Fall 2026
Based on Quick Guide recipe: 1, Smart Night Light
Board: UNO R4 WIFI

## What it does
Our project reads the light level from the LDR sensor and checks the current threshold and margin settings. It decides to turn on the light if light < threshold-margin, or turn off the light if light > threshold
+margin and hold the current state if the LED. It acts by turning the LED on and off while the web page shows light,lamp, switches,and on_seconds values. It also shows threshold and margin controls.

## Wiring
We used pin A0 on the arduino to read the LDR value
We used pin D9 on the arduino to control the LED
We used 5V and GND
Check picture for full wiring in docs

## How to run it
    cd ~/iot-labs/project
    source .venv/bin/activate
    python app.py          (terminal A)
    python project.py      (terminal B)
Then open http://THE-PI-ADDRESS:5000/

## What we changed
1. Lamp ON timer: It counts how many seconds the lamp has been ON and displays it on dashboard. Lines 25,26: creates on_seconds and a timer. Lines 30-32: measures how much time passed since last loop. 
Lines 51-52: Adds that time to on_seconds while lamp is on. Line 58: sends on_seconds to the dashboard
2. Switch Log: It saves the date, time, switch count, and light level to data/switch.csv. Lines 2-4: imports csv, datetime, and Path to write the file. Lines 17-21: create the data folder and switches.csv with headers if they dont exist yet.
Lines 41-47: Adds a new row to data/switches.csv whenever the light turns on

## Acceptance table
| ID | Test | Expected | Observed | OK |
|----|------|----------|----------|----|
| M1 |Cover the sensor|LED on within 1s, lamp says ON|lamp said ON|yes|
| M2 |Uncover the sensor|LED off, lamp says OFF|lamp said OFF|yes|
| M3 |Do not touch sensor, set threshold 20 above the current light|lamp turns on by itself |Lamp stayed ON by itself|yes|
| M4 |Cover the sensor for 10s, then uncover| switches rises by 1||yes|
| C1 |Cover the sensor to turn on lamp for 10 seconds, then uncover lamp|on_seconds increases while lamp is on and stops when lamp off |The on_seconds values updates and works|yes|
| C2 |Trigger 2 on switches by covering and uncovering sensor |Each switch details shows in data/switches.csv |all the switches are documented in the csv file|yes|

## Limits and what we learned
One honest limit: We dont think there is a limit to our project, but there could be a potential fault if the LED is close to the LDR. That can break the system.

Foti:Using 2 limits (to turn on and turn off) instead of a single cutoff keeps the lamp from flickering when light levels hover near the boundary or when the LED slightly illuminates the sensor.

Kosta: Running app.py and project.py together shows how a sensor reading moves from Arduino into Python. Also, how values can show up on the browser dashboard.

Github: https://github.com/FotiosSagris/LIA_Sagris_Karvelas

Video Proof: https://youtube.com/shorts/NUK43c2gQN8
