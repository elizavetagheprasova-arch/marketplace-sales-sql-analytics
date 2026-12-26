"""Load the fixed public case files into CSV and SQLite for local analysis."""
import hashlib
from pathlib import Path
import shutil
import sqlite3
import tempfile
from zipfile import ZipFile

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "case-inputs.zip"
DIGEST = "a43efaabe0fe3df4b3f4767f6c487a6514714807c59ba0c2934c972fc5f38bf6"
ROWS = {"clients":6500, "products":5000, "orders":150000,
        "inventory":240000, "expenses":6500, "experiments":4000}


def load():
    if hashlib.sha256(ARCHIVE.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Unexpected case archive. Restore the checked-in version.")
    folder = ROOT / "data"
    folder.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=folder) as temp, ZipFile(ARCHIVE) as archive:
        target = Path(temp)
        if sorted(archive.namelist()) != sorted(name + ".csv" for name in ROWS):
            raise ValueError("Unexpected table list")
        db = sqlite3.connect(target / "analytics.sqlite")
        try:
            for name, count in ROWS.items():
                filename = name + ".csv"
                path = target / filename
                with archive.open(filename) as src, path.open("wb") as dst:
                    shutil.copyfileobj(src, dst)
                existing = folder / filename
                if existing.exists() and existing.read_bytes() != path.read_bytes():
                    raise FileExistsError(f"Different local export: {filename}. Use a separate checkout.")
                frame = pd.read_csv(path, float_precision="round_trip")
                if len(frame) != count:
                    raise ValueError(f"{name}: unexpected row count")
                frame.to_sql(name, db, index=False)
            db.executescript("""
                CREATE UNIQUE INDEX idx_order ON orders(order_id);
                CREATE INDEX idx_client_month ON orders(client_id,month);
                CREATE INDEX idx_sku_month ON orders(sku_id,month);
            """)
            db.commit()
        finally:
            db.close()
        for path in target.iterdir():
            path.replace(folder / path.name)
    print("Loaded six portfolio tables into data/analytics.sqlite")


if __name__ == "__main__":
    load()
