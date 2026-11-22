import time
import psutil
from plyer import notification

# Settings
WARNING_PERCENTAGE = 85.0
SECONDS_BETWEEN_CHECKS = 5
NUMBER_OF_APPS_TO_SHOW = 5
BYTES_IN_ONE_MEGABYTE = 1024 * 1024


def find_heaviest_apps(max_apps_to_return):
    running_apps = []

    # 1. Collect all running processes and their RAM usage
    for process in psutil.process_iter():
        try:
            memory_in_mb = process.memory_info().rss / BYTES_IN_ONE_MEGABYTE
            name = process.name()
            process_id = process.pid
            running_apps.append({
                'name': name,
                'id': process_id,
                'memory_mb': memory_in_mb
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    # 2. Sort from highest memory to lowest
    Index = 0
    Last = len(running_apps) - 1
    Swap = True

    while Swap == True:
        Swap = False
        for Index in range(Last):
            if running_apps[Index]['memory_mb'] < running_apps[Index + 1]['memory_mb']:
                Temp = running_apps[Index]
                running_apps[Index] = running_apps[Index + 1]
                running_apps[Index + 1] = Temp
                Swap = True
        Last -= 1

    # 3. Return only the top heaviest apps
    return running_apps[:max_apps_to_return]


# --- Main Monitoring Loop ---
print(f"Watching RAM usage... Will warn if it passes {WARNING_PERCENTAGE}%.")
already_sent_popup = False

while True:
    current_ram_percent = psutil.virtual_memory().percent

    if current_ram_percent >= WARNING_PERCENTAGE:
        heaviest_apps = find_heaviest_apps(NUMBER_OF_APPS_TO_SHOW)

        print(f"\n[WARNING] RAM usage is at {current_ram_percent}%!")
        print("Apps using the most memory right now:")

        for app in heaviest_apps:
            print(f" - {app['name']} (ID: {app['id']}): {app['memory_mb']:.0f} MB")

        if not already_sent_popup and heaviest_apps:
        
            free_ram_gb = psutil.virtual_memory().available / (1024 ** 3)

            top_three_lines = []
            for app in heaviest_apps[:3]:
                top_three_lines.append(f"• {app['name']} — {app['memory_mb']:.0f} MB")

            notification.notify(
                app_name="RAM Watchdog",
                title=f"Memory at {current_ram_percent:.0f}% ({free_ram_gb:.1f} GB free)",
                message="\n".join(top_three_lines),
                timeout=7
            )
            already_sent_popup = True
    else:
        already_sent_popup = False

    time.sleep(SECONDS_BETWEEN_CHECKS)