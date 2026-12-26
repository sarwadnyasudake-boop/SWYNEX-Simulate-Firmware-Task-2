import csv
import argparse
from pathlib import Path

REQUIRED_COLUMNS = [
    "sample_id", "timestamp", "sensor",
    "value", "threshold", "status"
]

ALLOWED_SENSORS = {
    "voltage", "current", "temperature"
}


def simulate_firmware(input_file, output_file):

    if not Path(input_file).exists():
        raise ValueError("Input file does not exist.")

    results = []

    with open(input_file, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        if reader.fieldnames is None:
            raise ValueError("Input file is empty.")

        missing = set(REQUIRED_COLUMNS) - set(reader.fieldnames)

        if missing:
            raise ValueError(f"Missing columns: {missing}")

        for row_number, row in enumerate(reader, start=2):

            if not all(row.get(c) for c in REQUIRED_COLUMNS):
                raise ValueError(f"Missing field at row {row_number}")

            sensor = row["sensor"].strip().lower()

            if sensor not in ALLOWED_SENSORS:
                raise ValueError(f"Invalid sensor: {sensor}")

            try:
                value = float(row["value"])
                threshold = float(row["threshold"])
            except ValueError:
                raise ValueError(f"Invalid number at row {row_number}")

            if value < 0 or threshold < 0:
                raise ValueError(f"Negative value at row {row_number}")

            state = "ALERT" if value > threshold else "NORMAL"

            results.append({
                "sample_id": row["sample_id"],
                "timestamp": row["timestamp"],
                "sensor": sensor,
                "value": value,
                "threshold": threshold,
                "source_status": row["status"],
                "threshold_state": state
            })

    if not results:
        raise ValueError("No sensor records found.")

    Path(output_file).parent.mkdir(parents=True, exist_ok=True)

    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    normal = sum(r["threshold_state"] == "NORMAL" for r in results)
    alerts = sum(r["threshold_state"] == "ALERT" for r in results)

    print("===== SENSOR MONITOR =====")
    print("Records processed:", len(results))
    print("NORMAL:", normal)
    print("ALERT:", alerts)
    print("Output:", output_file)


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--input",
        default="input/practice-data.csv"
    )

    parser.add_argument(
        "--output",
        default="output/sensor-results.csv"
    )

    args = parser.parse_args()

    try:
        simulate_firmware(args.input, args.output)

    except (ValueError, OSError) as error:
        print("SIMULATION ERROR:", error)
        raise SystemExit(1)