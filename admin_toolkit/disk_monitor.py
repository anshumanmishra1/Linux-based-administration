import shutil

def get_disk_report(paths=("/",), warning_percent=80):
    if not 1 <= int(warning_percent) <= 100:
        raise ValueError("Warning threshold must be between 1 and 100.")
    report = []
    for path in paths:
        usage = shutil.disk_usage(path)
        percent = usage.used / usage.total * 100 if usage.total else 0
        report.append({
            "path": path,
            "total_gb": usage.total / (1024**3),
            "used_gb": usage.used / (1024**3),
            "free_gb": usage.free / (1024**3),
            "used_percent": percent,
            "status": "WARNING" if percent >= warning_percent else "OK",
        })
    return report

def display(warning_percent=80, paths=("/",)):
    print("\n--- DISK USAGE MONITOR ---")
    for item in get_disk_report(paths, warning_percent):
        print(f"{item['path']}: {item['used_percent']:.1f}% used | "
              f"{item['free_gb']:.2f} GB free | {item['status']}")
