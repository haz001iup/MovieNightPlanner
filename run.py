import subprocess
import sys
from pathlib import Path

services = [
    "movie_service.py",
    "preference_service.py",
    "recommendation_service.py"
]

processes = []
folder = Path(__file__).resolve().parent

try:
    for service in services:
        processes.append(
            subprocess.Popen([sys.executable, service], cwd=folder)
        )

    print("\nMovie Night Planner started!")
    print("Open http://127.0.0.1:5003/")
    print("Press Ctrl+C to stop all services.\n")

    for process in processes:
        process.wait()

except KeyboardInterrupt:
    print("\nStopping all services...")

finally:
    for process in processes:
        process.terminate()