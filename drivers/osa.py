from drivers.base_instrument import BaseInstrument
import random

class OSA(BaseInstrument):
    def measure_osnr(self):
        return round(random.uniform(24, 35),2)
    
    def measure_ber(self):
        return random.choice([1e-8, 1e-7, 1e-5])