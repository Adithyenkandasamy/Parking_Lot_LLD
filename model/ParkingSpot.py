import threading

class ParkingSpot:
    def __init__(self, spot_id, allowed_type):
        self.id = spot_id
        self.allowed_type = allowed_type
        self.occupied = False
        self._lock = threading.Lock()

    def try_occupy(self):
        with self._lock:
            if not self.occupied:
                self.occupied = True
                return True
            return False

    def vacate(self):
        with self._lock:
            self.occupied = False

    def is_occupied(self):
        with self._lock:
            return self.occupied