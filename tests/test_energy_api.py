# tests/test_energy_api.py

import pytest


@pytest.mark.api
def test_high_temp_sensor_energy_usage_not_negative(high_temp_response):
    data = high_temp_response["data"]

    assert data["energy_usage"] >= 0, (
        f"Energy usage cannot be negative. Got {data['energy_usage']}"
    )


@pytest.mark.api
def test_low_temp_sensor_energy_usage_not_negative(low_temp_response):
    data = low_temp_response["data"]

    assert data["energy_usage"] >= 0, (
        f"Energy usage cannot be negative. Got {data['energy_usage']}"
    )

@pytest.mark.xfail(
        reason="known defect: negative_energy usage"
)
@pytest.mark.api
def test_invalid_energy_usage_is_detected(building_api):
    response = building_api.get_invalid_energy_sensor()

    assert response["status_code"] == 200

    data = response["data"]

    assert data["energy_usage"] >= 0, (
        f"Energy usage cannot be negative. Got {data['energy_usage']}"
    )