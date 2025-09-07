from flask import Blueprint, request, jsonify, render_template
from .estimator import estimate_performance
from .serial_utils import detect_com_ports, read_serial_data, log_serial_data

app_routes = Blueprint('app_routes', __name__)

@app_routes.route('/')
def index():
    return render_template('index.html')

@app_routes.route('/estimate', methods=['POST'])
def estimate():
    data = request.json
    result = estimate_performance(data)
    return jsonify(result)

@app_routes.route('/com_ports', methods=['GET'])
def com_ports():
    ports = detect_com_ports()
    return jsonify(ports)

@app_routes.route('/read_serial', methods=['POST'])
def read_serial():
    port = request.json.get('port')
    data = read_serial_data(port)
    log_serial_data(port, data)
    return jsonify({'data': data})