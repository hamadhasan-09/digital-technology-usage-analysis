"""Project configuration."""
from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
ACCESS_DB_PATH = Path(os.getenv("ACCESS_DB_PATH", DATA_DIR / "student_usage.accdb"))
ACCESS_DRIVER = os.getenv("ACCESS_DRIVER", "Microsoft Access Driver (*.mdb, *.accdb)")
TABLE_NAME = "StudentUsage"
