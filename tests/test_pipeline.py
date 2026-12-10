import tempfile
import unittest
from pathlib import Path

from pipeline import extract, load, run_pipeline, transform

PROJECT = Path(__file__).resolve().parents[1]


class PipelineTests(unittest.TestCase):
    def test_extract_reads_species_island_and_mass(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "sample.csv"
            source.write_text(
                "species,island,body_mass_g\nAdelie,Dream,3500\n", encoding="utf-8"
            )
            self.assertEqual(extract(source), [
                {"species": "Adelie", "island": "Dream", "body_mass_g": "3500"}
            ])

    def test_transform_converts_grams_and_averages_by_group(self):
        records = [
            {"species": "Adelie", "island": "Dream", "body_mass_g": "3000"},
            {"species": "Adelie", "island": "Dream", "body_mass_g": "4000"},
            {"species": "Adelie", "island": "Biscoe", "body_mass_g": "4500"},
        ]
        self.assertEqual(transform(records), ([
            {"species": "Adelie", "island": "Biscoe", "penguin_count": 1,
             "average_body_mass_kg": "4.500"},
            {"species": "Adelie", "island": "Dream", "penguin_count": 2,
             "average_body_mass_kg": "3.500"},
        ], 0))

    def test_transform_rejects_missing_and_invalid_masses(self):
        records = [
            {"species": "Adelie", "island": "Dream", "body_mass_g": value}
            for value in ("", "NA", "unknown", "NaN", "-5")
        ]
        self.assertEqual(transform(records), ([], 5))

    def test_load_writes_expected_csv_columns_and_values(self):
        row = {"species": "Adelie", "island": "Dream", "penguin_count": 1,
               "average_body_mass_kg": "3.500"}
        with tempfile.TemporaryDirectory() as folder:
            destination = Path(folder) / "output" / "summary.csv"
            load([row], destination)
            self.assertEqual(destination.read_text(encoding="utf-8"),
                             "species,island,penguin_count,average_body_mass_kg\n"
                             "Adelie,Dream,1,3.500\n")

    def test_complete_pipeline_matches_expected_csv(self):
        with tempfile.TemporaryDirectory() as folder:
            destination = Path(folder) / "summary.csv"
            run_pipeline(PROJECT / "data/penguins.csv", destination)
            expected = PROJECT / "expected/penguin_summary.csv"
            self.assertEqual(destination.read_bytes(), expected.read_bytes())
