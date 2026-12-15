from pathlib import Path
import os, tempfile, json


def atomic_write(path: str, data: dict):
    """Writes file atomically, prevents corrupt file writes"""
    
    file_path = Path(path)
    fd = None
    temp_file = None

    try:
        fd, temp_name = tempfile.mkstemp(
            prefix=f"{file_path.name}",
            suffix=".tmp",
            dir=file_path.parent
        )
        temp_file = Path(temp_name)
        
        os.fchmod(fd, 0o600)

        with os.fdopen(fd, "w",encoding="utf-8") as f:
            fd = None

            json.dump(data, f, indent=2)

            f.flush()
            os.fsync(f.fileno())

        os.replace(temp_file, file_path)
        temp_file = None

        dir_fd = os.open(
            file_path.parent,
            os.O_RDONLY | getattr(os, "O_DIRECTORY", 0)
        )
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)

    finally:
        if fd is not None:
            os.close(fd)
        if temp_file is not None:
            temp_file.unlink(missing_ok=True)

