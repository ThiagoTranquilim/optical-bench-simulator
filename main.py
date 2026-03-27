from drivers.power_meter import PowerMeter
from drivers.osa import OSA
from drivers.climate_chamber import ClimateChamber
from models.dut import DUT
from runner.test_runner import TestRunner
from reports.report_generator import ReportGenerator


def main():
    dut1 = DUT(serial="DUT001", lote="LOTE01", canal=1, target_temperature=25.0)
    dut2 = DUT(serial="DUT002", lote="LOTE01", canal=2, target_temperature=30.0)
    dut3 = DUT(serial="DUT003", lote="LOTE02", canal=3, target_temperature=35.0)

    duts = [dut1, dut2, dut3]

    power_meter = PowerMeter("PM-01")
    osa = OSA("OSA-01")
    climate_chamber = ClimateChamber("CC-01")

    power_meter.connect()
    osa.connect()
    climate_chamber.connect()

    runner = TestRunner(
        powerMeter=power_meter,
        osa=osa,
        climateChamber=climate_chamber,
        duts=duts
    )

    runner.testing_dut()
    runner.saving_measurements()

    data = runner.raw_data_processing()
    runner.making_summary_csv(data)

    report = ReportGenerator()
    report.gen_yield_plot()

    print("Resumo final:")
    for dut in duts:
        print(f"{dut.serial} | lote={dut.lote} | canal={dut.canal} | status={dut.final_status}")


if __name__ == "__main__":
    main()