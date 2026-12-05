import platform
import shutil
import subprocess

def _command_output(command):
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=False)
        return result.stdout.strip() or result.stderr.strip() or "No output"
    except FileNotFoundError:
        return "Command not available on this operating system"

def get_system_info():
    info = {
        "Hostname": platform.node(),
        "Operating system": platform.platform(),
        "OS": platform.system(),
        "Release": platform.release(),
        "Machine architecture": platform.machine(),
        "Python version": platform.python_version(),
        "CPU count": str(__import__("os").cpu_count() or "Unknown"),
    }
    if platform.system() == "Linux":
        info["Uptime"] = _command_output(["uptime", "-p"])
        info["Memory"] = _command_output(["free", "-h"])
    usage = shutil.disk_usage("/")
    info["Root disk total (GB)"] = f"{usage.total / (1024**3):.2f}"
    info["Root disk used (GB)"] = f"{usage.used / (1024**3):.2f}"
    info["Root disk free (GB)"] = f"{usage.free / (1024**3):.2f}"
    return info

def display():
    print("\n--- SYSTEM INFORMATION ---")
    for key, value in get_system_info().items():
        print(f"{key}: {value}")
