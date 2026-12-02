"""Run a read-only SQLite SELECT with a bound parameter."""

import argparse
import sqlite3
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    """Return the requested machine, defaulting to the verified example."""
    parser = argparse.ArgumentParser(
        description="Count telemetry rows for one machine using a bound parameter."
    )
    parser.add_argument("machine", nargs="?", default="cnc-02")
    return parser.parse_args()


def main() -> int:
    """Query the existing telemetry database without allowing writes."""
    args = parse_args()
    db_path = Path(__file__).with_name("telemetry.db").resolve()

    if not db_path.is_file():
        print(
            "telemetry.db is missing. Run generate_telemetry.py and "
            "load_telemetry.py to rebuild it before this read-only query.",
            file=sys.stderr,
        )
        return 1

    db_uri = f"{db_path.as_uri()}?mode=ro"

    try:
        with sqlite3.connect(db_uri, uri=True) as connection:
            connection.execute("PRAGMA query_only = ON")
            cursor = connection.cursor()
            cursor.execute(
                """
                SELECT machine, COUNT(*) AS reading_count
                FROM readings
                WHERE machine = ?
                GROUP BY machine
                """,
                (args.machine,),
            )
            row = cursor.fetchone()
    except sqlite3.Error as error:
        print(f"SQLite query failed: {error}", file=sys.stderr)
        return 1

    print("database: module-01/telemetry.db (read-only)")
    print(f"bound parameter: {args.machine!r}")
    if row is None:
        print("result: no matching machine")
        return 0

    print(f"result: {row[0]} | {row[1]} rows")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
