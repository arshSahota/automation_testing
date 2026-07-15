# conftest.py

import pytest
from api.building_api import BuildingAPI


@pytest.fixture
def building_api():
    return BuildingAPI()


@pytest.fixture
def high_temp_response(building_api):
    return building_api.get_high_temp_sensor()


@pytest.fixture
def low_temp_response(building_api):
    return building_api.get_low_temp_sensor()


@pytest.fixture
def normal_temp_response(building_api):
    return building_api.get_normal_sensor()