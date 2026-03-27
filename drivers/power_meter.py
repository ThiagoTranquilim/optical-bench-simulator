from drivers.base_instrument import BaseInstrument
import random

class PowerMeter(BaseInstrument):
    def measure_power(self):
        return round(random.uniform(-9.5, 1.5))