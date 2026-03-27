from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

class ReportGenerator:
    def __init__(self, summary="data/summary.csv", report="output/report.md", yield_path="output/yield.png"):
        self.summary = Path(summary)
        self.report = Path(report)
        self.yield_path = Path(yield_path)

    def load_summary(self):
        return pd.read_csv(self.summary)
    
    def gen_report(self):

        df = self.load_summary()

        total_duts= len(df)
        passed = (df["status"] == "PASS").sum()
        failed = (df["status"] == "FAIL").sum()
        yield_rate = (passed / total_duts) * 100 if total_duts > 0 else 0

        l = []
        l.append("# Relatório Final - Bancada Óptica Simulada\n")
        l.append("## Visão Geral\n")
        l.append(f"- Total de DUTs testados: {total_duts}")
        l.append(f"- PASS: {passed}")
        l.append(f"- FAIL: {failed}")
        l.append(f"- Yield: {yield_rate:.2f}%\n")

        l.append("## Resumo por DUT\n")
        l.append("| Serial | Lote | Canal | Temperature | Power | OSNR | BER | Final Status |")
        l.append("|--------|------|-------|-------------|-------|------|-----|--------------|")

        # Em desenvolvimento
    
    def gen_yield_plot(self):
        df = self.load_summary()

        x = df["serial"]
        y = df["status"].map({"PASS": 1, "FAIL": 0})

        plt.figure(figsize=(8,5))
        plt.bar(x, y)
        plt.title("Yield por DUT")
        plt.xlabel("DUT Serial")
        plt.yticks([0,1],["FAIL", "PASS"])
        plt.tight_layout()

        self.yield_path.parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(self.yield_path)
        plt.close()