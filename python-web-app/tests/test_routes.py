from app import app

def test_home_page(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Welcome to the Performance Estimator' in response.data

def test_estimate_route(client):
    response = client.post('/estimate', json={'data': [1, 2, 3]})
    assert response.status_code == 200
    assert 'estimated_value' in response.get_json()

def test_serial_data_route(client):
    response = client.get('/serial-data')
    assert response.status_code == 200
    assert b'Serial Data' in response.data

def test_invalid_route(client):
    response = client.get('/invalid-route')
    assert response.status_code == 404