"""Gera dados sintéticos e reproduzíveis de anúncios de veículos."""
from pathlib import Path
import csv
import random

def gerar(destino: Path, n: int = 240, seed: int = 42) -> None:
    rng = random.Random(seed)
    fields = ["listing_id", "model_year", "vehicle_type", "odometer", "price",
              "channel", "impressions", "clicks", "leads", "spend_eur"]
    channels = {"Pesquisa": (0.047, 0.085, 0.92),
                "Social": (0.024, 0.055, 0.55),
                "Marketplace": (0.038, 0.067, 0.67)}
    with destino.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for i in range(1, n + 1):
            year = rng.randint(2013, 2025)
            age = 2026 - year
            kind = rng.choice(["Compacto", "SUV", "Sedan", "Utilitário"])
            km = max(500, round(age * rng.randint(8500, 18500) + rng.gauss(0, 14000)))
            base = {"Compacto": 24500, "SUV": 34500, "Sedan": 29700,
                    "Utilitário": 28000}[kind]
            price = max(3800, round(base - age * 950 - km * 0.045 + rng.gauss(0, 1600), -2))
            channel = rng.choice(list(channels))
            ctr, conv, cpc = channels[channel]
            impressions = rng.randint(800, 8500)
            clicks = max(1, min(impressions, round(impressions * ctr * rng.uniform(.65, 1.35))))
            leads = max(0, min(clicks, round(clicks * conv * rng.uniform(.5, 1.5))))
            spend = round(clicks * cpc * rng.uniform(.75, 1.25), 2)
            writer.writerow(dict(zip(fields, [f"V{i:03d}", year, kind, km, int(price),
                                               channel, impressions, clicks, leads, spend])))

if __name__ == "__main__":
    gerar(Path(__file__).resolve().parent / "vehicles_us.csv")
