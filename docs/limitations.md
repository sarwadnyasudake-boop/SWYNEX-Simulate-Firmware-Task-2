# Project Limitations

## 1. Simulation Only
This project simulates firmware behavior using Python. It does not run on a physical microcontroller.

## 2. No Real Sensor Connection
Sensor readings are taken from CSV input files. No physical sensors are connected.

## 3. No Real-Time Monitoring
The simulator processes stored records rather than continuously collecting live sensor data.

## 4. Fixed Thresholds
Threshold values are provided in the input dataset. Automatic threshold calibration is not implemented.

## 5. Limited Sensor Types
The current implementation supports only the sensor types defined in the firmware code.

## 6. No Hardware Communication
The project does not currently use UART, SPI, I2C, or other hardware communication protocols.

## 7. Future Improvements
- Integrate real sensors with ESP32 or another microcontroller.
- Add real-time sensor monitoring.
- Implement configurable thresholds.
- Add data visualization and alert notifications.
- Test the firmware on physical hardware.
