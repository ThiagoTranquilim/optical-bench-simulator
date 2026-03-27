from models.dut import DUT
from drivers.power_meter import PowerMeter
from drivers.osa import OSA
from drivers.climate_chamber import ClimateChamber
from datetime import datetime
import csv
import pandas as pd


# Limits
POWER_MAX = 2.0
POWER_MIN = -8.0
OSNR_MIN = 28.0
BER_MAX = 1e-6
TEMP_TOLERANCE = 1.0

class TestRunner:
    def __init__(self, powerMeter: PowerMeter, osa: OSA, climateChamber: ClimateChamber, duts: list[DUT]):
        self.power_meter = powerMeter
        self.osa = osa
        self.climate_chamber = climateChamber
        self.duts = duts


    
    def check_limits(self, val, limit_min=None, limit_max=None):

        if limit_min is not None and val < limit_min:
            return False
        if limit_max is not None and val > limit_max:
            return False
        return True
    
    def making_measurement(self, timestamp, dut, instrument, parameter, val, unit, limit_min, limit_max):
        passed = self.check_limits(val, limit_min, limit_max)

        measurement = {
                "timestamp": timestamp,
                "serial": dut.serial,
                "lote": dut.lote,
                "canal": dut.canal,
                "instrument": instrument,
                "parameter": parameter,
                "value": val,
                "unit": unit,
                "limit_min": limit_min,
                "limit_max": limit_max,
                "status": "PASS" if passed else "FAIL"
            }
        
        dut.measurements.append(measurement)
        return passed


    def testing_dut(self):

        for dut in self.duts:

            dut.measurements.clear()

            self.climate_chamber.configure(dut.target_temperature)

            timestamp = datetime.now().isoformat()

            actual_temperature = self.climate_chamber.get_temperature()
            power = self.power_meter.measure_power()
            osnr = self.osa.measure_osnr()
            ber = self.osa.measure_ber()

            
            checks = [
                {
                    "instrument": self.climate_chamber.name,
                    "parameter": "temperature",
                    "value": actual_temperature,
                    "unit": "celsius",
                    "limit_min": dut.target_temperature - TEMP_TOLERANCE,
                    "limit_max": dut.target_temperature + TEMP_TOLERANCE,
                },
                {
                    "instrument": self.power_meter.name,
                    "parameter": "power",
                    "value": power,
                    "unit": "dBm",
                    "limit_min": POWER_MIN,
                    "limit_max": POWER_MAX,
                },
                {
                    "instrument": self.osa.name,
                    "parameter": "osnr",
                    "value": osnr,
                    "unit": "dB",
                    "limit_min": OSNR_MIN,
                    "limit_max": None,
                },
                {
                    "instrument": self.osa.name,
                    "parameter": "ber",
                    "value": ber,
                    "unit": None,
                    "limit_min": None,
                    "limit_max": BER_MAX,
                },
            ]

            results = []
            for check in checks:
                passed = self.making_measurement(
                    dut=dut,
                    timestamp=timestamp,
                    instrument=check["instrument"],
                    parameter=check["parameter"],
                    val=check["value"],
                    unit=check["unit"],
                    limit_min=check["limit_min"],
                    limit_max=check["limit_max"],
                )
                results.append(passed)

            dut.final_status = "PASS" if all(results) else "FAIL"


            
    def saving_measurements(self):
        data = []

        for dut in self.duts:
            for measurement in dut.measurements:
                data.append(measurement)

        with open("data/results.csv", "w", newline="", encoding="utf-8") as arq:
            fieldnames = [
                "timestamp",
                "serial",
                "lote",
                "canal",
                "instrument",
                "parameter",
                "value",
                "unit",
                "limit_min",
                "limit_max",
                "status",
            ]

            writer = csv.DictWriter(arq, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
    
    def raw_data_processing(self):

        with open("data/results.csv", "r", encoding="utf-8") as arq:
            reader = csv.reader(arq)
            header = next(reader)

            idx_serial = header.index("serial")
            idx_parameter = header.index("parameter")
            idx_value = header.index("value")
            idx_status = header.index("status")

            summary = {}
            for l in reader:
                serial = l[idx_serial]
                parameter = l[idx_parameter]
                value = float(l[idx_value])
                status = l[idx_status]

                if serial not in summary:
                    summary[serial] = {
                        "serial": serial,
                        "temperature": None,
                        "power": None,
                        "osnr": None,
                        "ber": None,
                        "status": "PASS"
                    }

                if parameter == "temperature":
                    summary[serial]["temperature"] = value
                elif parameter == "power":
                    summary[serial]["power"] = value
                elif parameter == "osnr":
                    summary[serial]["osnr"] = value
                elif parameter == "ber":
                    summary[serial]["ber"] = value
                
                if status == "FAIL":
                    summary[serial]["status"] = "FAIL"
            
            return summary
        
    def making_summary_csv(self, summary: dict):

        fieldsnames = ["serial", "temperature", "power", "osnr", "ber", "status"]

        with open("data/summary.csv", "w", newline="", encoding="utf-8") as arq:
            writer = csv.DictWriter(arq, fieldnames=fieldsnames)

            writer.writeheader()

            for dut in summary.values():
                writer.writerow(dut)