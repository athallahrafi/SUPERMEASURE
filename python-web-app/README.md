# Python Web Application for Experimental Data Analysis

This project is a web application built using Flask that allows users to estimate performance or variables based on previously entered experimental data. It also includes functionality to detect COM ports, read serial data from those ports, and log the serial data for analysis over time.

## Project Structure

```
python-web-app
├── app
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── routes.py
│   ├── serial_utils.py
│   ├── estimator.py
│   └── templates
│       └── index.html
├── requirements.txt
├── README.md
└── tests
    ├── test_estimator.py
    ├── test_serial_utils.py
    └── test_routes.py
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd python-web-app
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```
   python app/main.py
   ```

2. Open your web browser and navigate to `http://127.0.0.1:5000` to access the application.

## Features

- Estimate performance or variables based on experimental data.
- Detect available COM ports and read serial data.
- Log serial data for analysis over time.
- User-friendly web interface for data input and display.

## Testing

To run the tests, ensure your virtual environment is activated and execute:
```
pytest
```

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.