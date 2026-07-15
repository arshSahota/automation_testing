# tests/test_alarm_api.py

import pytest
from data.sensor_payloads import ALARM_TEST_CASES


@pytest.mark.regression
@pytest.mark.parametrize(
    "temperature, expected_alarm",
    ALARM_TEST_CASES
)
def test_alarm_matches_temperature_rule(temperature, expected_alarm):
    actual_alarm = temperature > 30

    assert actual_alarm is expected_alarm, (
        f"Expected alarm={expected_alarm} for temperature {temperature}, "
        f"but got alarm={actual_alarm}"
    )


@pytest.mark.api
def test_high_temperature_alarm_is_on(high_temp_response):
    data = high_temp_response["data"]

    assert data["temperature"] > 30
    assert data["alarm"] is True, (
        f"Expected alarm=True when temperature is {data['temperature']}"
    )


@pytest.mark.api
def test_normal_temperature_alarm_is_off(normal_temp_response):
    data = normal_temp_response["data"]

    assert data["temperature"] <= 30
    assert data["alarm"] is False, (
        f"Expected alarm=False when temperature is {data['temperature']}"
    )