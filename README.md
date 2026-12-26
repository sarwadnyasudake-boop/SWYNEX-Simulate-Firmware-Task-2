# SWYNEX Internship – Task 2: Simulate Firmware

## Project Overview
This project implements a Python-based firmware simulator for a fictional sensor monitoring system. It reads sensor records from a CSV file, compares each sensor value against its supplied threshold, and classifies the reading as `NORMAL` or `ALERT`.

## Objectives
- Simulate sensor data reading.
- Implement threshold-based state logic.
- Validate normal, empty, and invalid input scenarios.
- Preserve the original input dataset.
- Document assumptions, decisions, and limitations.

## Technologies Used
- Python 3
- CSV data processing
- Visual Studio Code
- PowerShell

## Project Structure

SWYNEX_Task_2_Simulate_Firmware/
├── firmware.py
├── README.md
├── input/
│   ├── practice-data.csv
│   ├── mock-input (1).json
│   ├── empty.csv
│   └── invalid-data.csv
├── output/
│   └── sensor-results.csv
├── validation/
│   └── validation-results.csv
├── evidence/
│   ├── 01_normal_simulation.png
│   ├── 02_empty_input_test.png
│   └── 03_invalid_input_test.png
└── docs/
    ├── assumptions.md
    ├── limitations.md
    └── data-dictionary (1).csv


## Firmware Logic
1. Read sensor records from the input CSV.
2. Validate required fields and sensor values.
3. Compare each value against its threshold.
4. If `value > threshold`, classify it as `ALERT`.
5. Otherwise, classify it as `NORMAL`.
6. Save the processed records to an output CSV.

## How to Run

Run the default simulation:

   powershell
python firmware.py


Run with a custom input:

   powershell
python firmware.py --input input/practice-data.csv --output output/sensor-results.csv


## Validation
Three test scenarios are included:

| Test | Scenario | Purpose |
|---|---|---|
| T01 | Normal input | Verify record processing and threshold logic |
| T02 | Empty input | Verify empty-file handling |
| T03 | Negative value | Verify invalid-value rejection |

See `validation/validation-results.csv` and the `evidence/` folder for validation results and screenshots.

## Assumptions and Limitations
See:
- `docs/assumptions.md`
- `docs/limitations.md`
- `docs/data-dictionary.csv`

## Project Scope
This is a software-based simulation using fictional practice data. It does not connect to physical sensors or control industrial equipment.

## Author
Electronics & Computer Engineering Student

## Internship
SWYNEX Technologies – Embedded Systems Internship

---

**Task 2: Simulate Firmware**