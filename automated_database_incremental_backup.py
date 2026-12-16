import sqlite3
import shutil
from datetime import datetime
from pathlib import Path

source = Path("production.db")
backup_folder = Path("database_backups")
backup_folder.mkdir(exist_ok=True)
if not source.exists():
    raise FileNotFoundError(source)
destination = backup_folder / f"backup_{datetime.now():%Y%m%d_%H%M%S}.db"
with sqlite3.connect(source) as connection:
    with sqlite3.connect(destination) as backup:
        connection.backup(backup)
print("Backup created:", destination)
