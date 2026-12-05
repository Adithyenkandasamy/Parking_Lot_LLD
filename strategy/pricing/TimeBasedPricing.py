import math
from datetime import time, timedelta
from enums.VehicleType import VehicleType
from strategy.pricing.PricingStrategy import PricingStrategy

class TimeBasedPricing(PricingStrategy):
    PEAK_START = time(8, 0) # Peak hours start at 8:00
    PEAK_END = time(17, 0) # Peak hours end at 17:00

    PEAK_RATES = {
        VehicleType.CAR: 30.0,
        VehicleType.BIKE: 15.0,
        VehicleType.TRUCK: 50.0,
    }

    NON_PEAK_RATES = {
        VehicleType.CAR: 20.0,
        VehicleType.BIKE: 10.0,
        VehicleType.TRUCK: 30.0,
    }

    def _is_peak(self, t):
        return self.PEAK_START <= t <= self.PEAK_END

    def calculate_fee(self, vehicle_type, entry_time, exit_time):
        if exit_time < entry_time:
            raise ValueError("Exit time before entry time")

        duration_minutes = (exit_time - entry_time).total_seconds() / 60
        total_hours = math.ceil(duration_minutes / 60.0)

        peak_hours = 0
        non_peak_hours = 0

        cursor = entry_time.replace(minute=0, second=0, microsecond=0)
        for _ in range(total_hours):
            if self._is_peak(cursor.time()):
                peak_hours += 1
            else:
                non_peak_hours += 1
            cursor += timedelta(hours=1)

        peak_rate = self.PEAK_RATES[vehicle_type]
        non_peak_rate = self.NON_PEAK_RATES[vehicle_type]

        return peak_hours * peak_rate + non_peak_hours * non_peak_rate