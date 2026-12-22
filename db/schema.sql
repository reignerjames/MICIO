CREATE TABLE IF NOT EXISTS sensor_readings (
  id INTEGER PRIMARY KEY,
  ts_utc TEXT NOT NULL,
  temp_c REAL,
  humidity REAL,
  pressure_hpa REAL,
  light REAL,
  cpu_temp_c REAL
);

CREATE TABLE IF NOT EXISTS journal (
  id INTEGER PRIMARY KEY,
  date TEXT NOT NULL UNIQUE,
  sleep_hours REAL,
  sleep_quality INTEGER,
  mood INTEGER,
  study_hours REAL,
  focus INTEGER,
  note TEXT
);
