class ParkingFloor:
    def __init__(self, floor_id):
        self.id = floor_id
        self.spots = {}

    def add_spot(self, spot):
        self.spots[spot.id] = spot

    def find_available_spot(self, vehicle_type):
        for spot in self.spots.values():
            if spot.allowed_type == vehicle_type and spot.try_occupy():
                return spot
        return None