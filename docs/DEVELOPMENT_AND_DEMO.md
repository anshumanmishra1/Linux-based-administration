# Development and Demo Checklist

## Develop in VS Code
1. Extract the project folder.
2. Open the folder in VS Code (`File > Open Folder`).
3. Open the integrated terminal.
4. Run `python main.py`.
5. Edit modules under `admin_toolkit/`; save and rerun to test changes.

## Move the directory to Ubuntu
Copy the complete `linux_admin_toolkit_python` folder using USB, shared folder, cloud storage, or `scp`. Do not copy only `main.py`; the `admin_toolkit` package and `config.json` are required.

## Run in Ubuntu
```bash
cd ~/linux_admin_toolkit_python
python3 main.py
```

## Demonstrate
- System information
- Disk usage report and threshold
- Service status for an installed unit (e.g. `cron` or `ssh`)
- Backup of a small test directory
- Log analysis of `sample_data/system.log`
- Audit log and unit test results

## Evidence
Capture genuine screenshots from your own VS Code and Ubuntu sessions. Add them to the final capstone report. Replace the repository URL with your own public GitHub URL.
