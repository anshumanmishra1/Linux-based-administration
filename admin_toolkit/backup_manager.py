from datetime import datetime
from pathlib import Path
import tarfile

def create_backup(source_directory, destination_directory):
    source = Path(source_directory).expanduser().resolve()
    destination = Path(destination_directory).expanduser().resolve()
    if not source.is_dir():
        raise ValueError(f"Source directory does not exist: {source}")
    if destination == source or source in destination.parents:
        raise ValueError("Backup destination must not be inside the source directory.")
    destination.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    archive = destination / f"{source.name}_{timestamp}.tar.gz"
    with tarfile.open(archive, "w:gz") as tar:
        tar.add(source, arcname=source.name)
    return archive
