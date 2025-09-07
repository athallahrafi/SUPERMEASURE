import unittest
from app.serial_utils import detect_com_ports, read_serial_data, log_serial_data

class TestSerialUtils(unittest.TestCase):

    def test_detect_com_ports(self):
        ports = detect_com_ports()
        self.assertIsInstance(ports, list)
        for port in ports:
            self.assertIsInstance(port, str)

    def test_read_serial_data(self):
        # Assuming a mock serial port is available for testing
        test_port = 'COM3'  # Replace with a valid port for testing
        data = read_serial_data(test_port)
        self.assertIsInstance(data, str)

    def test_log_serial_data(self):
        test_data = "Sample serial data"
        log_file = "test_log.txt"
        log_serial_data(test_data, log_file)
        with open(log_file, 'r') as f:
            logged_data = f.read()
        self.assertIn(test_data, logged_data)

if __name__ == '__main__':
    unittest.main()