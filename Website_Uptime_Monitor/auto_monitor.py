
import time
import subprocess
import sys

while True:
    print("\nStarting website monitoring...", flush=True)

    subprocess.run([sys.executable, "monitor.py"])

    print("\nMonitoring completed!", flush=True)
    print("Next check in 5 minutes...", flush=True)

    time.sleep(300)
