# Logging the data into a json file
import json
from pathlib import Path

DATA_FILE = (
    Path(__file__).resolve().parent
    / "data"
    / "measurements.jsonl"
)

DATA_FILE.parent.mkdir(parents=True, exist_ok=True)


def log_measurement(record):
    with DATA_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")