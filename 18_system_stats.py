"""
Practical 18: read CPU usage %, memory usage %, and CPU temperature.

Setup:
    pip install psutil --break-system-packages

Run:
    python3 18_system_stats.py
Prints readings every 2 seconds until you press Ctrl+C.
"""

import time
import psutil


def get_cpu_temperature():
    """Reads SoC temperature from the Linux thermal zone (works on Raspberry Pi OS)."""
    try:
        with open("/sys/class/thermal/thermal_zone0/temp") as f:
            return int(f.read().strip()) / 1000.0
    except FileNotFoundError:
        return None


def main():
    print("Reading CPU%, Memory%, and CPU temperature - press Ctrl+C to stop\n")
    try:
        while True:
            cpu_percent = psutil.cpu_percent(interval=1)
            mem = psutil.virtual_memory()
            temp = get_cpu_temperature()
            temp_str = f"{temp:.1f}°C" if temp is not None else "unavailable"
            print(f"CPU: {cpu_percent:5.1f}%   Memory: {mem.percent:5.1f}%   Temp: {temp_str}")
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
