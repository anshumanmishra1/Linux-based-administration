from datetime import datetime
from pathlib import Path

def write(log_path, message):
    path = Path(log_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as file:
        file.write(f"[{datetime.now().astimezone().isoformat(timespec='seconds')}] {message}\n")

def display(log_path):
    path = Path(log_path)
    print("\n--- TOOLKIT AUDIT LOG ---")
    if not path.exists():
        print("No audit activity recorded yet.")
        return
    print(path.read_text(encoding="utf-8"))
