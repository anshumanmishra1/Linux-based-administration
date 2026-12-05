# Linux Administration Toolkit (Python Version)

A Python-first capstone project. Develop/edit the `.py` files in VS Code, then copy this folder to Ubuntu and run it there. Linux-specific operations are called from Python using standard-library modules and safe subprocess commands.

## Requirements
- Python 3.9+
- Ubuntu/Linux for full functionality
- No third-party Python packages

## Run in VS Code (development)
Open this folder in VS Code. Select a Python interpreter, then run:
```bash
python main.py
```
The system-information, disk-monitoring, backup and log-analysis features can also be tested on Windows/macOS where applicable. Service management requires Linux with systemd.

## Run on Ubuntu
```bash
cd linux_admin_toolkit_python
python3 --version
python3 main.py
```
If Ubuntu blocks a service action, rerun only that action with appropriate privileges. Do not run the entire toolkit as root unless necessary.

## Menu features
1. System information
2. Disk usage monitoring
3. Service status / start / stop / restart (systemd)
4. Create a timestamped `.tar.gz` backup
5. Analyze a log file
6. View toolkit audit log
0. Exit

## Tests
```bash
python3 -m unittest discover -s tests -v
```

## Copy this directory to Ubuntu
From Windows, copy the extracted folder using a shared folder, USB drive, or VS Code Remote - SSH. If Ubuntu is reachable over SSH, an example from Windows PowerShell is:
```powershell
scp -r .\linux_admin_toolkit_python username@UBUNTU_IP:~/
```
Then on Ubuntu:
```bash
cd ~/linux_admin_toolkit_python
python3 main.py
```
Replace `username` and `UBUNTU_IP` with your actual Ubuntu account and IP address.

## Project structure
```text
linux_admin_toolkit_python/
├── main.py
├── config.json
├── admin_toolkit/
│   ├── __init__.py
│   ├── system_info.py
│   ├── disk_monitor.py
│   ├── service_manager.py
│   ├── backup_manager.py
│   ├── log_analyzer.py
│   └── audit.py
├── sample_data/system.log
├── tests/test_toolkit.py
└── docs/DEVELOPMENT_AND_DEMO.md
```
