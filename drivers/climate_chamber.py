from drivers.base_instrument import BaseInstrument
import random


class ClimateChamber(BaseInstrument):
    def __init__(self, name):
        super().__init__(name)
        self.setpoint = 25.0
    
    def configure(self, temperature):
        self.setpoint = temperature
    

    def get_temperature(self):
        return round(random.uniform(self.setpoint - 0.9, self.setpoint + 0.9),2)