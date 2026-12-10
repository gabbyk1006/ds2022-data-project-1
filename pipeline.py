import csv
import math
from collections import defaultdict
from pathlib import Path
from statistics import mean
from time import perf_counter

INPUT = Path("data/penguins.csv")
OUTPUT = Path("output/penguin_summary.csv")
FIELDS = ["species", "island", "penguin_count", "average_body_mass_kg"]


def extract(path):
    with path.open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))


def transform(records):
    masses = defaultdict(list)
    rejected = 0
    for record in records:
        species = record["species"].strip()
        island = record["island"].strip()
        try:
            grams = float(record["body_mass_g"] or "")
        except ValueError:
            rejected += 1
            continue
        if not species or not island or not math.isfinite(grams) or grams <= 0:
            rejected += 1
            continue
        masses[species, island].append(grams / 1000)

    summary = [
        {
            "species": species,
            "island": island,
            "penguin_count": len(values),
            "average_body_mass_kg": f"{mean(values):.3f}",
        }
        for (species, island), values in sorted(masses.items())
    ]
    return summary, rejected


def load(summary, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as destination:
        writer = csv.DictWriter(destination, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(summary)


def run_pipeline(input_path=INPUT, output_path=OUTPUT):
    start = perf_counter()
    records = extract(input_path)
    summary, rejected = transform(records)
    load(summary, output_path)
    print(
        f"Read {len(records)} records, rejected {rejected}, "
        f"wrote {len(summary)} summary rows to {output_path} "
        f"in {perf_counter() - start:.3f} seconds."
    )


if __name__ == "__main__":
    run_pipeline()
