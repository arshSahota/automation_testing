# api/building_api.py

class BuildingAPI:
    """
    Simulated API client for a building automation system.

    In a real project, these methods would use requests.get(),
    requests.post(), etc. For this portfolio project, I return
    predictable mock-style responses.
    """

    def get_high_temp_sensor(self):
        return {
            "status_code": 200,
            "data": {
                "building": "North Tower",
                "room": "Mechanical Room",
                "temperature": 35,
                "alarm": True,
                "energy_usage": 1200
            }
        }

    def get_low_temp_sensor(self):
        return {
            "status_code": 200,
            "data": {
                "building": "South Tower",
                "room": "Storage Room",
                "temperature": 15,
                "alarm": False,
                "energy_usage": 700
            }
        }

    def get_normal_sensor(self):
        return {
            "status_code": 200,
            "data": {
                "building": "East Tower",
                "room": "Office Area",
                "temperature": 24,
                "alarm": False,
                "energy_usage": 950
            }
        }

    def get_invalid_energy_sensor(self):
        return {
            "status_code": 200,
            "data": {
                "building": "West Tower",
                "room": "Utility Room",
                "temperature": 26,
                "alarm": False,
                "energy_usage": -100
            }
        }

    def get_server_error_response(self):
        return {
            "status_code": 500,
            "data": None
        }