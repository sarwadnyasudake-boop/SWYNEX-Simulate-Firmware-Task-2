# Assumptions and Engineering Decisions

## Project
SWYNEX Embedded Systems Internship – Task 2: Simulate Firmware

## Tools Used
- Python 3
- Visual Studio Code
- CSV files for simulated sensor input and output

## Input Data
- The supplied practice dataset contains 24 fictional sensor records.
- Input fields: sample_id, timestamp, sensor, value, threshold, status.
- The original practice dataset is preserved without modification.

## Engineering Decisions
1. The firmware behavior is simulated using Python.
2. Each record is processed as a simulated sensor reading.
3. The sensor value is compared with its supplied threshold.
4. If value is greater than threshold, the state is ALERT.
5. If value is equal to or below threshold, the state is NORMAL.
6. The original status field is preserved as source_status.
7. The calculated state is stored separately as threshold_state.
8. Invalid or missing input data is rejected with an error message.

## Additional Test Inputs
- empty.csv: synthetic empty input used to test empty-file handling.
- invalid-data.csv: synthetic input containing a negative sensor value.

## Threshold Rule
value > threshold  → ALERT
value <= threshold → NORMAL

## Reproducibility
Run the simulator from the project root:

python firmware.py

Custom input example:

python firmware.py --input input/empty.csv --output output/empty-results.csv
