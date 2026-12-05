import platform
import shutil
import subprocess

VALID_ACTIONS = {"status", "start", "stop", "restart"}

def manage(service, action):
    if platform.system() != "Linux":
        raise RuntimeError("Service management is available only on Linux.")
    if not shutil.which("systemctl"):
        raise RuntimeError("systemctl was not found. This feature requires systemd.")
    if not service or any(ch.isspace() for ch in service):
        raise ValueError("Enter one valid service unit name.")
    if action not in VALID_ACTIONS:
        raise ValueError(f"Action must be one of: {', '.join(sorted(VALID_ACTIONS))}")
    command = ["systemctl", action, service, "--no-pager"] if action == "status" else ["systemctl", action, service]
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    output = result.stdout.strip() or result.stderr.strip() or "No output returned."
    print(output)
    if result.returncode != 0:
        raise RuntimeError(f"systemctl exited with code {result.returncode}. You may need sudo or the service name may be incorrect.")
    return output
