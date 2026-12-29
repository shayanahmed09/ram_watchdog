# RAM Watchdog

## Problem & Motivation
Entering Grade 12, my laptop usage increased considerably. With university applications, A Level past paper practice and VS Code programming, my 16GB RAM was just not enough to handle all tasks at once. Therefore, whenever its usage reached 100%, my laptop crashed, causing my unsaved work to be lost. This happened around 2 to 3 times before I realized I needed a permanent solution. I decided to write a RAM watchdog code on VS Code in Python, which I learnt from the Harvard CS50P course, to monitor RAM usage and warn me whenever it went above 85%. This way I could save my work and close the least priority tabs before the laptop crashed.

## System Architecture & Key Features
- Using psutil.virtual_memory(), I continuously kept track the RAM usage percentage in the background.
- Using psutil.process_iter(), I iterated through the active list of processes to find the top 5 processes that used up the     most memory space from the RAM. 
- From plyer, I specifically imported only notification and then used notification.notify() to display the required data        through a pop-up on the screen. 
- The program is overall very configurable. The RAM usage boundary can be set by updating the WARNING_PERCENTAGE in line 6.     The number of the highest RAM usage apps can be changed through the NUMBER_OF_APPS_TO_SHOW constant in line 7.

## Design & Optimization
The polling sleep interval can be set by updating the SECONDS_BETWEEN_CHECKS in line 81. This feature was added after testing to minimize the CPU and RAM usage as per the requirement of the user, so that the loop does not keep running all the time. Also, using a conditional, I optimized the code so that once the RAM usage exceeds the threshold, a message is printed. However, as long as the threshold does not go below the threshold, there will be no more messages, otherwise the desktop would receive a notification every 5 seconds. Exception handling was implemented to ensure errors such as AccessDenied and NoSuchProcess do not cause the program to terminate.

## Setup & Usage
1. Install the required libraries:
   ```bash
   pip install psutil, plyer
2. Run the monitor:
   ```bash
   python ram_watchdog.py

## Impact
Eliminated any crashes causing loss of data in the future.

## Future Improvements
Add a lightweight system-tray icon to view the status of the RAM and an one-click termination option for non-essential memory processes.
