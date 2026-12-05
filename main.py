from admin_toolkit import system_info, disk_monitor, service_manager, backup_manager, log_analyzer, audit
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CONFIG_PATH = BASE_DIR / "config.json"

def load_config():
    with CONFIG_PATH.open(encoding="utf-8") as file:
        return json.load(file)

def show_menu():
    print("\n" + "=" * 48)
    print("       LINUX ADMINISTRATION TOOLKIT")
    print("=" * 48)
    print("1. System information")
    print("2. Disk usage monitoring")
    print("3. Manage a systemd service")
    print("4. Create directory backup")
    print("5. Analyze a log file")
    print("6. View audit log")
    print("0. Exit")

def main():
    config = load_config()
    audit_path = BASE_DIR / config["audit_log"]
    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()
        try:
            if choice == "1":
                system_info.display()
                audit.write(audit_path, "Viewed system information")
            elif choice == "2":
                disk_monitor.display(config["disk_warning_percent"])
                audit.write(audit_path, "Ran disk usage monitor")
            elif choice == "3":
                service = input("Enter service name (e.g. cron or ssh): ").strip()
                action = input("Action [status/start/stop/restart]: ").strip().lower()
                service_manager.manage(service, action)
                audit.write(audit_path, f"Service action: {action} {service}")
            elif choice == "4":
                source = input("Source directory: ").strip()
                destination = input("Backup destination directory: ").strip()
                archive = backup_manager.create_backup(source, destination)
                print(f"Backup created: {archive}")
                audit.write(audit_path, f"Created backup: {archive}")
            elif choice == "5":
                logfile = input("Log file path: ").strip()
                log_analyzer.display(logfile)
                audit.write(audit_path, f"Analyzed log: {logfile}")
            elif choice == "6":
                audit.display(audit_path)
            elif choice == "0":
                print("Exiting toolkit. Goodbye!")
                break
            else:
                print("Invalid choice. Please select 0-6.")
        except (OSError, ValueError, RuntimeError) as error:
            print(f"Operation failed: {error}")

if __name__ == "__main__":
    main()
