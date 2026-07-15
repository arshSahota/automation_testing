# tests/test_sensor_api.py

import pytest


@pytest.mark.api
@pytest.mark.smoke
def test_high_temperature_sensor_response(high_temp_response):
    response = high_temp_response

    assert response["status_code"] == 200, (
        f"Expected status code 200 but got {response['status_code']}"
    )

    data = response["data"]

    assert data["building"] != "", "Building name should not be empty"
    assert data["room"] != "", "Room name should not be empty"
    assert data["temperature"] > 30, (
        f"Expected high temperature above 30 but got {data['temperature']}"
    )
    assert data["alarm"] is True, (
        f"Expected alarm=True for temperature {data['temperature']}"
    )


@pytest.mark.api
def test_low_temperature_sensor_response(low_temp_response):
    response = low_temp_response

    assert response["status_code"] == 200, (
        f"Expected status code 200 but got {response['status_code']}"
    )

    data = response["data"]

    assert data["building"] != "", "Building name should not be empty"
    assert data["temperature"] < 18, (
        f"Expected low temperature below 18 but got {data['temperature']}"
    )
    assert data["alarm"] is False, (
        f"Expected alarm=False for low temperature but got {data['alarm']}"
    )


@pytest.mark.api
def test_normal_temperature_sensor_response(normal_temp_response):
    response = normal_temp_response

    assert response["status_code"] == 200

    data = response["data"]

    assert 18 <= data["temperature"] <= 30, (
        f"Expected temperature between 18 and 30 but got {data['temperature']}"
    )
    assert data["alarm"] is False, (
        f"Expected alarm=False for normal temperature {data['temperature']}"
    )