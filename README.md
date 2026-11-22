# RAM Watchdog

A lightweight Python utility that monitors system RAM usage in real time and triggers a native desktop alert before memory spikes cause the system to hang (>85%).

## Features
- Continuous background memory monitoring using `psutil`
- Sorts processes to rank top memory-consuming processes
- Produces desktop toast notifications via `plyer` showing available RAM (GB) and the top 3 storage consuming processes
- Anti-spam alert cooldown so notifications only trigger once per spike

## Setup & Usage
1. Install the required libraries:
   ```bash
   pip install -r requirements.txt
2. Run the monitor:
    python ram_watchdog.py
