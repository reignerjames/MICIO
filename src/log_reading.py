#!/usr/bin/env python3
"""Read the Sense HAT once and save a row to data/micio.db."""
import sqlite3
import time
from datetime import datetime, timezone
from pathlib import Path

from sense_hat import SenseHat

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "micio.db"


def cpu_temp_c():
    raw = Path("/sys/class/thermal/thermal_zone0/temp").read_text()
    return int(raw) / 1000


def main():
    sense = SenseHat()

    # The first pressure/humidity reads after startup can return 0,
    # so take a throwaway reading first.
    sense.get_pressure()
    sense.get_humidity()
    time.sleep(0.5)

    row = (
        datetime.now(timezone.utc).isoformat(timespec="seconds"),
        sense.get_temperature(),
        sense.get_humidity(),
        sense.get_pressure(),
        sense.colour.clear,
        cpu_temp_c(),
    )

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "INSERT INTO sensor_readings "
            "(ts_utc, temp_c, humidity, pressure_hpa, light, cpu_temp_c) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            row,
        )
    print("Saved:", row)


if __name__ == "__main__":
    main()
