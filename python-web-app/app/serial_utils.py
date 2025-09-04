import serial
import serial.tools.list_ports
import time
import logging

# Configure logging
logging.basicConfig(filename='serial_data.log', level=logging.INFO, format='%(asctime)s - %(message)s')

def detect_com_ports():
    """Detect available COM ports."""
    ports = serial.tools.list_ports.comports()
    return [port.device for port in ports]

def read_serial_data(port, baudrate=9600, timeout=1):
    """Read data from the specified serial port."""
    try:
        with serial.Serial(port, baudrate, timeout=timeout) as ser:
            while True:
                if ser.in_waiting > 0:
                    data = ser.readline().decode('utf-8').strip()
                    log_serial_data(data)
                    yield data
    except serial.SerialException as e:
        logging.error(f"Error reading from serial port {port}: {e}")

def log_serial_data(data):
    """Log the serial data for analysis."""
    logging.info(data)